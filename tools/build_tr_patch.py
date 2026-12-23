#!/usr/bin/env python3
"""Builds the patch for Tamriel Rebuilt: ESC's numbers and name tags for the 72 spells that TR's vendors sell.

  1. With --design and --data: design-tr.md and the master files -> spells.json and SPELLS.md in the patch's folder.
     This is where the rules for patches are checked (docs/DESIGN.md §17): the other mod's effects, reach and area
     stay, and only fire and frost may get ESC's burn and chill on top.
  2. Without them: spells.json -> the plugin. Needs no master files, so CI can do it.

Usage:
    python3 tools/build_tr_patch.py [--design /path/to/spells --data "Data Files"] [--converter tes3conv]
    python3 tools/build_tr_patch.py --check     fails if the committed plugin is out of date; writes nothing
--data is a folder with the three game masters, Tamriel_Data.esm and TR_Mainland.esm.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

import balance_checks
import check_rules
import spell_tags
from build_esc import PLUGIN_NAME, ROOT, canonical, find_converter, run_converter
from gen_npc_spell_data import to_json
from make_spell_list import effects_and_range
from sync_spells import (
    FOR_SALE, SPELL_VALUE_MULT, build_name_index, effect_text, parse_effect, read_economy, same_effect,
)

FOLDER = ROOT / "patches" / "Tamriel Rebuilt"
SOURCE = FOLDER / "spells.json"
SPELL_LIST = FOLDER / "SPELLS.md"
OUTPUT = FOLDER / "ESC - Tamriel Rebuilt patch.ESP"
# Load order: the game doesn't start if one of these is missing. OpenMW ignores the sizes.
MASTERS = [["Morrowind.esm", 79837557], ["Tribunal.esm", 4565686], ["Bloodmoon.esm", 9631798],
           ["Tamriel_Data.esm", 17199325], ["TR_Mainland.esm", 244642958], [PLUGIN_NAME, 0]]
HEADER = "| New name | TR name | ID | TR now (magicka) | ESC | Magicka | Why |"

# TR's idea comes first (Remmy), so these may break ESC's rule against worse copies: (worse, better) -> why.
WORSE_COPIES = {
    ("concealment", "tr_m4_tj_spiderinvis"): "Spider's Crawl takes 40 Speed from you",
    ("medusa's gaze", "tr_m7_baezaparalyze"): "Light that Holds keeps TR's strength",
    ("dispel", "t_com_mys_removeenchantment"): "Remove Enchantment is only Dispel 100, so it is a twin",
    ("t_com_mys_removeenchantment", "dispel"): "the same twin",
    ("t_com_alt_fuchongentledescent", "slowfall"): "a lower Slow Fall falls faster, which isn't worse",
}
OWN_BURN = {"t_com_des_ignitefoe"}  # Remmy's: 0-4 for 60 s and 1 for 65 s, so that it burns on for 5 s
SIGNATURES = {"FireDamage": (0.20, 5), "FrostDamage": (0.10, 3)}  # part of the hit, seconds
LIST_INTRO = """# Tamriel Rebuilt's spells with ESC's numbers

