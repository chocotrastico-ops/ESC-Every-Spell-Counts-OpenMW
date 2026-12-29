#!/usr/bin/env python3
"""Build ESC.json (the plugin's canonical source) from the ESC spell and scroll tables.

The spell values are designed in Markdown tables (one file per school, plus the
NPC-only and creature spell files); see docs/DESIGN.md. Each table row carries the
spell ID, the new name, the ESC effects and the hand-set magicka cost. This tool
turns those rows into Spell records:

- Every spell in the tables gets its ESC name, effects and cost, with auto-calc turned
  off. The tag in front of the name is checked against the effects (spell_tags.py).
- A row with "new" in its Vanilla column is a spell of ESC's own.
- "always" behind the magicka means that the spell can't fail. Not for spells for sale.
- "no start" behind it means that no new character gets the spell for free. Needed when a spell
  that vanilla made too dear for that gets cheap.
- Every other vanilla spell is left out of the plugin, so it stays pure vanilla
  (decision 8).

design-creature-spells.md also lists the creatures that get another spell or more Speed (decisions 19, 22 and 26).

design-scrolls.md holds the scrolls. A new effect becomes an Enchanting record, a new name or
price a Book record; what a scroll keeps from vanilla is left out (decision 12).

economy.md in the same folder adds the game settings and the effect base costs whose
ESC value differs from vanilla (decision 9), and the price and weight of the antidotes (decision 28).

Before writing, every table row's "Vanilla" column is re-created from the masters and
compared, so a table that no longer matches the game data is caught.

Usage:
    python3 tools/sync_spells.py --design /path/to/spells Morrowind.esm Tribunal.esm Bloodmoon.esm
Needs tes3conv on PATH (or --converter). Only the standard library.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_npc_spell_data import (  # noqa: E402  (shared helpers and engine data)
    HARDCODED_FLAGS, NO_DURATION, NO_MAGNITUDE, TES3CONV_ALIASES, to_json,
)
import balance_checks  # noqa: E402
import check_rules  # noqa: E402
import spell_tags  # noqa: E402

OUTPUT = ROOT / "ESC.json"
SCHOOL_FILES = ["alteration", "conjuration", "destruction", "illusion", "mysticism", "restoration"]
OTHER_FILES = ["npc-spells", "creature-spells"]
SOLD_FILES = [f"design-{school}.md" for school in SCHOOL_FILES]
FOR_SALE = ROOT / "tools" / "spells_for_sale.json"  # used by make_spell_list.py
SCROLL_GROUPS = ROOT / "tools" / "scroll_groups.json"  # used by make_spell_list.py
CREATURE_HEADERS = ["| Creature | ID | Loses | Gets | Intelligence | Why |", "| Creature | ID | Loses | Gets | Intelligence | Speed | Why |"]
CREATURE_STATS = ["intelligence", "speed"]  # what a creature table may change
POTION_HEADER = "| Potion | ID | Gold before | Gold | Weight before | Weight | Why |"
SCROLL_HEADER = "| New name | Scroll | ID | Vanilla | ESC | Gold before | Gold | Why |"
VERSION = json.loads((ROOT / "main" / "ESC - Every Spell Counts" / "about.json").read_text(encoding="utf-8"))["version"]
DESCRIPTION = (
    f"ESC - Every Spell Counts {VERSION}: every vanilla spell and scroll reworked so it is usable, useful and worth casting. "
    "OpenMW 0.51+. Enable '[ESC] - [Every Spell Counts].omwscripts' too."
)

SPELL_VALUE_MULT = 20  # fSpellValueMult in economy.md; main() checks that they agree
BANDS = [(10, "Novice"), (46, "Apprentice"), (96, "Journeyman"), (146, "Expert")]
RANGES = {"Self": "OnSelf", "Touch": "OnTouch", "Target": "OnTarget"}
RANGE_NAMES = {v: k for k, v in RANGES.items()}
ATTRIBUTES = ["Strength", "Intelligence", "Willpower", "Agility", "Speed", "Endurance", "Personality", "Luck"]
SKILLS = [
    "Block", "Armorer", "MediumArmor", "HeavyArmor", "BluntWeapon", "LongBlade", "Axe", "Spear", "Athletics",
    "Enchant", "Destruction", "Alteration", "Illusion", "Conjuration", "Mysticism", "Restoration", "Alchemy",
    "Unarmored", "Security", "Sneak", "Acrobatics", "LightArmor", "ShortBlade", "Marksman", "Mercantile",
    "Speechcraft", "HandToHand",
]
PREFIXES = ["Absorb", "Damage", "Drain", "Fortify", "Restore"]
EFFECT_TEXT = re.compile(
    r"^(?P<n>.+?)(?: (?P<a>\d+)(?:-(?P<b>\d+))?)?(?: (?P<d>\d+)s)?(?: area (?P<ar>\d+))? (?P<r>Self|Touch|Target)$"
)


def split_camel(name: str) -> str:
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", name)


def flags_of(effect_id: str) -> int:
    key = effect_id.lower()
    return HARDCODED_FLAGS[TES3CONV_ALIASES.get(key, key)]


def display_name(effect: dict) -> str:
    """The name the design tables use for an effect (tes3conv's ID, split into words)."""
    me = effect["magic_effect"]
    for prefix in PREFIXES:
        if me == prefix + "Attribute":
            return f"{prefix} {effect['attribute']}"
        if me == prefix + "Skill":
            return f"{prefix} {split_camel(effect['skill'])}"
    return split_camel(me)


def effect_text(effect: dict) -> str:
    """Format one effect the way the design tables do."""
    flags = flags_of(effect["magic_effect"])
    text = display_name(effect)
    if not flags & NO_MAGNITUDE:
        a, b = effect["min_magnitude"], effect["max_magnitude"]
        text += f" {a}" + (f"-{b}" if b != a else "")
    # 0s: the game rolls the magnitude once (docs/DESIGN.md §2). 1s: only for effects such as Paralyze, where it isn't "at once".
    if effect["duration"] > 1 or not flags & NO_DURATION and (effect["duration"] == 0 or flags & NO_MAGNITUDE):
        text += f" {effect['duration']}s"
    if effect["area"]:
        text += f" area {effect['area']}"
    return text + " " + RANGE_NAMES[effect["range"]]


def build_name_index(effect_ids: list[str]) -> dict[str, tuple[str, str, str]]:
    """Lower-cased display name without spaces -> (magic_effect, skill, attribute)."""
    index: dict[str, tuple[str, str, str]] = {}
    for me in effect_ids:
        index[me.lower()] = (me, "None", "None")
    for prefix in PREFIXES:
        for attribute in ATTRIBUTES:
            index.setdefault((prefix + attribute).lower(), (prefix + "Attribute", "None", attribute))
        for skill in SKILLS:
            index.setdefault((prefix + skill).lower(), (prefix + "Skill", skill, "None"))
    return index


def parse_effect(text: str, index: dict, default_duration: dict[str, int]) -> dict:
    m = EFFECT_TEXT.match(text.strip())
    if not m:
        raise ValueError(f"cannot read effect {text!r}")
    key = m["n"].replace(" ", "").lower()
    if key not in index:
        raise ValueError(f"unknown effect name {m['n']!r} in {text!r}")
    me, skill, attribute = index[key]
    flags = flags_of(me)
    if m["a"] is None and not flags & NO_MAGNITUDE:
        raise ValueError(f"effect {text!r} needs a magnitude")
    if m["a"] is not None and flags & NO_MAGNITUDE and (m["a"], m["b"]) not in (("1", None), ("1", "1")):
        raise ValueError(f"effect {text!r} has no magnitude in game; only 1 may be written")
    a = int(m["a"]) if m["a"] is not None else 1
    b = int(m["b"]) if m["b"] is not None else a
    if m["d"] is not None:
        duration = int(m["d"])
    else:  # instant: the duration vanilla uses for this effect when it is instant (1 or 0)
        duration = default_duration.get(me, 0 if flags & NO_DURATION else 1)
    return {
        "magic_effect": me, "skill": skill, "attribute": attribute, "range": RANGES[m["r"]],
        "area": int(m["ar"] or 0), "duration": duration, "min_magnitude": a, "max_magnitude": b,
    }


def derived_columns(cost: int) -> dict[str, str]:
    """The school tables' columns that follow from the cost (docs/DESIGN.md §2.6, §4.8, §8.9)."""
    band = next((name for top, name in BANDS if cost <= top), "Master")
    return {
        "Skill band": band,
        "80% at skill": str(math.ceil((cost + 52) / 2)),
        "Casts (35 / 150)": f"{35 // cost} / {150 // cost}" if cost else "",
        "Gold": str(cost * SPELL_VALUE_MULT),
    }


def same_effect(a: dict, b: dict) -> bool:
    """True if two effects play the same in game (magnitude ignored where the effect has none,
    duration ignored where it has none, durations 0 and 1 both mean instant)."""
    flags = flags_of(a["magic_effect"])
    keys = ["magic_effect", "range", "area"]
    if flags & 0x1:  # TARGET_SKILL
        keys.append("skill")
    if flags & 0x2:  # TARGET_ATTRIBUTE
        keys.append("attribute")
    if not flags & NO_MAGNITUDE:
        keys += ["min_magnitude", "max_magnitude"]
    if any(a[k] != b[k] for k in keys):
        return False
    return bool(flags & NO_DURATION) or max(1, a["duration"]) == max(1, b["duration"])


def read_tables(folder: Path) -> list[dict]:
    """Every table row of the spell files: file, id, new name (or None), cost, ESC effects, vanilla text."""
    rows = []
    for stem in SCHOOL_FILES + OTHER_FILES:
        path = folder / f"design-{stem}.md"
        header = None
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("| New name |"):
                header = [c.strip() for c in line.strip().strip("|").split("|")]
                continue
            if header is None or not line.startswith("| ") or line.startswith("|---"):
                if not line.startswith("|"):
                    header = None
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != len(header):
                raise ValueError(f"{path.name}: row has {len(cells)} cells, header has {len(header)}: {line[:80]}")
            row = dict(zip(header, cells))
            cost, _, note = row["Magicka"].partition(" ")
            if note not in ("", "always", "no start"):
                raise ValueError(f"{path.name}: cannot read the magicka of {row['ID']}: {row['Magicka']!r}")
            rows.append({
                "file": path.name,
                "id": row["ID"].strip("`"),
                "name": row["New name"],
                "cost": int(cost),
                "always": note == "always",
                "no_start": note == "no start",
                "esc": row["ESC"].split("<br>"),
                "vanilla": row["Vanilla (magicka)"],
                "cells": row,
            })
    return rows


def read_economy(folder: Path) -> tuple[dict[str, tuple[float, float]], dict[str, tuple[float, float]]]:
    """economy.md's two tables, name -> (vanilla, ESC): game settings and effect base costs."""
    settings: dict[str, tuple[float, float]] = {}
    base_costs: dict[str, tuple[float, float]] = {}
    current = None
    for line in (folder / "economy.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("| Setting | Vanilla | ESC |"):
            current = settings
        elif line.startswith("| Effect | Vanilla base cost | ESC |"):
            current = base_costs
        elif not line.startswith("|"):
            current = None
        elif current is not None and not line.startswith("|---"):
            name, vanilla, esc = [c.strip() for c in line.strip().strip("|").split("|")][:3]
            m = re.match(r"\**(\d+(?:\.\d+)?)\**(?: |$)", esc)
            if m is None or name in current:
                raise ValueError(f"economy.md: cannot read row {line[:80]!r}")
            current[name] = (float(vanilla), float(m[1]))
    if not settings or not base_costs:
        raise ValueError("economy.md: the game settings or base cost table is missing")
    return settings, base_costs


def build_potions(path: Path, potions: dict[str, dict], errors: list[str]) -> list[dict]:
    """economy.md's potions: the master's whole record with another price and weight. Adds problems to errors."""
    records, in_table = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line == POTION_HEADER:
            in_table = True
        elif not line.startswith("|"):
            in_table = False
        elif in_table and not line.startswith("|---"):
            name, pid, gold_before, gold, weight_before, weight, _ = [c.strip() for c in line.strip().strip("|").split("|")]
            old = potions.get(pid.strip("`").lower())
            if old is None or (old["name"], old["data"]["value"], old["data"]["weight"]) != (name, int(gold_before), float(weight_before)):
                errors.append(f"economy.md: potion {pid} is not {name!r}, {gold_before} gold, weight {weight_before} in the masters")
                continue
            records.append(dict(old, data=dict(old["data"], value=int(gold), weight=float(weight))))
    if not records:
        errors.append("economy.md: the table of potions is missing")
    return sorted(records, key=lambda r: r["id"])


def read_creatures(path: Path) -> list[dict]:
    """The creatures of a table: id, the spells they lose, those they get, their Intelligence and Speed (or None)."""
    rows, columns = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line in CREATURE_HEADERS:
            columns = cells
        elif not line.startswith("|"):
            columns = None
        elif columns and not line.startswith("|---"):
            if len(cells) != len(columns):
                raise ValueError(f"{path.name}: row has {len(cells)} cells instead of {len(columns)}: {line[:80]}")
            row = dict(zip(columns, cells))
            rows.append({"name": row["Creature"], "id": row["ID"].strip("`"), "loses": re.findall(r"`([^`]+)`", row["Loses"]),
                         "gets": re.findall(r"`([^`]+)`", row["Gets"]), "why": row["Why"],
                         **{stat: int(row.get(stat.title()) or 0) or None for stat in CREATURE_STATS}})
    return rows


def build_creatures(rows: list[dict], creatures: dict[str, dict], spell_ids: set[str], errors: list[str],
                    copies: bool = False) -> list[dict]:
    """The master's whole Creature records, with only the table's changes. Adds problems to errors.
    copies: a row may also change nothing, to win over another mod's version."""
    records = []
    for row in rows:
        old = creatures.get(row["id"].lower())
        where = f"creature {row['id']!r}"
        if old is None or old["name"] != row["name"]:
            errors.append(f"{where}: no such creature called {row['name']!r}")
            continue
        new = dict(old, spells=list(old["spells"]), data=dict(old["data"]))
        known = [s.lower() for s in old["spells"]]
        unknown = [s for s in row["gets"] if s.lower() not in spell_ids or s.lower() in known]
        if unknown:
            errors.append(f"{where}: there is no spell {unknown[0]!r}, or it already knows it")
            continue
        lost = [s.lower() for s in row["loses"]]
        if lost:
            if any(known.count(s) != 1 for s in lost) or not row["gets"]:
                errors.append(f"{where}: it doesn't know {' and '.join(row['loses'])}, or gets nothing for it")
                continue
            new["spells"][known.index(lost[0])] = row["gets"][0]  # the first new spell takes the place of the first lost one
            new["spells"] = [s for s in new["spells"] if s.lower() not in lost] + row["gets"][1:]
        else:
            new["spells"] += row["gets"]
        new["data"].update({stat: row[stat] for stat in CREATURE_STATS if row[stat] is not None})
        if new == old and not copies:
            errors.append(f"{where}: nothing changes")
        records.append(new)
    return sorted(records, key=lambda r: r["id"])  # tes3conv's own order


def read_scrolls(path: Path) -> list[dict]:
    """The scroll table's rows; "esc" is None where the effect stays vanilla."""
    rows, group, in_table = [], None, False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            group = line[3:].strip()
        if line == SCROLL_HEADER:
            in_table = True
        elif not line.startswith("|"):
            in_table = False
        elif in_table and not line.startswith("|---"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != 8:
                raise ValueError(f"{path.name}: row has {len(cells)} cells instead of 8: {line[:80]}")
            new_name, name, sid, vanilla, esc, before, gold, _ = cells
            rows.append({
                "group": group, "new_name": new_name, "name": name, "id": sid.strip("`").lower(), "vanilla": vanilla.split("<br>"),
                "esc": None if esc == "unchanged" else esc.split("<br>"), "before": int(before), "gold": int(gold),
            })
    return rows


def build_scrolls(rows: list[dict], books: dict[str, dict], enchantments: dict[str, dict], index: dict,
                  default_duration: dict[str, int], sold: list[dict], errors: list[str]) -> tuple[list[dict], list[dict]]:
    """The Book and Enchanting records of the scrolls that change. Adds problems to errors."""
    scrolls = {i: b for i, b in books.items() if b["data"]["book_type"] == "Scroll" and b["enchanting"]}
    ids = [r["id"] for r in rows]
    errors += [f"scroll {i!r} is listed twice" for i in sorted({i for i in ids if ids.count(i) > 1})]
    errors += [f"scroll {i!r} is missing from the table" for i in sorted(set(scrolls) - set(ids))]
    users: dict[str, int] = {}
    for b in books.values():
        users[b["enchanting"].lower()] = users.get(b["enchanting"].lower(), 0) + 1
    new_books, new_enchantments, final = [], [], []
    for row in rows:
        where = f"scroll {row['id']!r}"
        book = scrolls.get(row["id"])
        if book is None:
            errors.append(f"{where}: no such scroll in the masters")
            continue
        ench = enchantments[book["enchanting"].lower()]
        try:
            vanilla = [parse_effect(t, index, default_duration) for t in row["vanilla"]]
            effects = None if row["esc"] is None else [parse_effect(t, index, default_duration) for t in row["esc"]]
        except ValueError as exc:
            errors.append(f"{where}: {exc}")
            continue
        if row["name"] != book["name"] or row["before"] != book["data"]["value"] or len(vanilla) != len(
            ench["effects"]) or not all(same_effect(x, y) for x, y in zip(vanilla, ench["effects"])):
            errors.append(f"{where}: name, vanilla effect or old price does not match the masters")
        if effects is not None:
            if len(effects) > 8:
                errors.append(f"{where}: {len(effects)} effects (the game allows 8)")
            if ench["data"]["enchant_type"] != "CastOnce" or users[book["enchanting"].lower()] > 1:
                errors.append(f"{where}: its enchantment is shared or not single-use; it can't be changed")
            new_enchantments.append(dict(ench, effects=effects))
        if row["gold"] != book["data"]["value"] or row["new_name"] != book["name"]:
            new_books.append(dict(book, name=row["new_name"], data=dict(book["data"], value=row["gold"])))
        if row["new_name"] != book["name"]:
            errors += [f"{where}: {p}" for p in spell_tags.check_name(row["new_name"], effects or ench["effects"])]
        final.append({"id": row["id"], "name": row["new_name"], "gold": row["gold"], "effects": effects or ench["effects"],
                      "special": row["group"].startswith("Special")})
    errors += balance_checks.check_scrolls(final) + balance_checks.check_scroll_conventions(final, sold)
    new_books.sort(key=lambda r: r["id"])
    new_enchantments.sort(key=lambda r: r["id"])
    return new_books, new_enchantments


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("masters", nargs=3, type=Path, help="Morrowind.esm Tribunal.esm Bloodmoon.esm")
    parser.add_argument("--design", type=Path, required=True, help="folder with the design-*.md spell tables")
    parser.add_argument("--converter", default="tes3conv")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    converter = shutil.which(args.converter) or args.converter

    spells: dict[str, dict] = {}
    mgef: dict[str, dict] = {}
    gmst: dict[str, dict] = {}
    books: dict[str, dict] = {}
    enchantments: dict[str, dict] = {}
    creatures: dict[str, dict] = {}
    potions: dict[str, dict] = {}
    worn: set[str] = set()  # enchantments on anything that is not a book
    with tempfile.TemporaryDirectory() as tmp:
        for esm in args.masters:
            for rec in to_json(converter, esm, Path(tmp)):
                if rec["type"] == "Spell":
                    spells[rec["id"].lower()] = rec  # a later master's version wins
                elif rec["type"] == "MagicEffect":
                    mgef[rec["effect_id"]] = rec
                elif rec["type"] == "GameSetting":
                    gmst[rec["id"]] = rec
                elif rec["type"] == "Book":
                    books[rec["id"].lower()] = rec
                elif rec["type"] == "Enchanting":
                    enchantments[rec["id"].lower()] = rec
                elif rec["type"] == "Creature":
                    creatures[rec["id"].lower()] = rec
                elif rec["type"] == "Alchemy":
                    potions[rec["id"].lower()] = rec
                elif rec.get("enchanting"):
                    worn.add(rec["enchanting"].lower())
    effect_ids = list(mgef)
    index = build_name_index(effect_ids)

    # The duration vanilla stores for an instant effect, per effect type (most common value of 0 or 1).
    counts: dict[str, dict[int, int]] = {}
    for rec in spells.values():
        for e in rec["effects"]:
            if e["duration"] <= 1:
                counts.setdefault(e["magic_effect"], {}).setdefault(e["duration"], 0)
                counts[e["magic_effect"]][e["duration"]] += 1
    default_duration = {me: max(c, key=c.get) for me, c in counts.items()}

    errors: list[str] = []
    warnings: list[str] = []  # table cells that are out of date but do not change the plugin
    design: dict[str, dict] = {}
    for row in read_tables(args.design):
        sid = row["id"].lower()
        where = f"{row['file']}: {row['id']!r}"
        is_new = row["vanilla"] == "new"  # ESC's own spell, not in the masters
        if is_new and sid not in spells:
            spells[sid] = {"type": "Spell", "flags": "", "id": row["id"], "name": "", "effects": [],
                           "data": {"spell_type": "Spell", "cost": 0, "flags": ""}}
        elif is_new or sid not in spells:
            errors.append(f"{row['file']}: spell ID {row['id']!r} is {'already in the game' if is_new else 'unknown'}")
            continue
        rec = spells[sid]
        try:
            # The "Vanilla" column must describe the masters' record: proves the table and this
            # parser read effects the way the game data stores them.
            text, cost = ("", "0") if is_new else re.fullmatch(r"(.+) \((\d+)\)", row["vanilla"]).groups()
            vanilla = [parse_effect(t, index, default_duration) for t in text.split("<br>") if t]
            effects = [parse_effect(t, index, default_duration) for t in row["esc"]]
        except (ValueError, AttributeError) as exc:
            errors.append(f"{where}: {exc}")
            continue
        if int(cost) != rec["data"]["cost"] or len(vanilla) != len(rec["effects"]) or not all(
            same_effect(x, y) for x, y in zip(vanilla, rec["effects"])
        ):
            errors.append(f"{where}: vanilla column {row['vanilla']!r} does not match the masters' record")
        # Writing the parsed effects back out and reading them again must give the same effects.
        again = [parse_effect(effect_text(e), index, default_duration) for e in effects]
        if again != effects:
            errors.append(f"{where}: effects do not round-trip")
        if len(effects) > check_rules.most_effects(sid):
            errors.append(f"{where}: {len(effects)} effects (at most {check_rules.most_effects(sid)})")
        errors += [f"{where}: {p}" for p in spell_tags.check_name(row["name"], effects)]
        if "Skill band" in row["cells"]:  # not in the creature table
            stale = [col for col, want in derived_columns(row["cost"]).items() if row["cells"].get(col) != want]
            if stale:
                warnings.append(f"{where}: column(s) {', '.join(stale)} do not match magicka {row['cost']}")
        new = {"name": row["name"], "cost": row["cost"], "effects": effects,
               "sold": row["file"] in SOLD_FILES, "file": row["file"], "always": row["always"], "no_start": row["no_start"]}
        if new["sold"] and new["always"]:
            errors.append(f"{where}: a spell for sale must be able to fail")
        if sid in design:
            # A spell may be listed twice (e.g. under two creatures); both rows must agree.
            old = design[sid]
            if any(old[k] != new[k] for k in ("cost", "effects", "name", "always", "no_start")):
                errors.append(f"{where}: listed twice with different values")
            continue
        design[sid] = new

    records = []
    changed = 0
    for sid, rec in spells.items():
        data = rec["data"]
        if data["spell_type"] != "Spell":
            if sid in design:
                errors.append(f"{sid!r} is a {data['spell_type']}, not a Spell")
            continue
        flags = [f.strip() for f in data["flags"].split("|") if f.strip()]
        if sid not in design:
            continue  # stays pure vanilla
        d = design[sid]
        # A spell for sale must be able to fail (docs/DESIGN.md §2.2).
        drop = {"AUTO_CALCULATE", "ALWAYS_SUCCEEDS"} if d["sold"] else {"AUTO_CALCULATE"}
        if d["no_start"]:
            drop.add("PC_START_SPELL")
        if d["always"] and "ALWAYS_SUCCEEDS" not in flags:
            flags.append("ALWAYS_SUCCEEDS")
        new_flags = " | ".join(f for f in flags if f not in drop)
        records.append(dict(rec, name=d["name"], effects=d["effects"],
                            data=dict(data, cost=d["cost"], flags=new_flags)))
        changed += 1

    records.sort(key=lambda r: r["id"])  # tes3conv's own order, so the build round-trip matches

    # Game settings and effect base costs: the master's whole record with one number changed.
    settings, base_costs = read_economy(args.design)
    if settings.get("fSpellValueMult", (0, 0))[1] != SPELL_VALUE_MULT:
        errors.append(f"economy.md: fSpellValueMult is not {SPELL_VALUE_MULT}; update SPELL_VALUE_MULT too")
    new_settings, new_effects = [], []
    for name, (vanilla, esc) in settings.items():
        rec = gmst.get(name)
        if rec is None or float(rec["value"]["data"]) != vanilla:
            errors.append(f"economy.md: {name} is not {vanilla:g} in the masters")
        elif esc != vanilla:
            number = type(rec["value"]["data"])(esc)
            new_settings.append(dict(rec, value=dict(rec["value"], data=number)))
    for name, (vanilla, esc) in base_costs.items():
        rec = mgef.get(name.replace(" ", ""))
        if rec is None or float(rec["data"]["base_cost"]) != vanilla:
            errors.append(f"economy.md: base cost of {name} is not {vanilla:g} in the masters")
        elif esc != vanilla:
            new_effects.append(dict(rec, data=dict(rec["data"], base_cost=esc)))
    costs = {me: rec["data"]["base_cost"] for me, rec in mgef.items()}
    costs.update({name.replace(" ", ""): esc for name, (_, esc) in base_costs.items()})
    sold = [r for r in records if design[r["id"].lower()]["sold"]]
    errors += balance_checks.check(sold, costs)
    scroll_rows = read_scrolls(args.design / "design-scrolls.md")
    new_books, new_enchantments = build_scrolls(scroll_rows, books, enchantments, index, default_duration, sold, errors)
    errors += [f"enchantment {r['id']!r} is also on a weapon, armor or clothing"
               for r in new_enchantments if r["id"].lower() in worn]
    new_creatures = build_creatures(read_creatures(args.design / "design-creature-spells.md"), creatures, set(spells), errors)
    new_potions = build_potions(args.design / "economy.md", potions, errors)
    missing = set(design) - {r["id"].lower() for r in records}
    errors += [f"designed spell {m!r} was not written" for m in sorted(missing)]
    for w in warnings:
        print("warning:", w)
    if errors:
        for e in errors:
            print("error:", e)
        print(f"{len(errors)} error(s); {args.output} not written.")
        return 1

    new_settings.sort(key=lambda r: r["id"])
    new_effects.sort(key=lambda r: effect_ids.index(r["effect_id"]))
    records = new_settings + new_effects + records + new_creatures + new_enchantments + new_books + new_potions

    header = {
        "type": "Header", "flags": "", "version": 1.3, "file_type": "Esp",
        "author": "chocotrastico-ops", "description": DESCRIPTION, "num_objects": len(records),
        "masters": [[name, p.stat().st_size] for name, p in zip(
            ["Morrowind.esm", "Tribunal.esm", "Bloodmoon.esm"], args.masters)],
    }
    args.output.write_text(json.dumps([header] + records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.output == OUTPUT:
        for_sale = {
            school: sorted((sid for sid, d in design.items() if d["file"] == f"design-{school}.md"))
            for school in SCHOOL_FILES
        }
        FOR_SALE.write_text(json.dumps(for_sale, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        groups: dict[str, list[dict[str, str]]] = {}
        for row in scroll_rows:
            groups.setdefault(row["group"], []).append(
                {"id": row["id"], "name": row["new_name"], "enchantment": books[row["id"]]["enchanting"].lower()})
        SCROLL_GROUPS.write_text(json.dumps(groups, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{args.output.name}: {changed} designed spells, {len(new_books)} scroll names and prices, "
          f"{len(new_enchantments)} scroll effects, {len(new_settings)} game settings, "
          f"{len(new_effects)} effect base costs, {len(new_creatures)} creatures, {len(new_potions)} potions, {len(records)} records.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
