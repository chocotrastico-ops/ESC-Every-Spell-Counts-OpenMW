#!/usr/bin/env python3
"""Builds the patches in patches/: ESC's name tags and numbers for the spells of other mods.

Every patch has a folder with about.json (its plugin and the mod it is for).
  1. With --design and --data: the patch's private table and the master files -> spells.json and SPELLS.md.
     This is where the rules for patches are checked (docs/DESIGN.md §17): the other mod's effects, reach and area
     stay, and no patch needs the NPC spell script's table. Beware the Sixth House and More Deadly Morrowind Denizens
     are exceptions: there ESC changes the effects of some spells (decisions 26 and 33).
     A table may also list creatures that get another spell, more Intelligence or more Speed. A patch with an add_on copies
     ESC's version of them, so read the tables of ESC (tools/sync_spells.py) first.
  2. Without them: spells.json -> the plugin. Needs no master files, so CI can do it.
A folder whose about.json has "merges" is a merged patch: one plugin with the records of the patches it names. It has no
source of its own, so it always says the same as they do.

Usage:
    python3 tools/build_patches.py [--design /path/to/spells --data DIR] [--converter tes3conv]
    python3 tools/build_patches.py --check     fails if a committed plugin is out of date; writes nothing
--data is a folder with the three game masters and the plugins that the patches are for.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

import balance_checks
import check_rules
import spell_tags
from build_fomod import read_about
from build_esc import MAIN, PLUGIN_NAME, ROOT, canonical, find_converter, run_converter
from gen_npc_spell_data import to_json
from make_spell_list import effects_and_range
from sync_spells import (
    CREATURE_STATS, FOR_SALE, SPELL_VALUE_MULT, build_creatures, build_name_index, effect_text, parse_effect, read_creatures,
    same_effect,
)

NPC_TABLE = MAIN / "scripts" / "ESC" / "npc_spell_data.lua"
GAME = [["Morrowind.esm", 79837557], ["Tribunal.esm", 4565686], ["Bloodmoon.esm", 9631798]]


def masters(about: dict) -> list[list]:
    """In load order. The game doesn't start if one of them is missing. OpenMW ignores the sizes."""
    return [*GAME, *about["needs"], [PLUGIN_NAME, 0]]


@dataclass
class Patch:
    """What is special about one patch. The rest is in its about.json."""
    folder: str
    table: str  # its private table, in the --design folder
    label: str  # what the table's columns call the other mod
    title: str
    intro: str
    for_sale: bool = False  # the balance checks and the gold column are only for spells that a player can buy
    worse_copies: dict = field(default_factory=dict)  # (worse, better) -> why: the other mod's idea comes first (Remmy)
    dearer: dict = field(default_factory=dict)  # spell -> why it may cost more than its homemade version
    add_on: str = ""  # an optional plugin of the mod: the patch holds its spells and creatures, but doesn't need it (decision 36)
    esc_first: bool = False  # ESC's design comes first, so the other mod's effects may change (Remmy, decisions 26 and 33)

    def __post_init__(self) -> None:
        self.path = ROOT / "patches" / self.folder
        self.about = read_about(self.path)
        self.source, self.spell_list = self.path / "spells.json", self.path / "SPELLS.md"
        self.plugin = self.path / self.about["plugin"]
        self.masters = masters(self.about)
        self.header = f"| New name | {self.label} name | ID | {self.label} now (magicka) | ESC | Magicka | Why |"