The {count} spells that Tamriel Rebuilt's vendors sell, as they are in **{plugin}**. This list is made by `tools/build_tr_patch.py`, so don't edit it by hand. The letters in front of each name are explained in [ESC's spell list](../../docs/SPELLS.md#how-to-read-a-name). **Gold** is the base price, before haggling.
"""


def shape(effect: dict) -> tuple:
    """What a patch may never change in an effect of the other mod."""
    return tuple(effect[k] for k in ("magic_effect", "skill", "attribute", "range", "area"))


def check_design(spell: dict, original: dict) -> list[str]:
    """The other mod's effects stay, in order, with their reach and area. Fire and frost may get a second effect."""
    errors, left, last = [], list(original["effects"]), None
    for e in spell["effects"]:
        if left and shape(e) == shape(left[0]):
            left.pop(0)
            last = e
            continue
        if last is None or shape(e) != shape(last) or e["magic_effect"] not in SIGNATURES:
            errors.append(f"{effect_text(e)!r} is not in the original")
            continue
        part, wait = SIGNATURES[e["magic_effect"]]
        want = tuple(max(1, int(last[k] * max(1, last["duration"]) * part / wait + 0.5))
                     for k in ("min_magnitude", "max_magnitude"))
        if spell["id"].lower() not in OWN_BURN and (*want, wait) != (e["min_magnitude"], e["max_magnitude"], e["duration"]):
            errors.append(f"the burn or chill must be {want[0]}-{want[1]} for {wait} s")
    return errors + [f"lost the original's {effect_text(e)!r}" for e in left]


def read_table(path: Path) -> list[tuple[str, dict]]:
    """(school, cells) of every row of design-tr.md."""
    rows, school, columns = [], "", [c.strip() for c in HEADER.strip("|").split("|")]
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            school = line[3:].strip()
        elif line.startswith("| ["):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != len(columns):
                sys.exit(f"{path.name}: a row has {len(cells)} cells instead of {len(columns)}: {line[:80]}")
            rows.append((school, dict(zip(columns, cells))))
        elif line.startswith("| New name") and line != HEADER:
            sys.exit(f"{path.name}: the header must be {HEADER}")
    return rows


def sync(design: Path, data: Path, converter: str) -> None:
    """design-tr.md + master files -> spells.json and SPELLS.md."""
    spells: dict[str, dict] = {}
    base_costs: dict[str, float] = {}
    with tempfile.TemporaryDirectory() as tmp:
        for name, _ in MASTERS[:-1]:
            for rec in to_json(converter, data / name, Path(tmp)):
                if rec["type"] == "Spell":
                    spells[rec["id"].lower()] = rec
                elif rec["type"] == "MagicEffect":
                    base_costs[rec["effect_id"]] = rec["data"]["base_cost"]
    index = build_name_index(list(base_costs))
    base_costs |= {name.replace(" ", ""): esc for name, (_, esc) in read_economy(design)[1].items()}

    errors, records, text, last_school = [], [], [], ""
    for school, row in read_table(design / "design-tr.md"):
        sid = row["ID"].strip("`")
        original = spells.get(sid.lower())
        if original is None:
            errors.append(f"unknown spell ID {sid!r}")
            continue
        try:
            before, cost = re.fullmatch(r"(.+) \((\d+)\)", row["TR now (magicka)"]).groups()
            before = [parse_effect(t, index, {}) for t in before.split("<br>")]
            effects = [parse_effect(t, index, {}) for t in row["ESC"].split("<br>")]
        except (ValueError, AttributeError) as exc:
            errors.append(f"{sid!r}: {exc}")
            continue
        if (row["TR name"], int(cost), len(before)) != (original["name"], original["data"]["cost"], len(original["effects"])) or \
                not all(same_effect(a, b) for a, b in zip(before, original["effects"])):
            errors.append(f"{sid!r}: the TR columns don't match TR's files")
        flags = " | ".join(f for f in original["data"]["flags"].split(" | ") if f not in ("AUTO_CALCULATE", "ALWAYS_SUCCEEDS"))
        spell = dict(original, name=row["New name"], effects=effects,
                     data=dict(original["data"], cost=int(row["Magicka"]), flags=flags))
        errors += [f"{sid!r}: {p}" for p in check_design(spell, original)]
        records.append(spell)
        if school != last_school:
            text += ["", f"## {school}", "", "| Spell | Effect | Range | Magicka | Gold | Why |", "| --- | --- | --- | --- | --- | --- |"]
            last_school = school
        what, reach = effects_and_range(effects)
        text.append(f"| {spell['name']} | {what} | {reach} | {row['Magicka']} | {int(row['Magicka']) * SPELL_VALUE_MULT} | {row['Why']} |")

    sold = {i.lower() for ids in json.loads(FOR_SALE.read_text(encoding="utf-8")).values() for i in ids}
    errors += balance_checks.check([r for r in esc_spells() if r["id"].lower() in sold] + records, base_costs, WORSE_COPIES)
    records.sort(key=lambda r: r["id"].lower())
    errors += check_records(records)
    if errors:
        sys.exit("\n".join(["The patch was not built:"] + [f"- {e}" for e in errors]))
    SOURCE.parent.mkdir(parents=True, exist_ok=True)
    SOURCE.write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n]\n", encoding="utf-8")
    SPELL_LIST.write_text(LIST_INTRO.format(count=len(records), plugin=OUTPUT.name) + "\n".join(text) + "\n", encoding="utf-8")
    print(f"Wrote {SOURCE.name} and {SPELL_LIST.name}: {len(records)} spells")


