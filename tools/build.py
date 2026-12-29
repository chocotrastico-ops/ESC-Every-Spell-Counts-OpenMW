#!/usr/bin/env python3
"""Builds everything from one command: ESC, its spell lists, the patches and the installer.

    python3 tools/build.py                                    # after a new number in VERSION, or a change to a script
    python3 tools/build.py --design SPELLS --data DATA        # after a change to the private spell tables
    python3 tools/build.py --check                            # is everything up to date? Changes nothing except dist/

--design is the folder with the private tables. --data is a folder with Morrowind.esm, Tribunal.esm and Bloodmoon.esm.
If it also has the plugins that the patches are for, the patches are read from their tables again too.

VERSION holds the only version number. This tool writes it into ESC.json and the README, and the other tools take it from there.
It stops at the first step that fails. Needs tes3conv and luajit. Otherwise only the Python standard library.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from build_esc import find_converter
from build_fomod import read_about, read_version

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
NPC_DATA = ROOT / "main" / "ESC - Every Spell Counts" / "scripts" / "ESC" / "npc_spell_data.lua"
MASTERS = ("Morrowind.esm", "Tribunal.esm", "Bloodmoon.esm")
# Where the number stands, besides VERSION: file -> the text around it.
STAMPS = {
    "ESC.json": r'("description": "ESC - Every Spell Counts )[\d.]+(: )',
    "README.md": r"(all patches are version \*\*)[\d.]+(\*\*)",
}


def stamp(check: bool) -> None:
    version = read_version(ROOT)
    for name, pattern in STAMPS.items():
        path = ROOT / name
        old = path.read_text(encoding="utf-8")
        new, count = re.subn(pattern, rf"\g<1>{version}\g<2>", old)
        if count != 1:
            sys.exit(f"{name}: expected the version number in one place, found {count}.")
        if new == old:
            continue
        if check:
            sys.exit(f"{name} has another version than VERSION ({version}): run tools/build.py")
        path.write_text(new, encoding="utf-8")
        print(f"{name}: version {version}")


def run(tool: str, *arguments: object) -> None:
    print(f"\n== {tool}", flush=True)
    if subprocess.run([sys.executable, TOOLS / tool, *map(str, arguments)]).returncode:
        sys.exit(f"Stopped: {tool} failed.")


def read_tables(design: Path, data: Path, converter: str, check: bool) -> None:
    """The private tables and the master files -> ESC.json and npc_spell_data.lua."""
    masters = [data / name for name in MASTERS]
    if not check:
        run("sync_spells.py", "--design", design, "--converter", converter, *masters)
        run("gen_npc_spell_data.py", "--converter", converter, *masters)
        return
    with tempfile.TemporaryDirectory(prefix="esc-check-") as folder:
        for tool, more, committed in (("sync_spells.py", ("--design", design), ROOT / "ESC.json"), ("gen_npc_spell_data.py", (), NPC_DATA)):
            fresh = Path(folder) / committed.name
            run(tool, *more, "--converter", converter, "--output", fresh, *masters)
            if fresh.read_bytes() != committed.read_bytes():
                sys.exit(f"{committed.name} is out of date: run tools/build.py with --design and --data")


def main() -> int:
    parser = argparse.ArgumentParser(description="Builds ESC, its patches and the installer.")
    parser.add_argument("--design", type=Path, help="folder with the private spell tables and economy.md")
    parser.add_argument("--data", type=Path, help="folder with the three master files, and the other mods' plugins if you have them")
    parser.add_argument("--converter", help="path to tes3conv (default: search PATH)")
    parser.add_argument("--check", action="store_true", help="fail if something is out of date; change nothing except dist/")
    args = parser.parse_args()
    if bool(args.design) != bool(args.data):
        parser.error("--design and --data go together")
    converter = find_converter(args.converter)
    check = ["--check"] if args.check else []

    stamp(args.check)
    patch_tables: list[object] = []
    if args.design:
        read_tables(args.design, args.data, converter, args.check)
        needs = {name for folder in (ROOT / "patches").iterdir() if folder.is_dir() for name, _ in read_about(folder)["needs"]}
        missing = sorted(name for name in needs if not (args.data / name).is_file())
        if missing:
            print(f"\nThe patches keep their saved spells, because {args.data} lacks {', '.join(missing)}.")
        elif not args.check:
            patch_tables = ["--design", args.design, "--data", args.data]
    run("check_rules.py")
    run("check_script_tables.py")
    run("build_esc.py", "--converter", converter, *check)
    run("make_spell_list.py", *check)
    run("build_patches.py", "--converter", converter, *check, *patch_tables)
    run("build_fomod.py")
    print("\nEverything is up to date." if args.check else "\nEverything is built.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
