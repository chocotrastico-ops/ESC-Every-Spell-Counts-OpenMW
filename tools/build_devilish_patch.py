#!/usr/bin/env python3
"""Builds the plugin of the patch for Devilish Elemental Spells.

Devilish only turns a spell into its own version if the spell has a single effect. In this plugin, those spells
have ESC's magicka and ESC's hit without the burn or chill, which the edited Devilish files next to the plugin
add back. Devilish also takes names, and the numbers of spells that last four seconds, from its own files. This
script stops with the text it expects in them if they no longer agree with ESC.json.

Usage: python3 tools/build_devilish_patch.py [--converter tes3conv] [--check]
--check builds in a temporary folder and fails if the committed plugin differs.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

from build_esc import ROOT, canonical, find_converter, run_converter

FOLDER = ROOT / "patches" / "Devilish Elemental Spells"
OUTPUT = FOLDER / "ESC - Devilish Elemental Spells patch.ESP"
MASTERS = [["Morrowind.esm", 79837557], ["Tribunal.esm", 4565686], ["Bloodmoon.esm", 9631798],
           ["ESC - Every Spell Counts.ESP", 0], ["Devilish Elemental Spells.esp", 0]]  # OpenMW ignores the sizes

SECONDS = 4  # Devilish's streams, winds and channels hit once per second for four seconds
# Devilish's names behind ESC's tags. Its kinds of spell have their own letters for the reach:
# C = channel (a stream, wind or beam that lasts four seconds), V = volley (three splinters), J = jumps on.
SPELLS = {
    "fireball": "[DFiA1] Fireball",
    "cruel firebloom": "[DFiA1] Cruel Firebloom",
    "fireball_large": "[DFiA2] Greater Fireball",
    "fire storm": "[DFiC3] Fire Stream",
    "god's fire": "[DFiC4] Divine Fire Stream",
    "frostball": "[DFrV1] Lesser Ice Splinters",
    "frostball_large": "[DFrV2] Ice Splinters",
    "frost bolt": "[DFrV2] Great Ice Splinters",
    "frost storm": "[DFrC3] Ice Wind",
    "frostbloom": "[DFrC3] Strong Ice Wind",
    "god's frost": "[DFrC4] Great Ice Wind",
    "shock": "[DST1] Weak Shock",
    "shocking touch": "[DST2] Strong Shock",
    "shockbite": "[DST4] Great Shock",
    "spark": "[DSJ2] Weak Chain Lightning",
    "shockball": "[DSJ3] Chain Lightning",
    "wild shockbloom": "[DSJ~] Wild Chain Lightning",
    "smite the ungodly": "[DSJ3] Smiting Chain Lightning",
    "shockball_large": "[DSJ4] Strong Chain Lightning",
    "dire shockball": "[DSJ4] Great Chain Lightning",
    "lightning bolt": "[DSC5] Weak Lightning Channel",
    "lightning storm": "[DSC5] Strong Lightning Channel",
    "shockbloom": "[DSC6] Great Lightning Channel",
    "god's spark": "[DSC7] Divine Lightning Channel",
}
# Devilish casts every other spell with four seconds or more of one element as a stream too. Only the tag changes.
STREAMS = {
    "firebloom": "[DFiC3] Firebloom",
    "fireball_bar_uni": "[DFiC1] Barenziah's Fire",
    "brittlewind": "[DFrC5] Brittlewind",
}


def records() -> list[dict]:
    esc = {r["id"].lower(): r for r in json.loads((ROOT / "ESC.json").read_text(encoding="utf-8")) if r["type"] == "Spell"}
    spells = [{**esc[i], "name": name, "effects": esc[i]["effects"][:1]} for i, name in SPELLS.items()]
    spells += [{**esc[i], "name": name} for i, name in STREAMS.items()]
    header = {"type": "Header", "flags": "", "version": 1.3, "file_type": "Esp", "author": "chocotrastico-ops",
              "description": "Makes ESC - Every Spell Counts and Devilish Elemental Spells 3.6.8 work together. Load it last.",
              "num_objects": len(spells), "masters": MASTERS}
    return [header, *spells]


def check_lua(spells: list[dict]) -> None:
    """Devilish's edited files must have the plugin's names, and ESC's total damage spread over four seconds."""
    lua = "".join(f.read_text(encoding="utf-8") for f in sorted(FOLDER.rglob("*.lua")))
    for spell in spells:
        if spell["id"].lower() in STREAMS:
            continue
        name, cost, hit = spell["name"], spell["data"]["cost"], spell["effects"][0]
        if len(name) > 31:
            sys.exit(f"{name!r} is longer than 31 characters")
        low, high = (int(hit[f] * hit["duration"] / SECONDS + 0.5) for f in ("min_magnitude", "max_magnitude"))
        average = int((hit["min_magnitude"] + hit["max_magnitude"]) / 2 * hit["duration"] / SECONDS + 0.5)
        expected = [f"'{name}'"]
        if name.startswith("[DFiC"):
            expected = [f"'{name}',stream=true,lo={average},hi={average}"]
        elif name.startswith("[DFrC"):
            expected = [f"'{name}',cost={cost},damage={average}"]
        elif name.startswith("[DSC"):
            expected.append(f"cost={cost}, min={low}, max={high}")
        for text in expected:
            if text not in lua:
                sys.exit(f"{spell['id']}: expected {text!r} in the patch's Lua files")


def main() -> int:
    parser = argparse.ArgumentParser(description="Builds the plugin of the patch for Devilish Elemental Spells.")
    parser.add_argument("--converter", help="path to tes3conv (default: search PATH)")
    parser.add_argument("--check", action="store_true", help="fail if the committed plugin is out of date; write nothing")
    args = parser.parse_args()
    source = records()
    check_lua(source[1:])
    converter = find_converter(args.converter)
    with tempfile.TemporaryDirectory(prefix="esc-patch-") as folder:
        made, back = Path(folder) / "patch.json", Path(folder) / "back.json"
        plugin = Path(folder) / "patch.esp"
        made.write_text(json.dumps(source), encoding="utf-8")
        run_converter(converter, made, plugin)
        run_converter(converter, plugin, back)
        by_id = lambda r: r.get("id", "")  # the converter sorts the records its own way
        if canonical(sorted(source, key=by_id)) != canonical(sorted(json.loads(back.read_text(encoding="utf-8")), key=by_id)):
            sys.exit("The plugin doesn't hold the same data after a round trip.")
        if args.check:
            if not OUTPUT.is_file() or OUTPUT.read_bytes() != plugin.read_bytes():
                sys.exit(f"{OUTPUT.name} is out of date: run tools/build_devilish_patch.py")
            print(f"{OUTPUT.name} matches a fresh build.")
        else:
            shutil.copy2(plugin, OUTPUT)
            print(f"Built {OUTPUT.name}: {len(source) - 1} spells")
    return 0


if __name__ == "__main__":
    sys.exit(main())