NOT_SOLD = "Nobody sells these spells, so you only meet them in fights."
PATCHES = [
    Patch("Tamriel Rebuilt", "design-tr.md", "TR", "Tamriel Rebuilt's spells with ESC's numbers",
          "The {count} spells that Tamriel Rebuilt's vendors sell", for_sale=True,
          worse_copies={
              ("concealment", "tr_m4_tj_spiderinvis"): "Spider's Crawl takes 40 Speed from you",
              ("dispel", "t_com_mys_removeenchantment"): "Remove Enchantment is only Dispel 100, so it is a twin",
              ("t_com_mys_removeenchantment", "dispel"): "the same twin",
              ("slowfall", "t_com_alt_fuchongentledescent"): "a lower Slow Fall falls faster, which isn't worse",
              # ESC's four Absorb Health spells cost 125 on purpose (decision 45)
              **{(ours, theirs): "ESC's costs 5,000 gold because it unlocks the effect"
                 for ours in ("absorb health [ranged]", "esc_blood_tithe", "righteousness")
                 for theirs in ("tr_m7_sigillahshock", "t_com_mys_lifesteal", "tr_m7_amataryaabsorb")
                 if (ours, theirs) != ("esc_blood_tithe", "tr_m7_amataryaabsorb")},
              # and its two Paralyze spells too (decision 47)
              **{("medusa's gaze", theirs): "ESC's costs 5,000 gold because it unlocks the effect"
                 for theirs in ("tr_m3_dravaynparalyze", "tr_m7_baezaparalyze")},
              **{("paralysis", theirs): "ESC's costs 5,000 gold because it unlocks the effect"
                 for theirs in ("t_nor_des_mountainwind", "t_com_ilu_livingstatue", "tr_m3_dravaynparalyze",
                                "tr_m7_baezaparalyze", "tr_m3_renasogalslight")},
              **{pair: "TR's own numbers; Remmy: leave this vanilla (decision 47)" for pair in (
                  ("t_com_alt_lightness", "tinur's hoptoad"), ("t_com_alt_jumping", "tinur's hoptoad"),
                  ("t_com_alt_jumping", "t_com_alt_lightness"))},
          },
          dearer={"t_com_mys_lifesteal": "60 was set for ESC's old base cost; Remmy keeps it (decision 45)"}),
    Patch("Beware the Sixth House", "design-btsh.md", "BTSH", "Beware the Sixth House's spells with ESC's numbers",
          "The {count} spells of the ash creatures, the Ash Vampires and Dagoth Ur",
          esc_first=True),
    Patch("More Deadly Morrowind Denizens", "design-mdmd.md", "MDMD", "More Deadly Morrowind Denizens' spells with ESC's numbers",
          "The {count} spells of the enemies in More Deadly Morrowind Denizens and its Creatures Add-On",
          esc_first=True, add_on="MDMD - Creatures Add-On.ESP"),
]
LIST_INTRO = """# {title}

{intro}, as they are in **{plugin}**. This list is made by `tools/build_patches.py`, so don't edit it by hand. The letters in front of each name are explained in [ESC's spell list](../../docs/SPELLS.md#how-to-read-a-name). {note}
"""


def shape(effect: dict) -> tuple:
    """What a patch may never change in an effect of the other mod."""
    return tuple(effect[k] for k in ("magic_effect", "skill", "attribute", "range", "area"))


def check_design(spell: dict, original: dict) -> list[str]:
    """The other mod's effects stay, in order, with their reach and area, and none is added."""
    want, have = [shape(e) for e in original["effects"]], [shape(e) for e in spell["effects"]]
    return [] if want == have else [f"its effects must be the original's: {', '.join(map(effect_text, original['effects']))}"]


def read_table(path: Path, header: str) -> list[tuple[str, dict]]:
    """(school, cells) of every row of a patch's table; the school is the heading above it."""
    rows, school, columns = [], "", [c.strip() for c in header.strip("|").split("|")]
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            school = line[3:].strip()
        elif line.startswith("| ["):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != len(columns):
                sys.exit(f"{path.name}: a row has {len(cells)} cells instead of {len(columns)}: {line[:80]}")
            rows.append((school, dict(zip(columns, cells))))
        elif line.startswith("| New name") and line != header:
            sys.exit(f"{path.name}: the header must be {header}")
    return rows


