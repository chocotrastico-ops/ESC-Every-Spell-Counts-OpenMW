#!/usr/bin/env python3
"""Offline check of scripts/ESC/npc_spells.lua against an independent Python port of
OpenMW 0.51.0's C++ (npc.cpp autoCalculateAttributes/Skills, autocalcspell.cpp
autoCalcNpcSpells), with float32 arithmetic like the C++.

For every auto-stat NPC in the masters it computes the NPC's stats, runs the Python
picker and the real Lua script (LuaJIT via lupa, with mocked openmw modules), and
compares the picked spell lists. Then it repeats each NPC with the spells the engine
itself still hands out (the auto-calc spells that are not in ESC.json) already known,
checks that no vanilla spell is missing afterwards, and counts the extra ones.

Usage: python3 dev/check_npc_spells.py mw.json tr.json bm.json   (tes3conv JSON of the masters)
Needs: pip install lupa numpy
"""
import json
import sys
from pathlib import Path

import numpy as np
from lupa import luajit21 as lupa

ROOT = Path(__file__).resolve().parent.parent
f32 = np.float32

ATTRS = ["strength", "intelligence", "willpower", "agility", "speed", "endurance", "personality", "luck"]
SPEC = {"Combat": 0, "Magic": 1, "Stealth": 2}


def load(paths):
    recs = {}
    order = {}
    gmst = {}
    for p in paths:
        for r in json.load(open(p)):
            t = r["type"]
            if t == "GameSetting":
                gmst[r["id"]] = r["value"]["data"]
                continue
            key = (r.get("id") or r.get("skill_id") or r.get("effect_id") or "").lower()
            recs.setdefault(t, {})
            if key not in recs[t]:
                order.setdefault(t, []).append(key)
            recs[t][key] = r
    return recs, order, gmst


def round_ieee(x):
    return float(np.round(f32(x)))  # half to even, like round_ieee_754


def npc_stats(npc, recs):
    race = recs["Race"][npc["race"].lower()]["data"]
    cls = recs["Class"][npc["class"].lower()]["data"]
    skills = recs["Skill"]
    skill_ids = [s["skill_id"] for s in recs["Skill"].values()]  # index order
    idx = {s.lower(): i for i, s in enumerate(skill_ids)}
    minors = [idx[cls[f"minor{i}"].lower()] for i in range(1, 6)]
    majors = [idx[cls[f"major{i}"].lower()] for i in range(1, 6)]
    female = "FEMALE" in npc["npc_flags"]
    level = npc["data"]["level"]

    attrs = {a: f32(race[a][1 if female else 0]) for a in ATTRS}
    for a in (cls["attribute1"], cls["attribute2"]):
        attrs[a.lower()] += f32(10)
    for ai, a in enumerate(ATTRS):
        mod = f32(0)
        for si, sid in enumerate(skill_ids):
            if skills[sid.lower()]["data"]["governing_attribute"] != ai:
                continue
            add = f32(0.2)
            for pair_minor, pair_major in zip(minors, majors):
                if pair_minor == si:
                    add = f32(0.5)
                if pair_major == si:
                    add = f32(1.0)
            mod = f32(mod + add)
        attrs[a] = f32(min(round_ieee(f32(attrs[a] + f32(level - 1) * mod)), 100.0))

    base = {sid.lower(): f32(0) for sid in skill_ids}
    for si in minors:
        base[skill_ids[si].lower()] += f32(10)
    for si in majors:
        base[skill_ids[si].lower()] += f32(25)
    bonuses = race["skill_bonuses"]
    rb = {}
    for i in range(7):
        s = bonuses[f"skill_{i}"]
        if s != "None":
            rb[s.lower()] = bonuses[f"bonus_{i}"]
    for si, sid in enumerate(skill_ids):
        k = sid.lower()
        major = f32(1.0) if (si in minors or si in majors) else f32(0.1)
        spec = f32(0.0)
        specb = 0
        if skills[k]["data"]["specialization"] == SPEC[cls["specialization"]]:
            spec = f32(0.5)
            specb = 5
        v = f32(base[k] + f32(5 + rb.get(k, 0) + specb) + f32(level - 1) * f32(major + spec))
        base[k] = f32(min(round_ieee(v), 100.0))
    return {k: float(v) for k, v in attrs.items()}, {k: float(v) for k, v in base.items()}


def py_pick(attrs, skills, race_spells, data, gmst):
    base_magicka = f32(gmst["fNPCbaseMagickaMult"]) * f32(attrs["intelligence"])
    caps = {}
    for s in ["Alteration", "Conjuration", "Destruction", "Illusion", "Mysticism", "Restoration"]:
        lim = gmst[f"iAutoSpell{s}Max"]
        caps[s.lower()] = dict(count=0, limit=lim, reached=lim <= 0, min=2**31 - 1, weakest=None)
    sel = []
    for row in data:
        sid, cost, always, effs, rsk, rat = row
        if base_magicka < gmst["iAutoSpellTimesCanCast"] * cost:
            continue
        if sid in race_spells:
            continue
        if any(skills[s] < gmst["iAutoSpellAttSkillMin"] for s in (rsk or [])):
            continue
        if any(attrs[a] < gmst["iAutoSpellAttSkillMin"] for a in (rat or [])):
            continue
        min_chance = f32(np.finfo(np.float32).max)
        school = None
        term = None
        for sch, x in effs:
            s = f32(2.0) * f32(skills[sch])
            if f32(s - f32(x)) < min_chance:
                min_chance = f32(s - f32(x))
                school, term = sch, s
        cap = caps[school]
        if cap["reached"] and cost <= cap["min"]:
            continue
        chance = 100.0 if always else f32(f32(term - f32(cost)) + f32(0.2) * f32(attrs["willpower"])
                                           + f32(0.1) * f32(attrs["luck"]))
        if chance < gmst["fAutoSpellChance"]:
            continue
        sel.append(sid)
        if cap["reached"]:
            if cap["weakest"] in sel:
                sel.remove(cap["weakest"])
            cap["min"] = 2**31 - 1
            for t in sel:
                c = costs[t]
                if c < cap["min"]:
                    cap["min"], cap["weakest"] = c, t
        else:
            cap["count"] += 1
            if cap["count"] == cap["limit"]:
                cap["reached"] = True
            if cost < cap["min"]:
                cap["weakest"], cap["min"] = sid, cost
    return sel


