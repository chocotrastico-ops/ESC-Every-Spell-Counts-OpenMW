#!/usr/bin/env python3
"""Writes docs/SPELLS.md, the public list of the spells for sale, from ESC.json.

tools/spells_for_sale.json (written by sync_spells.py) says which spells are for sale
and in which school. The values come from ESC.json, which is the plugin.

Usage: python3 tools/make_spell_list.py [--check]
--check fails if the committed list is out of date and writes nothing.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from gen_npc_spell_data import NO_MAGNITUDE
from sync_spells import FOR_SALE, RANGE_NAMES, ROOT, display_name, flags_of

OUTPUT = ROOT / "docs" / "SPELLS.md"
PERCENT = ("Resist", "Weakness", "Reflect", "SpellAbsorption", "Dispel", "Chameleon", "Blind", "Sound")

INTRO = """# The spells for sale

All {count} spells you can buy, with ESC's values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md).

- **(T)** is Touch, **(R)** is Ranged, **A** means it hits an area, and **~** is a creative variant.
- **Skill** is the skill at which the spell works 80% of the time, with Willpower 40, Luck 40 and full fatigue.
- **Gold** is the base price. Haggling changes it.
"""


def effect_words(effect: dict) -> str:
    text = display_name(effect)
    if not flags_of(effect["magic_effect"]) & NO_MAGNITUDE:
        low, high = effect["min_magnitude"], effect["max_magnitude"]
        text += f" {low}" + (f"-{high}" if high != low else "")
        if effect["magic_effect"].startswith(PERCENT):
            text += "%"
    if effect["duration"] > 1:
        text += f" for {effect['duration']} s"
    if effect["area"]:
        text += f", area {effect['area']}"
    return text


def spell_row(record: dict, gold_per_magicka: float) -> str:
    cost = record["data"]["cost"]
    # The effects of one spell can have different ranges; name each one only then.
    ranges = {e["range"] for e in record["effects"]}
    words = [effect_words(e) + (f" ({RANGE_NAMES[e['range']]})" if len(ranges) > 1 else "") for e in record["effects"]]
    where = " / ".join(sorted(RANGE_NAMES[r] for r in ranges)) if len(ranges) == 1 else "Mixed"
    skill = max(0, math.ceil((cost + 52) / 2))
    return f"| {record['name']} | {' + '.join(words)} | {where} | {cost} | {skill} | {cost * gold_per_magicka:,.0f} |"


def make_list() -> str:
    records = json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))
    spells = {r["id"].lower(): r for r in records if r["type"] == "Spell"}
    gold = next(r["value"]["data"] for r in records if r.get("id") == "fSpellValueMult")
    schools = json.loads(FOR_SALE.read_text(encoding="utf-8"))
    lines = [INTRO.format(count=sum(map(len, schools.values())))]
    for school, ids in schools.items():
        lines.append(f"## {school.capitalize()} ({len(ids)})\n")
        lines.append("| Spell | Effect | Range | Magicka | Skill | Gold |\n| --- | --- | --- | --- | --- | --- |")
        # The game's own order: by name, ignoring case ("~" comes after every letter).
        lines += [spell_row(spells[i], gold) for i in sorted(ids, key=lambda i: spells[i]["name"].lower())]
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    text = make_list()
    if "--check" in sys.argv[1:]:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != text:
            print("docs/SPELLS.md is out of date. Run python3 tools/make_spell_list.py.")
            return 1
        print("docs/SPELLS.md matches ESC.json.")
        return 0
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"{OUTPUT.name}: {text.count(chr(10))} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