def esc_spells() -> list[dict]:
    return [r for r in json.loads((ROOT / "ESC.json").read_text(encoding="utf-8")) if r["type"] == "Spell"]


def check_records(records: list[dict]) -> list[str]:
    """What can be checked without the master files. ESC's spells count too: the player sees one list."""
    errors = [p for r in records for p in check_rules.check_spell(r)]
    names = [r["name"] for r in esc_spells() + records]
    ids = [r["id"].lower() for r in esc_spells() + records]
    errors += [f"spell ID {i!r} is used twice" for i in sorted({i for i in ids if ids.count(i) > 1})]
    return errors + spell_tags.check_unique(names, "spells") + (errors or spell_tags.check_groups(names))


def main() -> int:
    parser = argparse.ArgumentParser(description="Builds the patch for Tamriel Rebuilt.")
    parser.add_argument("--design", type=Path, help="folder with design-tr.md and economy.md")
    parser.add_argument("--data", type=Path, help="folder with the game's and TR's master files")
    parser.add_argument("--converter", help="path to tes3conv (default: search PATH)")
    parser.add_argument("--check", action="store_true", help="fail if the committed plugin is out of date; write nothing")
    args = parser.parse_args()
    if bool(args.design) != bool(args.data) or (args.check and args.design):
        parser.error("--design and --data go together, without --check")
    converter = find_converter(args.converter)
    if args.design:
        sync(args.design, args.data, converter)

    records = json.loads(SOURCE.read_text(encoding="utf-8"))
    errors = check_records(records)
    if errors:
        sys.exit("\n".join(errors))
    source = [{"type": "Header", "flags": "", "version": 1.3, "file_type": "Esp", "author": "chocotrastico-ops",
               "description": "ESC - Every Spell Counts for the 72 spells that Tamriel Rebuilt's vendors sell. Load it last.",
               "num_objects": len(records), "masters": MASTERS}, *records]
    with tempfile.TemporaryDirectory(prefix="esc-patch-") as folder:
        made, back, plugin = Path(folder) / "patch.json", Path(folder) / "back.json", Path(folder) / "patch.esp"
        made.write_text(json.dumps(source), encoding="utf-8")
        run_converter(converter, made, plugin)
        run_converter(converter, plugin, back)
        by_id = lambda r: r.get("id", "").lower()  # the converter sorts the records its own way
        if canonical(sorted(source, key=by_id)) != canonical(sorted(json.loads(back.read_text(encoding="utf-8")), key=by_id)):
            sys.exit("The plugin doesn't hold the same data after a round trip.")
        if args.check:
            if not OUTPUT.is_file() or OUTPUT.read_bytes() != plugin.read_bytes():
                sys.exit(f"{OUTPUT.name} is out of date: run tools/build_tr_patch.py")
            print(f"{OUTPUT.name} matches a fresh build.")
        else:
            shutil.copy2(plugin, OUTPUT)
            print(f"Built {OUTPUT.name}: {len(records)} spells")
    return 0


if __name__ == "__main__":
    sys.exit(main())