def lua_data(lua):
    rows = []
    for row in lua.eval("require('scripts.ESC.npc_spell_data')").values():
        effs = [(e[1], e[2]) for e in row.effects.values()]
        rows.append((row.id, row.cost, row.always, effs,
                     list(row.skills.values()) if row.skills else None,
                     list(row.attrs.values()) if row.attrs else None))
    return rows


costs = {}


def main():
    recs, order, gmst = load(sys.argv[1:4])
    lua = lupa.LuaRuntime(unpack_returned_tuples=True)
    lua.execute(f"package.path = '{ROOT}/?.lua;' .. package.path")
    data = lua_data(lua)
    for r in data:
        costs[r[0]] = r[1]

    # Mocked OpenMW API: enough for npc_spells.lua.
    state = {"attrs": {}, "skills": {}, "race": [], "added": []}
    lua.globals().py_state = state
    lua.globals().py_gmst = lua.table_from(gmst)
    lua.execute("""
    local function statTable(kind, names)
        local t = {}
        for _, n in ipairs(names) do
            t[n] = function(actor) return { base = py_state[kind][n] } end
        end
        return t
    end
    local skillNames = {}
    """ + "".join(f"table.insert(skillNames, '{k}')\n" for k in recs['Skill']) + """
    local attrNames = {'strength','intelligence','willpower','agility','speed','endurance','personality','luck'}
    local NPC = { stats = { skills = statTable('skills', skillNames) },
                  races = { record = function(id) return { spells = py_state['race'] } end },
                  record = function(actor) return actor.rec end }
    local Actor = { stats = { attributes = statTable('attrs', attrNames) },
                    spells = function(actor) return setmetatable({ add = function(self, id) table.insert(ADDED, id) end },
                                                     { __index = function(_, id) return KNOWN[id] end }) end }
    package.preload['openmw.types'] = function() return { NPC = NPC, Actor = Actor } end
    package.preload['openmw.core'] = function() return {
        getGMST = function(k) return py_gmst[k] end,
        contentFiles = { list = { 'Morrowind.esm', 'ESC - Every Spell Counts.ESP' } } } end
    """)
    script = lua.eval("require('scripts.ESC.npc_spells')")
    on_active = script.engineHandlers.onActorActive
    npc_type = lua.eval("require('openmw.types').NPC")

    esc = {r["id"].lower() for r in json.load(open(ROOT / "ESC.json", encoding="utf-8")) if r["type"] == "Spell"}
    engine_data = [r for r in data if r[0] not in esc]
    complete = with_extra = extra_total = 0
    total = same = 0
    nonempty = 0
    diffs = []
    for key in order["Npc"]:
        npc = recs["Npc"][key]
        if "AUTO_CALCULATE" not in npc["npc_flags"]:
            continue
        attrs, skills = npc_stats(npc, recs)
        race_spells = [s.lower() for s in recs["Race"][npc["race"].lower()]["spells"]]
        want = py_pick(attrs, skills, set(race_spells), data, gmst)
        state["attrs"] = lua.table_from(attrs)
        state["skills"] = lua.table_from(skills)
        state["race"] = lua.table_from(race_spells)
        lua.execute("ADDED = {}; KNOWN = {}")
        actor = lua.table_from({"type": npc_type,
                                "rec": lua.table_from({"id": key, "name": npc["name"], "race": npc["race"], "isAutocalc": True})})
        on_active(actor)
        got = list(lua.globals().ADDED.values())
        total += 1
        nonempty += bool(want)
        if got == want:
            same += 1
        else:
            diffs.append((npc["name"], want, got))
        engine = py_pick(attrs, skills, set(race_spells), engine_data, gmst)
        lua.execute("ADDED = {}")
        lua.globals().KNOWN = lua.table_from({s: True for s in engine})
        on_active(actor)
        added = list(lua.globals().ADDED.values())
        complete += set(want) <= set(engine) | set(added) and not set(engine) & set(added)
        extra = set(engine) - set(want)
        with_extra += bool(extra)
        extra_total += len(extra)
        if key in ("albecius colollius", "hrordis", "samia", "meanen"):
            print(f"{npc['name']}: INT {attrs['intelligence']:.0f}, Destr {skills['destruction']:.0f} -> {want}")
    print(f"auto-stat NPCs checked: {total}; NPCs with at least one spell: {nonempty}; Lua == Python: {same}")
    print(f"with the engine's own picks: {complete} NPCs have every vanilla spell; "
          f"{with_extra} know extra spells ({extra_total} in all)")
    for d in diffs[:10]:
        print("DIFF", d)
    return 0 if same == total == complete else 1


if __name__ == "__main__":
    sys.exit(main())
