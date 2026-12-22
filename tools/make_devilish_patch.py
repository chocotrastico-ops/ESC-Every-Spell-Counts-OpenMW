#!/usr/bin/env python3
"""Writes the spell data of the patch for Devilish Elemental Spells from ESC.json.

Usage: python3 tools/make_devilish_patch.py [--check]
--check fails if the committed file is out of date and writes nothing.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "patches" / "Devilish Elemental Spells" / "scripts" / "ESC_Devilish" / "spells.lua"

# The ESC spells that Devilish 3.6.8 turns into its own, by its own word for the element. Not here:
# - its Chain Lightning spells (Spark, Shockball and so on): they only jump under the name Devilish gives them;
# - the fire and frost touch spells: Devilish shows its effects on them as they are.
SPELLS = {
    "fire": ("fireball", "cruel firebloom", "fireball_large", "fire storm", "god's fire"),
    "ice": ("frostball", "frostball_large", "frost bolt", "frost storm", "frostbloom", "god's frost"),
    "shock": ("lightning bolt", "lightning storm", "shockbloom", "god's spark"),
}
EFFECTS = {"fire": "FireDamage", "ice": "FrostDamage", "shock": "ShockDamage"}


def lua(spell: dict, kind: str) -> str:
    effects = spell["effects"]
    if len(effects) != (1 if kind == "shock" else 2) or any(
        e["magic_effect"] != EFFECTS[kind] or e["range"] != "OnTarget" for e in effects
    ):
        sys.exit(f"{spell['id']}: the patch expects {EFFECTS[kind]} on Target, a hit and (not for shock) what lingers")
    parts = [f"name = {json.dumps(spell['name'])}, cost = {spell['data']['cost']}, kind = '{kind}'"]
    for key, e in zip(("hit", "linger"), effects):
        parts.append(f"{key} = {{ low = {e['min_magnitude']}, high = {e['max_magnitude']}, "
                     f"duration = {max(1, e['duration'])}, area = {e['area']} }}")
    return f"    [{json.dumps(spell['id'].lower())}] = {{\n        " + ",\n        ".join(parts) + ",\n    },\n"


def main() -> int:
    records = {r["id"].lower(): r for r in json.loads((ROOT / "ESC.json").read_text(encoding="utf-8")) if r["type"] == "Spell"}
    text = "-- Made by tools/make_devilish_patch.py from ESC.json. Don't edit it by hand.\nreturn {\n"
    text += "".join(lua(records[i], kind) for kind, ids in SPELLS.items() for i in ids) + "}\n"
    if "--check" in sys.argv[1:]:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != text:
            print(f"{OUTPUT.relative_to(ROOT)} is out of date: run python3 tools/make_devilish_patch.py")
            return 1
        print(f"{OUTPUT.relative_to(ROOT)} matches ESC.json.")
        return 0
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