def sync(patch: Patch, design: Path, data: Path, converter: str) -> None:
    """The private table + master files -> spells.json and SPELLS.md."""
    spells: dict[str, dict] = {}
    creatures: dict[str, dict] = {}
    base_costs: dict[str, float] = {}
    with tempfile.TemporaryDirectory() as tmp:
        for name in [name for name, _ in patch.masters[:-1]] + [patch.add_on] * bool(patch.add_on):
            for rec in to_json(converter, data / name, Path(tmp)):
                if rec["type"] == "Spell":
                    spells[rec["id"].lower()] = rec
                elif rec["type"] == "Creature":
                    creatures[rec["id"].lower()] = rec
                elif rec["type"] == "MagicEffect":
                    base_costs[rec["effect_id"]] = rec["data"]["base_cost"]
    index = build_name_index(list(base_costs))

    in_npc_table = {i.lower() for i in re.findall(r'id = "([^"]+)"', NPC_TABLE.read_text(encoding="utf-8"))}
    names = ["Spell", "Effect", "Range", "Magicka", *(["Gold"] if patch.for_sale else []), "Why"]
    columns = [f"| {' | '.join(names)} |", "|" + " --- |" * len(names)]
    errors, records, text, last_school = [], [], [], ""
    for school, row in read_table(design / patch.table, patch.header):
        sid = row["ID"].strip("`")
        original = spells.get(sid.lower())
        if original is None:
            errors.append(f"unknown spell ID {sid!r}")
            continue
        try:
            before, cost = re.fullmatch(r"(.+) \((\d+)\)", row[f"{patch.label} now (magicka)"]).groups()
            before = [parse_effect(t, index, {}) for t in before.split("<br>")]
            effects = [parse_effect(t, index, {}) for t in row["ESC"].split("<br>")]
        except (ValueError, AttributeError) as exc:
            errors.append(f"{sid!r}: {exc}")
            continue
        if (row[f"{patch.label} name"], int(cost), len(before)) != (original["name"], original["data"]["cost"], len(original["effects"])) or \
                not all(same_effect(a, b) for a, b in zip(before, original["effects"])):
            errors.append(f"{sid!r}: the {patch.label} columns don't match the mod's files")
        auto = "AUTO_CALCULATE" in original["data"]["flags"]
        if auto and sid.lower() not in in_npc_table:
            errors.append(f"{sid!r} is auto-calculated and not in {NPC_TABLE.name}: NPCs would lose it (docs/DESIGN.md §17)")
        off = {"AUTO_CALCULATE"} | ({"ALWAYS_SUCCEEDS"} if patch.for_sale else set())
        flags = " | ".join(f for f in original["data"]["flags"].split(" | ") if f not in off)
        spell = dict(original, name=row["New name"], effects=effects,
                     data=dict(original["data"], cost=int(row["Magicka"]), flags=flags))
        if not patch.esc_first:
            errors += [f"{sid!r}: {p}" for p in check_design(spell, original)]
        records.append(spell)
        if school != last_school:
            text += ["", f"## {school}", "", *columns]
            last_school = school
        what, reach = effects_and_range(effects)
        gold = f" {int(row['Magicka']) * SPELL_VALUE_MULT} |" if patch.for_sale else ""
        text.append(f"| {spell['name']} | {what} | {reach} | {row['Magicka']} |{gold} {row['Why']} |")

    sold = {i.lower() for ids in json.loads(FOR_SALE.read_text(encoding="utf-8")).values() for i in ids}
    if patch.for_sale:
        errors += balance_checks.check([r for r in esc_spells() if r["id"].lower() in sold] + records, base_costs,
                                       balance_checks.WORSE_COPIES | patch.worse_copies,
                                       balance_checks.DEARER_THAN_HOMEMADE | patch.dearer)
    records.sort(key=lambda r: r["id"].lower())
    count, creature_rows = len(records), read_creatures(design / patch.table)
    if patch.add_on:  # ESC's version of a creature comes first; the add-on has the rest
        creatures |= {r["id"].lower(): r for r in esc_records() if r["type"] == "Creature"}
    new_creatures = build_creatures(creature_rows, creatures, set(spells), errors, copies=bool(patch.add_on))
    if creature_rows:
        text += ["", "## Creatures", "", "Only what is listed here changes." + (" The rest is as in ESC." if patch.add_on else ""), "",
                 "| Creature | ID | Change | Why |", "| --- | --- | --- | --- |"]
        for row in creature_rows:
            change = f"knows {' and '.join(row['gets'])} instead of {' and '.join(row['loses'])}" if row["loses"] else f"also knows {' and '.join(row['gets'])}" if row["gets"] else "none, as in ESC" if patch.add_on else "none"
            for stat in CREATURE_STATS:
                if row[stat] is not None:
                    change = f"{stat.title()} {creatures[row['id'].lower()]['data'][stat]} to {row[stat]}"
            text.append(f"| {row['name']} | `{row['id']}` | {change} | {row['why']} |")
    records += new_creatures
    errors += check_records(records)
    if errors:
        sys.exit("\n".join([f"The patch for {patch.folder} was not built:"] + [f"- {e}" for e in errors]))
    patch.source.write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n]\n", encoding="utf-8")
    note = "**Gold** is the base price, before haggling." if patch.for_sale else NOT_SOLD
    intro = LIST_INTRO.format(title=patch.title, intro=patch.intro.format(count=count), plugin=patch.plugin.name, note=note)
    patch.spell_list.write_text(intro + "\n".join(text) + "\n", encoding="utf-8")
    print(f"{patch.folder}: wrote {patch.source.name} and {patch.spell_list.name}, {count_records(records)}")


def esc_records() -> list[dict]:
    return json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))


def esc_spells() -> list[dict]:
    return [r for r in esc_records() if r["type"] == "Spell"]


def stale_creatures(records: list[dict]) -> list[str]:
    """The creatures that lack something of ESC's version. The patch copies them, so it must be rebuilt when ESC changes one."""
    esc = {r["id"].lower(): r for r in esc_records() if r["type"] == "Creature"}
    return [r["id"] for r in records if r["type"] == "Creature" and (old := esc.get(r["id"].lower()))
            and (dict(r, spells=[]) != dict(old, spells=[]) or r["spells"][:len(old["spells"])] != old["spells"])]


