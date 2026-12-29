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
from spell_tags import ATTRIBUTES, EFFECTS, LARGE_AREA, LONG, LONG_POISON, SCHOOLS, SKILLS
from sync_spells import FOR_SALE, RANGE_NAMES, ROOT, SCROLL_GROUPS, display_name, flags_of, split_camel

OUTPUT = ROOT / "docs" / "SPELLS.md"
SCROLL_OUTPUT = ROOT / "docs" / "SCROLLS.md"
# Where the table of letters says more than the effect's name.
WORDS = {"Summon": "Summon (all creatures)", "BoundWeapon": "Bound weapon", "BoundArmor": "Bound armor", "DetectAnimal": "Detect Creature",
         "FrostDamage": "Frost Damage (cold)", "FrostShield": "Frost Shield (cold)", "FireShield": "Fire Shield (heat)",
         "LightningShield": "Lightning Shield (zap)", "SlowFall": "Slowfall (glide)"}
PERCENT = ("Resist", "Weakness", "Reflect", "SpellAbsorption", "Dispel", "Chameleon", "Blind", "Sound")

INTRO = """# The spells for sale

All {count} spells you can buy, with ESC's values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md).

- **Skill** is the skill at which the spell works 80% of the time, with Willpower 40, Luck 40 and full fatigue.
- **Gold** is the base price. Haggling changes it.

## How to read a name

`[DF1] Minor Flamebolt` is **D**estruction, **F**ire, tier **1**. `[RCT3&] Rilm's Gift` is **R**estoration, **C**ure Common Disease, **T**ouch, tier **3**, and it does something more. Scrolls use the same letters. The tag only tells you the spell's main effect.

1. **School:** {schools}.
2. **Effect:** one letter, that no other effect of the school has. See the table below. It is the effect's own first letter where that is free. The same letter can mean something else in another school.
3. **Attribute or skill**, only for an effect that works on one: `[RFS1] Troll Strength` is Fortify **S**trength.
4. **Reach**, only if it isn't the obvious one. Without a letter, a spell that helps you is on yourself, and a spell for or against others is ranged. **T** is touch. **R** is a ranged spell that you would expect on yourself, like `[MDR2] Dispel Other`.
5. **Tier:** higher is stronger. No number means there is only one, or no room: letters and number are at most 4 characters.
6. **Symbols**, at most one of the first five:

| Symbol | Meaning |
| --- | --- |
| **!** | A negative effect that lasts more than {long} s, like a curse. For a poison: more than {long_poison} s. |
| **&** | Two or more different effects. |
| **^** | Perfection, or nearly: 95% and up, often with a catch such as a short duration. |
| **?** | A gamble: you may get a lot or very little. |
| **~** | An uncommon spell in its family, without another effect. |
| **+** | An area of {area} feet or more. It always comes last and can join another symbol. |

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
        effects = "; ".join(f"**{code}** {WORDS.get(effect, split_camel(effect)).replace(' To ', ' to ')}" for code, effect in sorted(EFFECTS[letter].items()))
        lines.append(f"| {letter} {school} | {effects} |")
    return "\n".join(lines)


def target_table() -> str:
    def words(table: dict[str, str]) -> str:
        return "; ".join(f"**{letter}** {word}" for word, letter in table.items())

    return "\n".join([
        "| Works on | Letters |", "| --- | --- |",
        f"| Attributes | {words(ATTRIBUTES)}; **X** several |",
        f"| Skills | {words(SKILLS)}; **X** several, or another skill |",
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
                          schools=", ".join(f"**{k}** {v}" for k, v in SCHOOLS.items()),
                          long=LONG, long_poison=LONG_POISON, area=LARGE_AREA)]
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
