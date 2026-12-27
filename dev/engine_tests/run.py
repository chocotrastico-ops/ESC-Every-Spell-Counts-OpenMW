#!/usr/bin/env python3
"""Runs ESC in the real OpenMW 0.51, without a screen, and checks the result.

  npcs    Spawns every auto-stat NPC twice, once without ESC and once with it, and
          fails if an NPC who sells spells loses one it has in vanilla. With ESC it spawns the other
          NPCs too. Whoever doesn't sell spells must not know the ones that npc_spells.lua keeps for
          sellers and experts, nor the odd or useless ones and the extras that the game adds (decisions 30 and 34), and
          whoever has spells in vanilla must keep some. Bandit's Cure must go to everyone with Restoration
          20 or more who isn't a vendor, and Blind to auto-stat people with Illusion 40 or more.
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
    python3 dev/engine_tests/run.py --openmw DIR --data "Data Files" --models DIR [npcs] [spells] [effects] [scrolls] [patches]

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
BLIND = "blindself"
EXTRA = "touchdrain conjuration"  # the test gives it to every auto-stat person; the script picks it for nobody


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
    restoration: float
    skills: dict[str, float]
    sells: str  # "spells", "goods" or nothing


def npc_spells(args, work: Path, with_esc: bool) -> dict[str, Npc]:
    """Every NPC that the test spawned."""
    name = "esc" if with_esc else "vanilla"
    with ThreadPoolExecutor(args.jobs) as pool:
        runs = pool.map(
            lambda i: run_game(args, work, f"{name}{i}", "esc_npcs.omwscripts", with_esc, i, args.jobs), range(args.jobs)
        )
        lines = [line for run in runs for line in run]
    failed = [line for line in lines if line.startswith("FAIL")]
    if failed:
        sys.exit("\n".join(failed[:10]))
    result = {}
    for line in lines:
        if line.startswith("NPC "):
            npc, spells, restoration, destruction, alteration, illusion, sells = line[4:].split("|")
            result[npc] = Npc({s for s in spells.split(",") if s}, float(restoration),
                              {"destruction": float(destruction), "alteration": float(alteration), "illusion": float(illusion)}, sells)
    return result


def limited_spells() -> tuple[set[str], dict[str, str], int]:
    """From npc_spells.lua: the spells only sellers keep, the ones for experts with their skill, and the skill needed."""
    script = (MAIN / "scripts/ESC/npc_spells.lua").read_text(encoding="utf-8")
    sellers = set(re.findall(r"'([^']+)'", re.search(r"SELLERS_ONLY = \{(.*?)\n\}", script, re.S)[1]))
    rows = re.search(r"EXPERTS_ONLY = \{(.*?)\}\n", script)[1]
    experts = {quoted or bare: skill for quoted, bare, skill in re.findall(r"(?:\['([^']+)'\]|(\w+)) = '(\w+)'", rows)}
    return sellers, experts, int(re.search(r"EXPERT_SKILL = (\d+)", script)[1])


def lua_strings(block: str) -> set[str]:
    return {a or b for a, b in re.findall(r"\"([^\"]+)\"|'([^']+)'", re.sub(r"--.*", "", block))}


def useless_spells() -> set[str]:
    """From npc_spells.lua: the spells that only sellers and hand-written lists keep (decisions 34 and 38)."""
    script = (MAIN / "scripts/ESC/npc_spells.lua").read_text(encoding="utf-8")
    return lua_strings(re.search(r"USELESS = \{(.*?)\n\}", script, re.S)[1])


def odd_spells() -> tuple[set[str], set[str]]:
    """From npc_spells.lua: the spells no auto-stat enemy keeps, and the cures by touch that only sellers keep."""
    script = (MAIN / "scripts/ESC/npc_spells.lua").read_text(encoding="utf-8")
    return (lua_strings(re.search(r"ODD = \{\}\nfor _, id in ipairs\(\{(.*?)\n\}\)", script, re.S)[1]),
            lua_strings(re.search(r"TOUCH_CURES = \{(.*?)\}", script)[1]))


def test_npcs(args, work: Path) -> bool:
    vanilla = npc_spells(args, work, False)
    esc = npc_spells(args, work, True)
    if not vanilla or vanilla.keys() - esc.keys():
        print(f"npcs: FAILED, {len(vanilla.keys() - esc.keys())} of {len(vanilla)} NPCs are gone with ESC")
        return False

    sellers_only, experts, needed = limited_spells()
    records = json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))
    known = {r["id"].lower() for r in records if r["type"] == "Spell"}.union(*(npc.spells for npc in vanilla.values()))
    known |= set(re.findall(r'id = "([^"]+)"', (MAIN / "scripts/ESC/npc_spell_data.lua").read_text(encoding="utf-8")))
    odd, touch_cures = odd_spells()
    useless = useless_spells()
    unknown = (sellers_only | experts.keys() | odd | touch_cures | useless) - known
    curses = {s for npc in vanilla.values() for s in npc.spells if "curse" in s}
    lost, forbidden, swapped, extra, wrong_cure, wrong_blind, empty = {}, {}, {}, {}, [], [], []
    for name, npc in esc.items():
        should_cure = npc.restoration >= 20 and not npc.sells
        if (BANDITS_CURE in npc.spells) != should_cure:
            wrong_cure.append(f"{name} should {'' if should_cure else 'not '}know Bandit's Cure")
        before = vanilla[name].spells if name in vanilla else npc.spells
        extra[name] = npc.spells - before - {BANDITS_CURE}
        if npc.sells == "spells":
            lost[name] = before - npc.spells
        else:
            limits = sellers_only | {i for i, skill in experts.items() if npc.skills[skill] < needed}
            limits |= touch_cures
            if name in vanilla:  # auto-stat people; whoever has one of these by hand keeps it
                limits |= curses | odd | useless | {EXTRA}
                if before and not npc.spells:
                    empty.append(name)
                if not npc.sells and npc.skills["illusion"] >= 40 and BLIND not in npc.spells:
                    wrong_blind.append(name)
            forbidden[name] = npc.spells & limits
            swapped[name] = before - npc.spells - limits
    lost, forbidden, swapped, extra = ({n: s for n, s in d.items() if s} for d in (lost, forbidden, swapped, extra))

    for what, found in (("lost", lost), ("should not know", forbidden)):
        for name, spells in sorted(found.items())[:20]:
            print(f"  {name} {what} {', '.join(sorted(spells))}")
    print("".join(f"  {line}\n" for line in wrong_cure[:20]), end="")
    total = lambda found: f"{len(found)} NPCs ({sum(map(len, found.values()))} spells)"
    sellers = sum(npc.sells == "spells" for npc in esc.values())
    print(f"npcs: {'FAILED' if lost else 'ok'}, {sellers} of {len(esc)} NPCs sell spells, and {total(lost)} of them lost any")
    print(f"npcs: {'FAILED' if forbidden or unknown else 'ok'}, {total(forbidden)} know spells that only sellers or experts may know, a curse, or an odd, useless or extra spell"
          + (f"; no such spell: {', '.join(sorted(unknown))}" if unknown else ""))
    print(f"npcs: for information, {total(extra)} know other ones than in vanilla (decisions 8, 21 and 30); "
          f"{total(swapped)} lost others when the places were filled again")
    print(f"npcs: {'FAILED' if wrong_cure else 'ok'}, {sum(BANDITS_CURE in npc.spells for npc in esc.values())} NPCs know Bandit's Cure, "
          f"{len(wrong_cure)} wrong")
    print(f"npcs: {'FAILED' if wrong_blind else 'ok'}, {sum(BLIND in npc.spells for npc in esc.values())} NPCs know Blind, "
          f"{len(wrong_blind)} should but don't {wrong_blind[:10] or ''}")
    print(f"npcs: {'FAILED' if empty else 'ok'}, {len(empty)} NPCs have spells in vanilla and none with ESC {empty[:10] or ''}")
    return not (lost or forbidden or unknown or wrong_cure or wrong_blind or empty)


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
    parser.add_argument("--jobs", type=int, default=4, help="copies of the game to run at once (default 4)")
    parser.add_argument("--timeout", type=int, default=300, help="seconds before a run is stopped (default 300)")
    parser.add_argument("tests", nargs="*", help=f"any of: {', '.join(TESTS)} (default: all)")
    args = parser.parse_args()
    unknown = set(args.tests) - set(TESTS)
    if unknown:
        parser.error(f"unknown test: {', '.join(sorted(unknown))}")
    for name in ("openmw", "data", "models"):
        setattr(args, name, getattr(args, name).resolve())
    args.mods = args.mods and args.mods.resolve()
    with tempfile.TemporaryDirectory(prefix="esc-engine-") as work:
        results = [TESTS[name](args, Path(work)) for name in (args.tests or TESTS)]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
