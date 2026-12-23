#!/usr/bin/env python3
"""Runs ESC in the real OpenMW 0.51, without a screen, and checks the result.

  npcs    Spawns every auto-stat NPC twice, once without ESC and once with it, and
          fails if an NPC loses a spell it has in vanilla.
  spells  Applies every spell with a hand-set cost (all of ESC's, plus vanilla's own)
          to an NPC and fails on any error.
  effects Casts Demoralize, Frenzy, Burden, Vitality and Powerwell on people and checks
          that they do what they should.
  scrolls Compares every scroll's price and effects in the game with ESC.json, applies each
          one, and casts the riskier ones on people.
  tr      Loads the patch for Tamriel Rebuilt with TR's own files (--tr DIR): the game must show its
          names, costs and effects, apply every spell, and refuse to start if a parent is missing.
          Skipped without --tr.

Usage:
    python3 dev/engine_tests/run.py --openmw DIR --data "Data Files" --models DIR [npcs] [spells] [effects] [scrolls] [tr]

See README.md in this folder for what each folder must hold. Linux only (needs xvfb).
Standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
MASTERS = ("Morrowind.esm", "Tribunal.esm", "Bloodmoon.esm")
ESC = ("ESC - Every Spell Counts.ESP", "ESC - Every Spell Counts.omwscripts")
TR = ("Tamriel_Data.esm", "TR_Mainland.esm")
TR_PATCH = ROOT / "patches" / "Tamriel Rebuilt"
TAG = "[ESC test] "


def run_game(args, work: Path, name: str, scripts: str, with_esc: bool, part: int = 0, parts: int = 1,
             more_data: tuple = (), content: tuple = ()) -> list[str]:
    """Starts one copy of the game with one test script; returns the lines it printed. content replaces the usual plugins."""
    config = work / name
    mod = config / "mod"
    shutil.copytree(HERE / "mod", mod)
    (mod / "scripts/esc_test/part.lua").write_text(f"return {{ part = {part}, parts = {parts} }}\n")
    shutil.copy(HERE / "settings.cfg", config)
    data = [args.models, args.data] + ([ROOT] if with_esc else []) + list(more_data) + [mod]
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


def npc_spells(args, work: Path, with_esc: bool) -> dict[str, set[str]]:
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
            npc, spells = line[4:].split("|", 1)
            result[npc] = {s for s in spells.split(",") if s}
    return result


def test_npcs(args, work: Path) -> bool:
    vanilla = npc_spells(args, work, False)
    esc = npc_spells(args, work, True)
    if vanilla.keys() != esc.keys():
        print(f"npcs: FAILED, {len(vanilla)} NPCs without ESC but {len(esc)} with it")
        return False
    missing = {npc: vanilla[npc] - esc[npc] for npc in vanilla if vanilla[npc] - esc[npc]}
    extra = {npc: esc[npc] - vanilla[npc] for npc in vanilla if esc[npc] - vanilla[npc]}
    for npc, spells in sorted(missing.items()):
        print(f"  {npc} lost {', '.join(sorted(spells))}")
    print(
        f"npcs: {'FAILED' if missing else 'ok'}, {len(vanilla)} NPCs, "
        f"{sum(1 for s in vanilla.values() if s)} with vanilla spells; "
        f"{len(missing)} lost spells ({sum(map(len, missing.values()))} in all); "
        f"{len(extra)} know extra ones ({sum(map(len, extra.values()))} in all, allowed: decision 8)"
    )
    return bool(vanilla) and not missing


def test_spells(args, work: Path) -> bool:
    lines = run_game(args, work, "spells", "esc_spells.omwscripts", True)
    failed = [line for line in lines if line.startswith("FAIL")]
    names = dict(line[5:].split("|", 1) for line in lines if line.startswith("NAME "))
    failed += [f"FAIL {r['id']}: its name in the game is {names.get(r['id'].lower())!r}"
               for r in json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))
               if r["type"] == "Spell" and names.get(r["id"].lower()) != r["name"]]
    print("\n".join(failed[:10] + [f"spells: {'FAILED' if failed else 'ok'}, {next(l for l in lines if l.startswith('SPELLS'))[7:]}"]))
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
    print("\n".join("  " + line for line in wrong[:10] + results))
    failed = [line for line in results if line.startswith("FAIL")]
    print(f"scrolls: {'FAILED' if failed else 'ok'}, {len(results) - len(failed)} of {len(results)} checks passed")
    return not failed


def test_tr(args, work: Path) -> bool:
    if not args.tr:
        print("tr: skipped, it needs --tr")
        return True
    patch = next(TR_PATCH.glob("*.ESP")).name
    content = (*MASTERS, *TR, *ESC, patch)

    def start(missing: str) -> list[str] | str:
        """The lines that the test printed, or the error if the game didn't start."""
        # Without a parent the game gives up at once, but its process stays until it is stopped.
        wait = argparse.Namespace(**{**vars(args), "timeout": 25}) if missing else args
        try:
            return run_game(wait, work, f"tr-{missing or 'all'}", "esc_spells.omwscripts", True, more_data=(args.tr, TR_PATCH),
                            content=tuple(c for c in content if c != missing))
        except SystemExit as exc:
            return str(exc)

    runs = ["", *TR, ESC[0]]
    with ThreadPoolExecutor(args.jobs) as pool:
        lines, *without = pool.map(start, runs)
    if isinstance(lines, str):
        print(lines)
        return False
    results = []
    for missing, text in zip(runs[1:], without):
        refused = isinstance(text, str) and "Quitting peacefully" in text
        results.append(f"{'PASS' if refused else 'FAIL'} The game doesn't start without {missing}")
    in_game = {kind: dict(line[len(kind) + 1:].split("|", 1) for line in lines if line.startswith(kind + " "))
               for kind in ("NAME", "NUMBERS")}
    records = json.loads((TR_PATCH / "spells.json").read_text(encoding="utf-8"))
    wrong = []
    for r in records:
        cost, *effects = in_game["NUMBERS"].get(r["id"].lower(), "none").split(";")
        numbers = [[int(x) for x in e.split(",")[1:]] for e in effects]
        fields = ("min_magnitude", "max_magnitude", "duration", "area")
        # The game may show 1 where the record says 0, or the other way round, for effects without that number.
        clean = lambda rows: [[max(1, x) if i in (1, 2) else x for i, x in enumerate(row)] for row in rows]
        if (in_game["NAME"].get(r["id"].lower()), cost) != (r["name"], str(r["data"]["cost"])) or \
                clean(numbers) != clean([[e[f] for f in fields] for e in r["effects"]]):
            wrong.append(f"{r['id']}: the game shows {in_game['NAME'].get(r['id'].lower())!r}, {cost}, {numbers}")
    results.append(f"{'FAIL' if wrong else 'PASS'} The game shows the patch's names, costs and effects: "
                   f"{len(records)} spells, {len(wrong)} differences")
    applied = next(line for line in lines if line.startswith("SPELLS"))[7:]
    results.append(f"{'PASS' if applied.endswith('failed 0') else 'FAIL'} Every spell can be applied: {applied}")
    print("\n".join("  " + line for line in wrong[:10] + results))
    failed = [line for line in results if line.startswith("FAIL")]
    print(f"tr: {'FAILED' if failed else 'ok'}, {len(results) - len(failed)} of {len(results)} checks passed")
    return not failed


