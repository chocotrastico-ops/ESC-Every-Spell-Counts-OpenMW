#!/usr/bin/env python3
"""Check the rules of the canonical ESC.json source.

Structure: one Header record first, the declared object count, record IDs, and the
three masters in load order; only game settings, magic effects (whole records, positive
values), spells, scrolls (Book and Enchanting records), potions and whole Creature records.
Spell records: no auto-calc (docs/DECISIONS.md, decision 4),
1 to 8 effects (one spell has 10), whole non-negative costs, names the game can show (at most 31
characters, Windows-1252), a tag that fits the effects (spell_tags.py), no name used twice,
valid effect fields. Scrolls: the same for names, still scrolls, still single-use,
a price of at least 1, valid effect fields. Potions: a price of at least 1, a weight above 0,
valid effect fields. Balance itself is not checked here:
it lives in the spell tables (docs/DESIGN.md) that tools/sync_spells.py reads.

Exit code 0: no structural errors.
Exit code 1: one or more structural errors.
Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import spell_tags


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "ESC.json"
MASTERS = ["Morrowind.esm", "Tribunal.esm", "Bloodmoon.esm"]
RANGES = {"OnSelf", "OnTouch", "OnTarget"}
MOST_EFFECTS = 8  # as many as any spell of the game has
MORE_EFFECTS = {"esc_saints_malison": 10}  # tested in OpenMW: all ten work (decision 40)


def check(records: Any) -> tuple[list[str], Counter[str]]:
    errors: list[str] = []
    counts: Counter[str] = Counter()

    if not isinstance(records, list) or not records:
        return ["ESC.json must be a non-empty JSON array of TES3 records."], counts

    headers = [
        (index, item)
        for index, item in enumerate(records)
        if isinstance(item, dict) and item.get("type") == "Header"
    ]
    if len(headers) != 1:
        errors.append(f"Expected exactly one Header record; found {len(headers)}.")
        return errors, counts
    if headers[0][0] != 0:
        errors.append("The Header record must be the first JSON element.")

    header = headers[0][1]
    for field in ("version", "file_type", "author", "description", "num_objects", "masters"):
        if field not in header:
            errors.append(f"Header is missing required field {field!r}.")

    if header.get("file_type") != "Esp":
        errors.append(
            f"Header file_type is {header.get('file_type')!r}; expected 'Esp'."
        )

    num_objects = header.get("num_objects")
    if not isinstance(num_objects, int) or isinstance(num_objects, bool):
        errors.append("Header num_objects must be an integer.")
    elif num_objects != len(records) - 1:
        errors.append(
            f"Header num_objects is {num_objects}, but the JSON contains "
            f"{len(records) - 1} non-header records."
        )

    masters = header.get("masters")
    if not isinstance(masters, list):
        errors.append("Header masters must be a list.")
    else:
        for index, master in enumerate(masters):
            if (
                not isinstance(master, list)
                or len(master) != 2
                or not isinstance(master[0], str)
                or not master[0]
                or not isinstance(master[1], int)
                or isinstance(master[1], bool)
            ):
                errors.append(
                    f"Header master at index {index} must be [non-empty filename, integer size]."
                )
        names = [m[0] for m in masters if isinstance(m, list) and m]
        if names != MASTERS:
            errors.append(f"Header masters are {names}; expected {MASTERS} in this order.")

    enchantments = {r["id"].casefold(): r.get("effects") or [] for r in records
                    if isinstance(r, dict) and r.get("type") == "Enchanting" and isinstance(r.get("id"), str)}
    names: dict[str, list[str]] = {"Spell": [], "Book": []}
    seen: dict[tuple[str, str], str] = {}
    for index, record in enumerate(records):
        if index == headers[0][0]:
            continue
        if not isinstance(record, dict):
            errors.append(f"Record at JSON index {index} is not an object.")
            continue

        record_type = record.get("type")
        record_id = record.get("effect_id" if record_type == "MagicEffect" else "id")
        if not isinstance(record_type, str) or not record_type:
            errors.append(f"Record at JSON index {index} has no non-empty type.")
            continue
        counts[record_type] += 1

        if not isinstance(record_id, str) or not record_id:
            errors.append(
                f"{record_type} record at JSON index {index} has no non-empty string id."
            )
            continue

        key = (record_type.casefold(), record_id.casefold())
        if key in seen:
            errors.append(
                f"Duplicate {record_type} record ID (case-insensitive): "
                f"{record_id!r} and {seen[key]!r}."
            )
        else:
            seen[key] = record_id

        if record_type in names and isinstance(record.get("name"), str):
            names[record_type].append(record["name"])
        if record_type == "Spell":
            errors += check_spell(record)
        elif record_type == "Book":
            data = record.get("data", {})
            errors += check_text(f"Book {record_id!r}", record)
            errors += check_tag(record, enchantments.get(str(record.get("enchanting")).casefold()))
            if data.get("book_type") != "Scroll" or not record.get("enchanting"):
                errors.append(f"Book {record_id!r}: only scrolls with an enchantment belong in the plugin.")
            value = data.get("value")
            if not isinstance(value, int) or isinstance(value, bool) or value < 1:
                errors.append(f"Book {record_id!r}: price must be a whole number of at least 1; found {value!r}.")
            for field in ("name", "mesh", "icon", "text"):
                if not record.get(field):
                    errors.append(f"Book {record_id!r}: {field} is empty; the plugin replaces the whole record.")
        elif record_type == "Enchanting":
            if record.get("data", {}).get("enchant_type") != "CastOnce":
                errors.append(f"Enchanting {record_id!r}: a scroll's enchantment must be CastOnce.")
            errors += check_effects(f"Enchanting {record_id!r}", record.get("effects"))
        elif record_type == "Alchemy":
            data = record.get("data", {})
            errors += check_text(f"Potion {record_id!r}", record) + check_effects(f"Potion {record_id!r}", record.get("effects"))
            if not isinstance(data.get("value"), int) or data["value"] < 1 or not data.get("weight", 0) > 0 or "AUTO_CALCULATE" in str(data.get("flags")):
                errors.append(f"Potion {record_id!r}: needs a price of at least 1 set by hand, and a weight above 0; found {data}.")
            for field in ("name", "mesh", "icon"):
                if not record.get(field):
                    errors.append(f"Potion {record_id!r}: {field} is empty; the plugin replaces the whole record.")
        elif record_type == "Creature":
            errors += check_creature(record)
        elif record_type == "GameSetting":
            value = record.get("value", {}).get("data")
            if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
                errors.append(f"GameSetting {record_id!r}: value must be a number above 0; found {value!r}.")
        elif record_type == "MagicEffect":
            value = record.get("data", {}).get("base_cost")
            if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
                errors.append(f"MagicEffect {record_id!r}: base_cost must be a number above 0; found {value!r}.")
            for field in ("icon", "texture", "description"):
                if not record.get(field):
                    errors.append(f"MagicEffect {record_id!r}: {field} is empty; the plugin replaces the whole record.")
        else:
            errors.append(f"Unexpected record type {record_type!r} ({record_id!r}).")

    for kind, used in names.items():
        errors += spell_tags.check_unique(used, "spells" if kind == "Spell" else "scrolls")
        if not errors:
            errors += spell_tags.check_groups(used)
    return errors, counts


def check_tag(record: dict[str, Any], effects: Any) -> list[str]:
    """The tag must fit the effects. A scroll with vanilla effects is only checked by sync_spells.py."""
    name = str(record.get("name"))
    where = f"{record['type']} {record['id']!r}: "
    try:
        spell_tags.split(name)
        return [where + p for p in spell_tags.check_name(name, effects)] if effects else []
    except (ValueError, KeyError, TypeError) as exc:
        return [where + str(exc)]


def check_text(where: str, record: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for field, value in (("id", record["id"]), ("name", record.get("name"))):
        if not isinstance(value, str):
            errors.append(f"{where}: {field} must be a string.")
            continue
        if len(value) > 31:
            errors.append(f"{where}: {field} {value!r} is {len(value)} characters; the game shows at most 31.")
        try:
            value.encode("cp1252")
        except UnicodeEncodeError:
            errors.append(f"{where}: {field} {value!r} has characters outside Windows-1252.")
    return errors


def check_spell(record: dict[str, Any]) -> list[str]:
    where = f"Spell {record['id']!r}"
    errors = check_text(where, record) + check_tag(record, record.get("effects"))
    data = record.get("data", {})
    flags = str(data.get("flags", ""))
    if data.get("spell_type") == "Spell" and "AUTO_CALCULATE" in flags:
        errors.append(f"{where}: auto-calc is on; ESC sets every spell's cost by hand (decision 4).")
    cost = data.get("cost")
    if not isinstance(cost, int) or isinstance(cost, bool) or cost < 0:
        errors.append(f"{where}: cost must be a whole number of at least 0; found {cost!r}.")
    return errors + check_effects(where, record.get("effects"), most_effects(record["id"]))


def check_creature(record: dict[str, Any]) -> list[str]:
    where = f"Creature {record['id']!r}"
    errors = check_text(where, record)
    spells = record.get("spells")
    if not isinstance(spells, list) or not spells or len({str(s).casefold() for s in spells}) != len(spells):
        errors.append(f"{where}: needs a list of different spells.")
    for field in ("mesh", "data", "ai_data"):
        if not record.get(field):
            errors.append(f"{where}: {field} is empty; the plugin replaces the whole record.")
    return errors


def most_effects(spell_id: str) -> int:
    return MORE_EFFECTS.get(spell_id.lower(), MOST_EFFECTS)


def check_effects(where: str, effects: Any, most: int = MOST_EFFECTS) -> list[str]:
    errors: list[str] = []
    if not isinstance(effects, list) or not 1 <= len(effects) <= most:
        errors.append(f"{where}: must have 1 to {most} effects.")
        return errors
    for i, e in enumerate(effects, start=1):
        if e.get("range") not in RANGES:
            errors.append(f"{where}, effect {i}: range {e.get('range')!r} is not one of {sorted(RANGES)}.")
        for field in ("area", "duration", "min_magnitude", "max_magnitude"):
            v = e.get(field)
            if not isinstance(v, int) or isinstance(v, bool) or v < 0:
                errors.append(f"{where}, effect {i}: {field} must be a whole number of at least 0.")
        if isinstance(e.get("min_magnitude"), int) and isinstance(e.get("max_magnitude"), int):
            if e["min_magnitude"] > e["max_magnitude"]:
                errors.append(f"{where}, effect {i}: min_magnitude is above max_magnitude.")
        if e.get("range") == "OnSelf" and e.get("area"):
            errors.append(f"{where}, effect {i}: a Self effect cannot have an area.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check ESC.json against the current rules."
    )
    parser.add_argument(
        "source",
        nargs="?",
        default=str(SOURCE),
        help="Path to the canonical JSON file (defaults to ESC.json).",
    )
    args = parser.parse_args()

    try:
        records = json.loads(Path(args.source).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Could not read {args.source}: {exc}", file=sys.stderr)
        return 1

    errors, counts = check(records)
    for error in errors:
        print(f"error: {error}")

    if counts:
        summary = ", ".join(
            f"{count} {record_type}" for record_type, count in sorted(counts.items())
        )
    else:
        summary = "no data records"

    print(
        f"Checked {summary}: {len(errors)} error(s). "
        "Balance is not checked here; see docs/DESIGN.md."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
