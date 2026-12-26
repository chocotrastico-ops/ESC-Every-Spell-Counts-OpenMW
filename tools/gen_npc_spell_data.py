#!/usr/bin/env python3
"""Bake vanilla's NPC spell-distribution data into npc_spell_data.lua, next to npc_spells.lua in main/.

OpenMW gives auto-stat NPCs only spells that carry the auto-calc flag. ESC turns
that flag off on the spells it changes, so scripts/ESC/npc_spells.lua re-runs OpenMW's own
picking rules (apps/openmw/mwmechanics/autocalcspell.cpp, OpenMW 0.51.0) with the
data baked here. Baking the VANILLA costs and record order means every auto-stat
NPC gets exactly the spell IDs it gets in vanilla, whatever ESC later changes in
those spells. The one exception: the 38 curses are left out, so the script gives
them to nobody (Remmy, docs/DECISIONS.md, decision 29).

Usage:
    python3 tools/gen_npc_spell_data.py Morrowind.esm Tribunal.esm Bloodmoon.esm

Needs tes3conv on PATH (or --converter). Only the standard library.
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "main" / "ESC - Every Spell Counts" / "scripts" / "ESC" / "npc_spell_data.lua"

# Effect flags the original engine keeps in its executable, not in the ESM
# (tools/hardcoded_effect_flags.txt, copied from OpenMW 0.51.0).
TARGET_SKILL, TARGET_ATTRIBUTE, NO_DURATION, NO_MAGNITUDE, APPLIED_ONCE = 0x1, 0x2, 0x4, 0x8, 0x1000
HARDCODED_FLAGS = {
    name.lower(): int(flags, 16)
    for name, flags in (
        line.split()
        for line in (ROOT / "tools" / "hardcoded_effect_flags.txt").read_text().splitlines()
        if line.strip() and not line.startswith("#")
    )
}

# tes3conv's effect names where they differ from OpenMW's.
TES3CONV_ALIASES = {
    "weaknesstocorprus": "weaknesstocorprusdisease", "curecorprus": "curecorprusdisease",
    "fortifymagickamultiplier": "fortifymaximummagicka", "resistcorprus": "resistcorprusdisease",
    "summonghost": "summonancestralghost", "summonskeleton": "summonskeletalminion",
    "summonleastbonewalker": "summonbonewalker", "summontwilight": "summonwingedtwilight",
    "fortifyattackbonus": "fortifyattack",
}

# School names as OpenMW Lua skill IDs.
SCHOOLS = {"alteration", "conjuration", "destruction", "illusion", "mysticism", "restoration"}


def to_json(converter: str, esm: Path, workdir: Path) -> list[dict]:
    out = workdir / (esm.stem + ".json")
    subprocess.run([converter, str(esm), str(out)], check=True)
    return json.loads(out.read_text(encoding="utf-8"))


def spell_order(esm: Path) -> list[str]:
    """Spell IDs (lower case) in the order the ESM file stores them.

    OpenMW keeps spells in load order (each new ID is appended when first read;
    mwworld/store.cpp, TypedDynamicStore::load), and the NPC picking rules walk the
    spells in that order. tes3conv's JSON lists records sorted by ID instead, so the
    order is read from the file itself: 16-byte record headers, then sub-records.
    """
    data = esm.read_bytes()
    ids: list[str] = []
    i = 0
    while i < len(data):
        tag = data[i:i + 4]
        size = struct.unpack_from("<I", data, i + 4)[0]
        if tag == b"SPEL":
            body = data[i + 16:i + 16 + size]
            j = 0
            while j < len(body):
                sub_size = struct.unpack_from("<I", body, j + 4)[0]
                if body[j:j + 4] == b"NAME":
                    ids.append(body[j + 8:j + 8 + sub_size].rstrip(b"\0").decode("cp1252").lower())
                    break
                j += 8 + sub_size
        i += 16 + size
    return ids


def c_round(x: float) -> int:
    """std::round: halves go away from zero."""
    return int(math.floor(x + 0.5)) if x >= 0 else -int(math.floor(-x + 0.5))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("masters", nargs="+", type=Path, help="Morrowind.esm, Tribunal.esm, Bloodmoon.esm in load order")
    parser.add_argument("--converter", default="tes3conv")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()

    converter = shutil.which(args.converter) or args.converter
    spells: dict[str, dict] = {}  # lower id -> record (the last master's version wins)
    load_order: list[str] = []  # lower ids in OpenMW's load order (a record keeps its first position)
    effects: dict[str, dict] = {}
    gmst: dict[str, float] = {}
    with tempfile.TemporaryDirectory() as tmp:
        for esm in args.masters:
            load_order += [sid for sid in spell_order(esm) if sid not in load_order]
            for rec in to_json(converter, esm, Path(tmp)):
                t = rec["type"]
                if t == "Spell":
                    spells[rec["id"].lower()] = rec
                elif t == "MagicEffect":
                    effects[rec["effect_id"].lower()] = rec
                elif t == "GameSetting":
                    gmst[rec["id"]] = rec["value"]["data"]

    cost_mult = float(gmst["fEffectCostMult"])
    rows = []
    assert set(load_order) == set(spells), "ESM spell list and tes3conv output disagree"
    for sid in load_order:
        rec = spells[sid]
        data = rec["data"]
        if data["spell_type"] != "Spell" or "AUTO_CALCULATE" not in data["flags"]:
            continue
        if "curse" in sid:  # for the undead and the Daedra, not for people
            continue
        total = 0.0
        effs = []
        needs = []
        for e in rec["effects"]:
            name = e["magic_effect"].lower()
            mgef = effects[name]
            flags = HARDCODED_FLAGS[TES3CONV_ALIASES.get(name, name)]
            base = float(mgef["data"]["base_cost"])
            school = mgef["data"]["school"].lower()
            assert school in SCHOOLS, (sid, school)
            has_mag = not flags & NO_MAGNITUDE
            has_dur = not flags & NO_DURATION
            once = bool(flags & APPLIED_ONCE)
            target = e["range"] == "OnTarget"
            mn = max(1, e["min_magnitude"]) if has_mag else 1
            mx = max(1, e["max_magnitude"]) if has_mag else 1

            # spellutil.cpp calcEffectCost, GameSpell method: the spell's magicka cost.
            dur = e["duration"] if has_dur else 1
            if not once:
                dur = max(1, dur)
            c = 0.5 * (mn + mx) * 0.1 * base * dur + 0.05 * max(0, e["area"]) * base
            c = max(0.0, c * cost_mult)
            total += c * 1.5 if target else c

            # autocalcspell.cpp calcWeakestSchool: a slightly different formula.
            dur2 = 0 if not has_dur else e["duration"]
            if not once:
                dur2 = max(1, dur2)
            x = 0.5 * (mn + mx) * 0.1 * base * (1 + dur2) + 0.05 * max(1, e["area"]) * base
            x *= cost_mult
            if target:
                x *= 1.5
            effs.append((school, x))

            if flags & TARGET_SKILL:
                needs.append(e["skill"].lower())
            if flags & TARGET_ATTRIBUTE:
                needs.append(e["attribute"].lower())

        rows.append({
            "id": sid,
            "name": rec["name"],
            "cost": c_round(total),
            "always": "ALWAYS_SUCCEEDS" in data["flags"],
            "effects": effs,
            "needs": list(dict.fromkeys(needs)),
        })

    def lua_str(s: str) -> str:
        return json.dumps(s)  # a JSON string is a valid Lua string for these IDs

    lines = [
        "-- GENERATED by tools/gen_npc_spell_data.py from Morrowind.esm, Tribunal.esm and Bloodmoon.esm.",
        "-- Do not edit by hand: re-run the generator.",
        "--",
        "-- Vanilla's auto-calc spells without the curses, in record order (the order matters to the picking rules).",
        "-- id:      spell ID",
        "-- cost:    vanilla magicka cost (the auto-calc formula, as vanilla saw it)",
        "-- school:  the school of all its effects",
        "-- effects: only if the effects have different schools: one {school, cost term} pair per",
        "--          effect, used to find the spell's weakest school",
        "-- needs:   attributes and skills the spell's effects target, if any; the NPC needs",
        "--          iAutoSpellAttSkillMin (70) in each",
        "-- always:  the spell always succeeds (left out if not)",
        "return {",
    ]
    for r in rows:
        fields = [f"id = {lua_str(r['id'])}", f"cost = {r['cost']}"]
        schools = {school for school, _ in r["effects"]}
        if len(schools) == 1:
            fields.append(f"school = {lua_str(*schools)}")
        else:
            pairs = ", ".join(f"{{ {lua_str(s)}, {round(x, 6)!r} }}" for s, x in r["effects"])
            fields.append(f"effects = {{ {pairs} }}")
        if r["needs"]:
            fields.append(f"needs = {{ {', '.join(map(lua_str, r['needs']))} }}")
        if r["always"]:
            fields.append("always = true")
        lines.append(f"    -- {r['name']}")
        lines.append(f"    {{ {', '.join(fields)} }},")
    lines.append("}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(rows)} spells written to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
