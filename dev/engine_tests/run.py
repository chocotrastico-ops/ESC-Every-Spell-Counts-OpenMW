#!/usr/bin/env python3
"""Runs ESC in the real OpenMW 0.51, without a screen, and checks the result.

  npcs    Spawns every auto-stat NPC twice, once without ESC and once with it, and
          fails if an NPC who sells spells loses one it has in vanilla. With ESC it spawns the other
          NPCs too, and gives the auto-stat ones some spells of an older save. The auto-stat enemies must know
          exactly what enemy_spells.lua gives them, by class, skill and magicka, and every one with
          Destruction as a class skill a poison (decision 39). A few creatures get the spells of enemyVersion and must
          swap them (decision 45). The enemies with a hand-written list must not know the
          spells that enemy_spells.lua takes from them, Toxic Clouds and Blasts among them. The merchants of
          merchant_spells.lua must sell everything on their lists (decision 40),
          and somebody must sell every spell that docs/SPELLS.md lists (decision 42). Bandit's Cure must go to everyone with Restoration 20
          or more who isn't a vendor. --with adds plugins of --mods, such as Tamriel Rebuilt.
  spells  Applies every spell with a hand-set cost (all of ESC's, plus vanilla's own)
          to an NPC and fails on any error.
          It also spawns the creatures that ESC changes: they must have the magicka for every spell they know.
  effects Casts Demoralize, Frenzy, Burden, Blind, Vitality and Powerwell on people and checks
          that they do what they should.
  scrolls Compares every scroll's price and effects in the game with ESC.json, applies each
          one, and casts the riskier ones on people.
  patches Loads the patches for other mods with those mods' own plugins (--mods DIR), one by one and all
          together: the game must show their names, costs and effects, apply every spell, and refuse to
          start if a parent is missing. The creatures of a patch are checked as in "spells". A patch is skipped if its mod isn't in that folder.

Usage:
    python3 dev/engine_tests/run.py --openmw DIR --data "Data Files" --models DIR [--mods DIR] [npcs] [spells] [effects] [scrolls] [patches]

See README.md in this folder for what each folder must hold. Linux only (needs xvfb).
Standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from build_fomod import read_about  # noqa: E402
MAIN = ROOT / "main" / "ESC - Every Spell Counts"
MASTERS = ("Morrowind.esm", "Tribunal.esm", "Bloodmoon.esm")
ESC = ("[ESC] - [Every Spell Counts].ESP", "[ESC] - [Every Spell Counts].omwscripts")
TAG = "[ESC test] "
BANDITS_CURE = "esc_bandits_cure"


def run_game(args, work: Path, name: str, scripts: str, with_esc: bool, part: int = 0, parts: int = 1,
             more_data: tuple = (), content: tuple = (), creatures: tuple = ()) -> list[str]:
    """Starts one copy of the game with one test script; returns the lines it printed. content replaces the usual plugins."""
    config = work / name
    mod = config / "mod"
    shutil.copytree(HERE / "mod", mod)
    (mod / "scripts/esc_test/part.lua").write_text(f"return {{ part = {part}, parts = {parts} }}\n")
    ids = ", ".join(json.dumps(i.lower()) for i in creatures)
    (mod / "scripts/esc_test/creature_ids.lua").write_text(f"return {{ {ids} }}\n")
    shutil.copy(HERE / "settings.cfg", config)
    data = [args.models, args.data] + ([MAIN] if with_esc else []) + list(more_data) + [mod]
    content = [*(content or MASTERS + (ESC if with_esc else ())), scripts]
    (config / "openmw.cfg").write_text(
        "".join(f'data="{d}"\n' for d in data) + "".join(f"content={c}\n" for c in content) + "encoding=win1252\n"
    )
    command = [
        "xvfb-run", "-a", "-s", "-screen 0 640x480x24", "./openmw", "--replace=config",
        f"--config={args.openmw}", f"--config={config}", f"--user-data={config / 'user'}",
        "--skip-menu=1", "--no-grab=1", "--no-sound=1", "--start=Seyda Neen",
    ]
    env = dict(os.environ, LIBGL_ALWAYS_SOFTWARE="1", SDL_AUDIODRIVER="dummy")
    with open(config / "run.log", "w+", encoding="utf-8", errors="replace") as log:
        try:
            subprocess.run(command, cwd=args.openmw, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=args.timeout)
        except subprocess.TimeoutExpired:
            pass
        log.seek(0)
        text = log.read()
    lines = [line.split(TAG, 1)[1] for line in text.splitlines() if TAG in line]
    errors = [line for line in text.splitlines() if "ESC" in line and TAG not in line and "error" in line.lower()]
    if not any(line.startswith("DONE") for line in lines):
        sys.exit(f"{name}: the game stopped before the test was done. Last lines:\n" + "\n".join(text.splitlines()[-15:]))
    if errors:
        sys.exit(f"{name}: script errors:\n" + "\n".join(errors[:10]))
    return lines


class Npc(NamedTuple):
    spells: set[str]
    skills: dict[str, float]  # the six schools of magic
    ranks: dict[str, str]  # school -> "major", "minor" or nothing
    magicka: float
    powers: set[str]  # the spells of the race
    auto: bool
    sells: str  # "spells", "goods" or nothing
    unsure: bool  # its script raises its skills later (vampires) or hides it before its stats are complete


class Row(NamedTuple):
    """A row of enemy_spells.lua."""
    job: str
    school: str
    minor: bool
    skill: float
    costs: dict[str, float]


def npc_spells(args, work: Path, with_esc: bool) -> tuple[dict[str, Npc], list[str]]:
    """Every NPC that the test spawned, and the lines about the tables."""
    name = "esc" if with_esc else "vanilla"
    more = dict(more_data=(args.mods,) if args.with_ else (), content=(*MASTERS, *args.with_, *(ESC if with_esc else ())))
    with ThreadPoolExecutor(args.jobs) as pool:
        runs = pool.map(
            lambda i: run_game(args, work, f"{name}{i}", "esc_npcs.omwscripts", with_esc, i, args.jobs, **more), range(args.jobs)
        )
        lines = [line for run in runs for line in run]
    failed = [line for line in lines if line.startswith("FAIL")]
    if failed:
        sys.exit("\n".join(failed[:10]))
    result = {}
    names = lambda text: {s for s in text.split(",") if s}
    for line in lines:
        if line.startswith("NPC "):
            npc, spells, schools, magicka, powers, stats, sells, unsure = line[4:].split("|")
            schools = [s.split("=") for s in schools.split(",")]
            result[npc] = Npc(names(spells), {s: float(v) for s, v, _ in schools}, {s: rank for s, _, rank in schools},
                              float(magicka), names(powers), stats == "auto", sells, bool(unsure))
    return result, [line for line in dict.fromkeys(lines) if line.startswith(("TABLE ", "ROW ", "NEVER ", "EXPERT ", "SELLS ", "SWAPPED "))]


def read_table(lines: list[str]) -> tuple[float, set[str], dict[str, list[Row]], list[str]]:
    """enemy_spells.lua as the game read it: cost limit, the spells that come before poison, the rows of each job, and its unknown spells."""
    limit, before = next(line for line in lines if line.startswith("TABLE "))[6:].split("|")
    jobs, unknown = {}, []
    for line in lines:
        if line.startswith("ROW "):
            job, school, minor, skill, spells = line[4:].split("|")
            costs = dict(s.rsplit("=", 1) for s in spells.split(";"))
            unknown += [s for s, cost in costs.items() if cost == "none"]
            jobs.setdefault(job, []).append(
                Row(job, school, bool(minor), float(skill), {s: float(c) for s, c in costs.items() if c != "none"}))
    return float(limit), set(before.split(";")), jobs, unknown


def wrong_picks(npc: Npc, table: tuple) -> tuple[set[str], list[str]]:
    """What the table gives this enemy that it doesn't know, and what it knows although the table doesn't give it."""
    limit, before, jobs, _ = table
    missing, expected = [], set()
    for rows in jobs.values():
        rank = npc.ranks[rows[0].school]
        if rank == "major" or rank == "minor" and rows[0].minor:
            for row in rows:
                options = {s for s, cost in row.costs.items() if npc.skills[row.school] >= row.skill and cost <= npc.magicka * limit + 1e-6
                           and not (npc.ranks["destruction"] == "major" and s in before)}
                if options:
                    expected |= options & npc.spells
                    if len(options & npc.spells) != 1:
                        missing.append(f"{row.job}: {len(options & npc.spells)} of {', '.join(sorted(options))}")
                    break
    return npc.spells - expected - npc.powers - {BANDITS_CURE}, missing


def merchant_lists(lines: list[str]) -> dict[str, set[str]]:
    """merchant_spells.lua: what each merchant must sell."""
    lists = {}
    for line in lines:
        if line.startswith("SELLS "):
            merchant, spells = line[6:].split("|")
            lists.setdefault(merchant, set()).update(spells.split(";"))
    return lists


def not_by_hand(lines: list[str]) -> tuple[set[str], set[str], dict[str, tuple[str, float]]]:
    """From enemy_spells.lua: the spells that enemies with a hand-written list lose, those that they get for them, and the ones for experts."""
    never = [line[6:].split("|") for line in lines if line.startswith("NEVER ")]
    experts = [line[7:].split("|") for line in lines if line.startswith("EXPERT ")]
    return {n[0] for n in never}, {i for n in never for i in n[1:]}, {i: (skill, float(needed)) for i, skill, needed in experts}


def test_npcs(args, work: Path) -> bool:
    vanilla, _ = npc_spells(args, work, False)
    esc, lines = npc_spells(args, work, True)
    if not vanilla or vanilla.keys() - esc.keys():
        print(f"npcs: FAILED, {len(vanilla.keys() - esc.keys())} of {len(vanilla)} NPCs are gone with ESC")
        return False

    table = read_table(lines)
    pool = set(re.findall(r'id = "([^"]+)"', (MAIN / "scripts/ESC/npc_spell_data.lua").read_text(encoding="utf-8")))
    records = json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))
    known = pool | {r["id"].lower() for r in records if r["type"] == "Spell"}.union(*(npc.spells for npc in vanilla.values()))
    forbidden, given, experts = not_by_hand(lines)
    unknown = [*table[3], *sorted((forbidden | given | experts.keys()) - known)]
    problems = {what: [] for what in ("lost a spell they sell", "know a spell that enemy_spells.lua doesn't give them, or miss one that it gives",
                                      "have Destruction as a class skill and no poison", "know a hand-written spell that enemies may not know",
                                      "are wrong about Bandit's Cure", "don't sell a spell of merchant_spells.lua",
                                      "spells for sale that nobody sells")}
    lost, picks, no_poison, by_hand, cure, unsold, no_seller = problems.values()
    lists = merchant_lists(lines)
    unsold += [f"{name}: {', '.join(sorted(spells - (esc[name].spells if name in esc and esc[name].sells == 'spells' else set())))}"
               for name, spells in sorted(lists.items()) if name not in esc or esc[name].sells != "spells" or spells - esc[name].spells]
    for_sale = json.loads((ROOT / "tools/spells_for_sale.json").read_text(encoding="utf-8"))
    sold = set().union(*(npc.spells for npc in esc.values() if npc.sells == "spells"))
    no_seller += sorted({i.lower() for school in for_sale.values() for i in school} - sold)
    others, emptied, enemies, unsure = {}, [], 0, 0
    for name, npc in sorted(esc.items()):
        knows_cure, should = BANDITS_CURE in npc.spells, npc.skills["restoration"] >= 20 and not npc.sells
        if knows_cure != should and not (npc.unsure and should):  # a script may raise a vampire's Restoration too late
            cure.append(name)
        if npc.sells == "spells":
            if name in vanilla and vanilla[name].spells - npc.spells:
                lost.append(f"{name}: {', '.join(sorted(vanilla[name].spells - npc.spells))}")
        elif npc.auto:
            enemies += 1
            extra, missing = wrong_picks(npc, table)
            others.update({s: others.get(s, 0) + 1 for s in extra - known if "curse" not in s})  # given by a script, such as the vampires'
            extra = {s for s in extra if s in pool or "curse" in s}
            if npc.unsure:  # the test sees other skills than ESC did, so it only checks that the spells are from the table
                unsure += 1
                extra, missing = extra - {s for rows in table[2].values() for row in rows for s in row.costs}, []
            if extra or missing:
                picks.append(f"{name}: extra {', '.join(sorted(extra)) or 'none'}; missing {'; '.join(missing) or 'none'}")
            if npc.ranks["destruction"] and npc.skills["destruction"] >= 20 and not any(s in npc.spells for row in table[2]["poison"] for s in row.costs):
                no_poison.append(name)
            if vanilla[name].spells - npc.powers and not npc.spells - npc.powers:
                emptied.append(name)
        else:
            limits = forbidden | {i for i, (skill, needed) in experts.items() if npc.skills[skill] < needed}
            if npc.spells & limits:
                by_hand.append(f"{name}: {', '.join(sorted(npc.spells & limits))}")

    print(f"npcs: {len(esc)} NPCs: {sum(npc.sells == 'spells' for npc in esc.values())} sell spells, {enemies} are enemies whose spells ESC picks, "
          f"{unsure} of them checked less strictly (vampires, and people whom a script hides)")
    print(f"npcs: {len(lists)} merchants have a list in merchant_spells.lua, {len(set().union(*lists.values()))} spells in all")
    swapped = [line[8:] for line in lines if line.startswith("SWAPPED ")]
    print(f"npcs: {'ok' if swapped else 'FAILED'}, creatures get the enemies' Absorb Health and Paralyze instead of the shop's: {', '.join(swapped) or 'none'}")
    for what, found in problems.items():
        print("".join(f"  {line}\n" for line in found[:20]), end="")
        print(f"npcs: {'FAILED' if found else 'ok'}, {len(found)} {what}")
    if unknown:
        print(f"npcs: FAILED, no such spell: {', '.join(unknown)}")
    print(f"npcs: for information, {len(emptied)} have spells in vanilla and none with ESC, because no school of magic is a class skill of theirs "
          f"or they are too weak: {', '.join(emptied[:10])}")
    print(f"npcs: for information, spells of other mods and scripts that stay: {others or 'none'}")
    return bool(swapped) and not (unknown or any(problems.values()))


def weak_creatures(records: list[dict], lines: list[str]) -> tuple[int, list[str]]:
    """How many creatures the test spawned, and those that lack a spell of theirs or the magicka for one."""
    known = {r["id"].lower(): {s.lower() for s in r["spells"]} for r in records if r["type"] == "Creature"}
    seen, weak = set(), []
    for line in lines:
        if line.startswith("CREATURE "):
            creature, magicka, spells = line[9:].split("|")
            costs = {i: int(cost) for i, cost in (s.rsplit("=", 1) for s in spells.split(",") if s)}
            seen.add(creature)
            if not costs or not costs.keys() <= known[creature] or float(magicka) < max(costs.values()):
                weak.append(f"{creature}: {magicka} magicka, knows {spells}")
    return len(seen), weak + [f"{c}: not spawned" for c in sorted(known.keys() - seen)]


def test_spells(args, work: Path) -> bool:
    records = json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))
    lines = run_game(args, work, "spells", "esc_spells.omwscripts", True)
    failed = [line for line in lines if line.startswith("FAIL")]
    names = dict(line[5:].split("|", 1) for line in lines if line.startswith("NAME "))
    failed += [f"FAIL {r['id']}: its name in the game is {names.get(r['id'].lower())!r}"
               for r in records if r["type"] == "Spell" and names.get(r["id"].lower()) != r["name"]]
    always = {line[7:-1] for line in lines if line.startswith("ALWAYS ")}
    failed += [f"FAIL {r['id']}: 'always succeeds' is wrong in the game" for r in records
               if r["type"] == "Spell" and (r["id"].lower() in always) != ("ALWAYS_SUCCEEDS" in r["data"]["flags"])]
    count, weak = weak_creatures(records, run_game(args, work, "creatures", "esc_creatures.omwscripts", True,
                                                   creatures=tuple(r["id"] for r in records if r["type"] == "Creature")))
    failed += [f"FAIL {w}" for w in weak]
    print("\n".join(failed[:10] + [f"spells: {'FAILED' if failed else 'ok'}, {next(l for l in lines if l.startswith('SPELLS'))[7:]}; "
                                    f"{count} creatures"]))
    return not failed


def test_effects(args, work: Path) -> bool:
    lines = [line for line in run_game(args, work, "effects", "esc_effects.omwscripts", True) if line[:4] in ("PASS", "FAIL")]
    failed = [line for line in lines if line.startswith("FAIL")]
    print("\n".join("  " + line for line in lines))
    print(f"effects: {'FAILED' if failed or not lines else 'ok'}, {len(lines) - len(failed)} of {len(lines)} checks passed")
    return bool(lines) and not failed


def test_scrolls(args, work: Path) -> bool:
    lines = run_game(args, work, "scrolls", "esc_scrolls.omwscripts", True)
    results = [line for line in lines if line[:4] in ("PASS", "FAIL")]
    in_game = {}
    for line in lines:
        if line.startswith("SCROLL "):
            scroll, gold, name, effects = line[7:].split("|")
            in_game[scroll] = ((int(gold), name), [e.split(",") for e in effects.split(";")])
    records = json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))
    groups = json.loads((ROOT / "tools" / "scroll_groups.json").read_text(encoding="utf-8"))
    enchantment_of = {s["enchantment"]: s["id"] for group in groups.values() for s in group}
    wrong = []
    for r in records:
        if r["type"] == "Book" and in_game.get(r["id"].lower(), (None,))[0] != (r["data"]["value"], r["name"]):
            wrong.append(f"{r['id']}: price or name is not {r['data']['value']}, {r['name']!r} in the game")
        elif r["type"] == "Enchanting":
            _, effects = in_game.get(enchantment_of[r["id"].lower()], (0, []))
            # The game may show 1 where the record says 0 for effects without a duration or magnitude.
            numbers = [[max(1, int(x)) for x in e[1:4]] + [int(e[4])] for e in effects]
            fields = ("min_magnitude", "max_magnitude", "duration")
            if numbers != [[max(1, e[f]) for f in fields] + [e["area"]] for e in r["effects"]]:
                wrong.append(f"{r['id']}: effects differ in the game: {effects}")
    results.append(f"{'FAIL' if wrong or not in_game else 'PASS'} The game shows ESC.json's names, prices and effects: "
                   f"{len(in_game)} scrolls read, {len(wrong)} differences")
    potions = {p: (name, int(gold), round(float(weight), 3)) for p, name, gold, weight in
               (line[7:].split("|") for line in lines if line.startswith("POTION "))}
    ours = {r["id"].lower(): (r["name"], r["data"]["value"], r["data"]["weight"]) for r in records if r["type"] == "Alchemy"}
    bad = [f"{i}: the game shows {potions.get(i)}, not {want}" for i, want in ours.items() if potions.get(i) != want]
    wrong += bad
    results.append(f"{'FAIL' if bad or not ours else 'PASS'} The game shows ESC.json's price and weight for {len(ours)} potions")
    print("\n".join("  " + line for line in wrong[:10] + results))
    failed = [line for line in results if line.startswith("FAIL")]
    print(f"scrolls: {'FAILED' if failed else 'ok'}, {len(results) - len(failed)} of {len(results)} checks passed")
    return not failed


def wrong_numbers(records: list[dict], lines: list[str]) -> list[str]:
    """Where the names, costs and effects in the game differ from the records."""
    in_game = {kind: dict(line[len(kind) + 1:].split("|", 1) for line in lines if line.startswith(kind + " "))
               for kind in ("NAME", "NUMBERS")}
    fields = ("min_magnitude", "max_magnitude", "duration", "area")
    # The game may show 1 where the record says 0, or the other way round, for effects without that number.
    clean = lambda rows: [[max(1, x) if i in (1, 2) else x for i, x in enumerate(row)] for row in rows]
    wrong = []
    always = {line[7:-1] for line in lines if line.startswith("ALWAYS ")}
    for r in records:
        if r["type"] != "Spell":
            continue
        if (r["id"].lower() in always) != ("ALWAYS_SUCCEEDS" in r["data"]["flags"]):
            wrong.append(f"{r['id']}: 'always succeeds' is wrong in the game")
        name = in_game["NAME"].get(r["id"].lower())
        cost, *effects = in_game["NUMBERS"].get(r["id"].lower(), "none").split(";")
        numbers = [[int(x) for x in e.split(",")[1:]] for e in effects]
        if (name, cost) != (r["name"], str(r["data"]["cost"])) or \
                clean(numbers) != clean([[e[f] for f in fields] for e in r["effects"]]):
            wrong.append(f"{r['id']}: the game shows {name!r}, {cost}, {numbers}")
    return wrong


def test_patches(args, work: Path) -> bool:
    patches = []  # (folder, plugin, the other mod's plugins, records)
    for about in sorted((ROOT / "patches").glob("*/about.json")):
        data = read_about(about.parent)
        needs = tuple(name for name, _ in data["needs"])
        if args.mods and all((args.mods / name).is_file() for name in needs):
            sources = [about.parent.parent / name for name in data["merges"]] if "merges" in data else [about.parent]
            records = [r for s in sources for r in json.loads((s / "spells.json").read_text(encoding="utf-8"))]
            patches.append((about.parent, data["plugin"], needs, records))
        else:
            print(f"patches: {data['name']} skipped, it needs --mods with {' and '.join(needs)}")
    if not patches:
        return True

    CREATURES = "(creatures)"  # in the place of the missing plugin: spawn the patch's creatures instead

    def start(run: tuple) -> list[str] | str:
        """The lines that the test printed, or the error if the game didn't start."""
        chosen, missing = run
        # Without a parent the game gives up at once, but its process stays until it is stopped.
        wait = argparse.Namespace(**{**vars(args), "timeout": 25}) if missing not in ("", CREATURES) else args
        content = (*MASTERS, *(n for p in chosen for n in p[2]), *ESC, *(p[1] for p in chosen))
        ids = tuple(r["id"] for p in chosen for r in p[3] if r["type"] == "Creature") if missing == CREATURES else ()
        test = "creatures" if ids else "spells"
        try:
            return run_game(wait, work, f"patches-{len(chosen)}-{chosen[0][0].name}-{missing}", f"esc_{test}.omwscripts", True, creatures=ids,
                            more_data=(args.mods, *(p[0] for p in chosen)), content=tuple(c for c in content if c != missing))
        except SystemExit as exc:
            return str(exc)

    runs = [((p,), missing) for p in patches for missing in ("", *p[2], ESC[0])]
    runs += [((p,), CREATURES) for p in patches if any(r["type"] == "Creature" for r in p[3])]
    separate = tuple(p for p in patches if (p[0] / "spells.json").is_file())
    if len(separate) > 1:
        runs.append((separate, ""))
    results = []
    with ThreadPoolExecutor(args.jobs) as pool:
        for (chosen, missing), lines in zip(runs, pool.map(start, runs)):
            what = chosen[0][0].name if len(chosen) == 1 else f"all {len(chosen)} together"
            if missing == CREATURES and not isinstance(lines, str):
                count, weak = weak_creatures(chosen[0][3], lines)
                results.append(f"{'FAIL' if weak else 'PASS'} {what}: {count} creatures have the magicka for their spells")
                results += [f"     {line}" for line in weak]
                continue
            if missing and missing != CREATURES:
                refused = isinstance(lines, str) and "Quitting peacefully" in lines
                results.append(f"{'PASS' if refused else 'FAIL'} {what}: the game doesn't start without {missing}")
                continue
            if isinstance(lines, str):
                results.append(f"FAIL {what}: {lines}")
                continue
            records = [r for p in chosen for r in p[3]]
            wrong = wrong_numbers(records, lines)
            applied = next(line for line in lines if line.startswith("SPELLS"))[7:]
            good = not wrong and applied.endswith("failed 0")
            results.append(f"{'PASS' if good else 'FAIL'} {what}: {sum(r['type'] == 'Spell' for r in records)} spells, {len(wrong)} differ from the patch; "
                           f"{applied} in the whole game")
            results += [f"     {line}" for line in wrong[:10]]
    print("\n".join("  " + line for line in results))
    failed = [line for line in results if line.startswith("FAIL")]
    print(f"patches: {'FAILED' if failed else 'ok'}, {len(runs) - len(failed)} of {len(runs)} checks passed")
    return not failed