def count_records(records: list[dict]) -> str:
    creatures = sum(r["type"] == "Creature" for r in records)
    return f"{len(records) - creatures} spells" + (f" and {creatures} creatures" if creatures else "")


def check_records(everything: list[dict]) -> list[str]:
    """What can be checked without the master files. ESC's spells count too: the player sees one list."""
    records = [r for r in everything if r["type"] == "Spell"]
    errors = [p for r in everything for p in (check_rules.check_creature if r["type"] == "Creature" else check_rules.check_spell)(r)]
    ids = [r["id"].lower() for r in records]
    names = [r["name"] for r in esc_spells() if r["id"].lower() not in ids] + [r["name"] for r in records]
    errors += [f"spell ID {i!r} is used twice" for i in sorted({i for i in ids if ids.count(i) > 1})]
    creatures = [r["id"].lower() for r in everything if r["type"] == "Creature"]
    errors += [f"creature {i!r} is changed twice" for i in sorted({i for i in creatures if creatures.count(i) > 1})]
    return errors + spell_tags.check_unique(names, "spells") + (errors or spell_tags.check_groups(names))


def main() -> int:
    parser = argparse.ArgumentParser(description="Builds the patches for other mods.")
    parser.add_argument("--design", type=Path, help="folder with the private tables and economy.md")
    parser.add_argument("--data", type=Path, help="folder with the game's master files and the other mods' plugins")
    parser.add_argument("--converter", help="path to tes3conv (default: search PATH)")
    parser.add_argument("--check", action="store_true", help="fail if a committed plugin is out of date; write nothing")
    args = parser.parse_args()
    if bool(args.design) != bool(args.data) or (args.check and args.design):
        parser.error("--design and --data go together, without --check")
    converter = find_converter(args.converter)
    together: list[dict] = []
    for patch in PATCHES:
        if args.design:
            sync(patch, args.design, args.data, converter)
        if patch.add_on:
            stale = stale_creatures(json.loads(patch.source.read_text(encoding="utf-8")))
            if stale:
                sys.exit(f"{patch.folder}: build it again with --design, because ESC changed {', '.join(stale)}")
        together += build(patch.about, patch.plugin, json.loads(patch.source.read_text(encoding="utf-8")), converter, args.check)
    errors = check_records(together)  # a player can use all the patches at once
    if errors:
        sys.exit("\n".join(["The patches don't fit together:"] + errors))
    for folder, about in merged_patches():
        parts = [json.loads((folder.parent / name / "spells.json").read_text(encoding="utf-8")) for name in about["merges"]]
        build(about, folder / about["plugin"], [r for part in parts for r in part], converter, args.check)
    return 0


def merged_patches() -> list[tuple[Path, dict]]:
    folders = sorted(p for p in (ROOT / "patches").iterdir() if p.is_dir())
    return [(folder, about) for folder in folders if "merges" in (about := read_about(folder))]


def build(about: dict, target: Path, records: list[dict], converter: str, check: bool) -> list[dict]:
    """The records -> the plugin. Returns them."""
    errors = check_records(records)
    if errors:
        sys.exit("\n".join(errors))
    source = [{"type": "Header", "flags": "", "version": 1.3, "file_type": "Esp", "author": "chocotrastico-ops",
               "description": f"{about['summary']} Version {about['version']}, for {about['made_for']}. Load it last.",
               "num_objects": len(records), "masters": masters(about)}, *records]
    with tempfile.TemporaryDirectory(prefix="esc-patch-") as folder:
        made, back, plugin = Path(folder) / "patch.json", Path(folder) / "back.json", Path(folder) / "patch.esp"
        made.write_text(json.dumps(source), encoding="utf-8")
        run_converter(converter, made, plugin)
        run_converter(converter, plugin, back)
        by_id = lambda r: r.get("id", "").lower()  # the converter sorts the records its own way
        if canonical(sorted(source, key=by_id)) != canonical(sorted(json.loads(back.read_text(encoding="utf-8")), key=by_id)):
            sys.exit(f"{target.name} doesn't hold the same data after a round trip.")
        if check:
            if not target.is_file() or target.read_bytes() != plugin.read_bytes():
                sys.exit(f"{target.name} is out of date: run tools/build_patches.py")
            print(f"{target.name} matches a fresh build.")
        else:
            shutil.copy2(plugin, target)
            print(f"Built {target.name}: {count_records(records)}")
    return records


if __name__ == "__main__":
    sys.exit(main())