TESTS = {"npcs": test_npcs, "spells": test_spells, "effects": test_effects, "scrolls": test_scrolls, "tr": test_tr}


def main() -> int:
    parser = argparse.ArgumentParser(description="Runs ESC's tests in the real OpenMW 0.51.")
    parser.add_argument("--openmw", type=Path, required=True, help="folder with the openmw program (0.51.0)")
    parser.add_argument("--data", type=Path, required=True, help="folder with Morrowind.esm, Tribunal.esm and Bloodmoon.esm")
    parser.add_argument("--models", type=Path, required=True, help="data folder of the OpenMW example suite's game_template")
    parser.add_argument("--tr", type=Path, help="folder with Tamriel_Data.esm and TR_Mainland.esm (only for that test)")
    parser.add_argument("--jobs", type=int, default=4, help="copies of the game to run at once (default 4)")
    parser.add_argument("--timeout", type=int, default=300, help="seconds before a run is stopped (default 300)")
    parser.add_argument("tests", nargs="*", help=f"any of: {', '.join(TESTS)} (default: all)")
    args = parser.parse_args()
    unknown = set(args.tests) - set(TESTS)
    if unknown:
        parser.error(f"unknown test: {', '.join(sorted(unknown))}")
    for name in ("openmw", "data", "models"):
        setattr(args, name, getattr(args, name).resolve())
    args.tr = args.tr and args.tr.resolve()
    with tempfile.TemporaryDirectory(prefix="esc-engine-") as work:
        results = [TESTS[name](args, Path(work)) for name in (args.tests or TESTS)]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
