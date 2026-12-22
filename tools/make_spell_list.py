#!/usr/bin/env python3
"""Writes docs/SPELLS.md and docs/SCROLLS.md, the public lists of spells and scrolls, from ESC.json.

tools/spells_for_sale.json (written by sync_spells.py) says which spells are for sale
and in which school; tools/scroll_groups.json (same) puts every scroll in a group. The values come from ESC.json, which is the plugin.

Usage: python3 tools/make_spell_list.py [--check]
--check fails if a committed list is out of date and writes nothing.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from gen_npc_spell_data import NO_MAGNITUDE
from spell_tags import ATTRIBUTES, FUNCTIONS, SCHOOLS, TARGETS
from sync_spells import FOR_SALE, RANGE_NAMES, ROOT, SCROLL_GROUPS, display_name, flags_of

OUTPUT = ROOT / "docs" / "SPELLS.md"
SCROLL_OUTPUT = ROOT / "docs" / "SCROLLS.md"
PERCENT = ("Resist", "Weakness", "Reflect", "SpellAbsorption", "Dispel", "Chameleon", "Blind", "Sound")

INTRO = """# The spells for sale

All {count} spells you can buy, with ESC's values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md).

- **Skill** is the skill at which the spell works 80% of the time, with Willpower 40, Luck 40 and full fatigue.
- **Gold** is the base price. Haggling changes it.

## How to read a name

`[DFiA1] Fireball` is **D**estruction, **Fi**re, **A**rea, tier **1**. `[RRF2] Stamina` is **R**estoration, **R**estore, **F**atigue, tier **2**. Every part starts with a capital, and scrolls use the same letters.

1. **School:** {schools}.
2. **What it does:** one or two letters, see the first table.
3. **What it works on**, if there is a choice: see the second table. Several targets stand one after the other: `[RCDBT3] Rilm's Gift` cures **D**isease and **B**light by **T**ouch.
4. **How it reaches:** **T** is touch and **A** is an area. No T means ranged, or on yourself for a spell that helps you. **R** is only there when you would expect yourself: a cure or a Dispel for someone else.
5. **Tier:** higher is stronger. **~** is a creative variant, and no number means there is only one. **!** is a curse that only enemies cast.

{letters}

{targets}
"""

SCROLL_INTRO = """# The scrolls

The {count} scrolls in the plugin, with the new values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md), section 16.

- **vanilla** means that ESC leaves that part as it is in the original game.
- **Gold** is the base price. Haggling changes it, and you sell for about half.
- The letters in front of each name are explained in [SPELLS.md](SPELLS.md#how-to-read-a-name). A number on a scroll means there is a weaker or stronger version.
- The other {rest} scrolls are quest items and special finds. They are not in the plugin and stay fully vanilla, name included.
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


def effects_and_range(effects: list[dict]) -> tuple[str, str]:
    # The effects of one spell can have different ranges; name each one only then.
    ranges = {e["range"] for e in effects}
    words = [effect_words(e) + (f" ({RANGE_NAMES[e['range']]})" if len(ranges) > 1 else "") for e in effects]
    where = " / ".join(sorted(RANGE_NAMES[r] for r in ranges)) if len(ranges) == 1 else "Mixed"
    return " + ".join(words), where


def letter_table() -> str:
    lines = ["| School | Letters |", "| --- | --- |"]
    for letter, school in SCHOOLS.items():
        codes = [f"**{code}** {meaning}" for (s, code), (meaning, _) in FUNCTIONS.items() if s == letter]
        lines.append(f"| {letter} {school} | {'; '.join(codes)} |")
    return "\n".join(lines)


def target_table() -> str:
    def words(pairs) -> str:
        return "; ".join(f"**{letters}** {word}" for letters, word in pairs)

    return "\n".join([
        "| Works on | Letters |", "| --- | --- |",
        f"| Attributes | {words((v, k) for k, v in ATTRIBUTES.items())}; **Atr** several attributes, or the one that the name says (Restore Agility) |",
        "| Skills | the first three letters, like **Alc** Alchemy |",
        f"| The rest | {words(TARGETS.items())} |",
    ])


def spell_row(record: dict, gold_per_magicka: float) -> str:
    cost = record["data"]["cost"]
    words, where = effects_and_range(record["effects"])
    skill = max(0, math.ceil((cost + 52) / 2))
    return f"| {record['name']} | {words} | {where} | {cost} | {skill} | {cost * gold_per_magicka:,.0f} |"


def make_list() -> str:
    records = json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))
    spells = {r["id"].lower(): r for r in records if r["type"] == "Spell"}
    gold = next(r["value"]["data"] for r in records if r.get("id") == "fSpellValueMult")
    schools = json.loads(FOR_SALE.read_text(encoding="utf-8"))
    lines = [INTRO.format(count=sum(map(len, schools.values())), letters=letter_table(), targets=target_table(),
                          schools=", ".join(f"**{k}** {v}" for k, v in SCHOOLS.items()))]
    for school, ids in schools.items():
        lines.append(f"## {school.capitalize()} ({len(ids)})\n")
        lines.append("| Spell | Effect | Range | Magicka | Skill | Gold |\n| --- | --- | --- | --- | --- | --- |")
        # The game's own order: by name, ignoring case ("~" comes after every letter).
        lines += [spell_row(spells[i], gold) for i in sorted(ids, key=lambda i: spells[i]["name"].lower())]
        lines.append("")
    return "\n".join(lines)


def make_scroll_list() -> str:
    records = json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))
    data = json.loads(SCROLL_GROUPS.read_text(encoding="utf-8"))
    books = {r["id"].lower(): r for r in records if r["type"] == "Book"}
    enchantments = {r["id"].lower(): r for r in records if r["type"] == "Enchanting"}
    count, body = 0, []
    for group, scrolls in data.items():
        rows = []
        for scroll in scrolls:
            book, enchantment = books.get(scroll["id"]), enchantments.get(scroll["enchantment"])
            if not book and not enchantment:
                continue
            words, where = effects_and_range(enchantment["effects"]) if enchantment else ("vanilla", "vanilla")
            gold = f"{book['data']['value']:,}" if book else "vanilla"
            rows.append(f"| {scroll['name']} | {words} | {where} | {gold} |")
        if rows:
            body += [f"## {group} ({len(rows)})\n", "| Scroll | Effect | Range | Gold |\n| --- | --- | --- | --- |", *rows, ""]
        count += len(rows)
    rest = sum(map(len, data.values())) - count
    return "\n".join([SCROLL_INTRO.format(count=count, rest=rest)] + body)


def main() -> int:
    failed = False
    for output, text in ((OUTPUT, make_list()), (SCROLL_OUTPUT, make_scroll_list())):
        if "--check" not in sys.argv[1:]:
            output.write_text(text, encoding="utf-8")
            print(f"{output.name}: {text.count(chr(10))} lines")
        elif not output.exists() or output.read_text(encoding="utf-8") != text:
            print(f"docs/{output.name} is out of date. Run python3 tools/make_spell_list.py.")
            failed = True
        else:
            print(f"docs/{output.name} matches ESC.json.")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