TESTS = {"npcs": test_npcs, "spells": test_spells, "effects": test_effects, "scrolls": test_scrolls, "patches": test_patches}


def main() -> int:
    parser = argparse.ArgumentParser(description="Runs ESC's tests in the real OpenMW 0.51.")
    parser.add_argument("--openmw", type=Path, required=True, help="folder with the openmw program (0.51.0)")
    parser.add_argument("--data", type=Path, required=True, help="folder with Morrowind.esm, Tribunal.esm and Bloodmoon.esm")
    parser.add_argument("--models", type=Path, required=True, help="data folder of the OpenMW example suite's game_template")
    parser.add_argument("--mods", type=Path, help="folder with the plugins that the patches are for (only for that test)")
    parser.add_argument("--with", dest="with_", action="append", default=[], metavar="PLUGIN", help="a plugin in --mods to load for npcs; may be repeated")
    parser.add_argument("--jobs", type=int, default=4, help="copies of the game to run at once (default 4)")
    parser.add_argument("--timeout", type=int, default=300, help="seconds before a run is stopped (default 300)")
    parser.add_argument("tests", nargs="*", help=f"any of: {', '.join(TESTS)} (default: all)")
    args = parser.parse_args()
    unknown = set(args.tests) - set(TESTS)
    if unknown:
        parser.error(f"unknown test: {', '.join(sorted(unknown))}")
    for name in ("openmw", "data", "models"):
        setattr(args, name, getattr(args, name).resolve())
    if args.with_ and not args.mods:
        parser.error("--with needs --mods")
    args.mods = args.mods and args.mods.resolve()
    with tempfile.TemporaryDirectory(prefix="esc-engine-") as work:
        results = [TESTS[name](args, Path(work)) for name in (args.tests or TESTS)]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
