#!/usr/bin/env python3
"""Build ESC.json (the plugin's canonical source) from the ESC spell tables.

The spell values are designed in Markdown tables (one file per school, plus the
NPC-only and creature spell files); see docs/DESIGN.md. Each table row carries the
spell ID, the new name, the ESC effects and the hand-set magicka cost. This tool
turns those rows into Spell records:

- Every spell in the tables gets its ESC name (school files only; NPC and creature
  spells keep their vanilla name), effects and cost, with auto-calc turned off.
- Every other vanilla spell of type "Spell" that had auto-calc on keeps its vanilla
  effects and gets its vanilla auto-calc cost as a fixed cost, with auto-calc off
  (decision 6: auto-calc is off on every spell).
- Everything else (abilities, powers, diseases, spells without auto-calc) is left out.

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
    APPLIED_ONCE, HARDCODED_FLAGS, NO_DURATION, NO_MAGNITUDE, TES3CONV_ALIASES, c_round, to_json,
)

OUTPUT = ROOT / "ESC.json"
SCHOOL_FILES = ["alteration", "conjuration", "destruction", "illusion", "mysticism", "restoration"]
OTHER_FILES = ["npc-spells", "creature-spells"]
DESCRIPTION = (
    "ESC - Every Spell Counts: every vanilla spell reworked so it is usable, useful and worth casting. "
    "OpenMW 0.51+. Enable 'ESC - Every Spell Counts.omwscripts' too."
)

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
    if effect["duration"] > 1:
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
    """The school tables' columns that follow from the cost (docs/DESIGN.md §2.6, §4.8, §8.7)."""
    band = next((name for top, name in BANDS if cost <= top), "Master")
    return {
        "Skill band": band,
        "80% at skill": str(math.ceil((cost + 52) / 2)),
        "Casts (35 / 150)": f"{35 // cost} / {150 // cost}" if cost else "",
        "Gold": str(cost * 10),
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
            if line.startswith("| New name |") or line.startswith("| Spell | ID |"):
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
            rows.append({
                "file": path.name,
                "id": row["ID"].strip("`"),
                "name": row.get("New name"),
                "cost": int(row["Magicka"]),
                "esc": row["ESC"].split("<br>"),
                "vanilla": row["Vanilla (magicka)"],
                "cells": row,
            })
    return rows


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
    gmst: dict[str, float] = {}
    with tempfile.TemporaryDirectory() as tmp:
        for esm in args.masters:
            for rec in to_json(converter, esm, Path(tmp)):
                if rec["type"] == "Spell":
                    spells[rec["id"].lower()] = rec  # a later master's version wins
                elif rec["type"] == "MagicEffect":
                    mgef[rec["effect_id"]] = rec
                elif rec["type"] == "GameSetting":
                    gmst[rec["id"]] = rec["value"]["data"]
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
        rec = spells.get(sid)
        if rec is None:
            errors.append(f"{row['file']}: unknown spell ID {row['id']!r}")
            continue
        try:
            # The "Vanilla" column must describe the masters' record: proves the table and this
            # parser read effects the way the game data stores them.
            text, cost = re.fullmatch(r"(.+) \((\d+)\)", row["vanilla"]).groups()
            vanilla = [parse_effect(t, index, default_duration) for t in text.split("<br>")]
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
        if len(effects) > 8:
            errors.append(f"{where}: {len(effects)} effects (the game allows 8)")
        if row["name"] is not None:
            stale = [col for col, want in derived_columns(row["cost"]).items() if row["cells"].get(col) != want]
            if stale:
                warnings.append(f"{where}: column(s) {', '.join(stale)} do not match magicka {row['cost']}")
        new = {"name": row["name"], "cost": row["cost"], "effects": effects}
        if sid in design:
            # A spell may be listed twice (e.g. under two creatures); both rows must agree.
            old = design[sid]
            if (old["cost"], old["effects"]) != (new["cost"], new["effects"]) or (
                new["name"] and old["name"] and new["name"] != old["name"]
            ):
                errors.append(f"{where}: listed twice with different values")
            continue
        design[sid] = new

    # Vanilla auto-calc cost of an untouched spell, as the engine computes it
    # (spellutil.cpp calcEffectCost; the same formula as tools/gen_npc_spell_data.py).
    cost_mult = float(gmst["fEffectCostMult"])

    def vanilla_cost(rec: dict) -> int:
        total = 0.0
        for e in rec["effects"]:
            flags = flags_of(e["magic_effect"])
            base = float(mgef[e["magic_effect"]]["data"]["base_cost"])
            mn = max(1, e["min_magnitude"]) if not flags & NO_MAGNITUDE else 1
            mx = max(1, e["max_magnitude"]) if not flags & NO_MAGNITUDE else 1
            dur = e["duration"] if not flags & NO_DURATION else 1
            if not flags & APPLIED_ONCE:
                dur = max(1, dur)
            c = max(0.0, (0.5 * (mn + mx) * 0.1 * base * dur + 0.05 * max(0, e["area"]) * base) * cost_mult)
            total += c * 1.5 if e["range"] == "OnTarget" else c
        return c_round(total)

    records = []
    changed = kept = 0
    for sid, rec in spells.items():
        data = rec["data"]
        if data["spell_type"] != "Spell":
            if sid in design:
                errors.append(f"{sid!r} is a {data['spell_type']}, not a Spell")
            continue
        flags = [f.strip() for f in data["flags"].split("|") if f.strip()]
        new_flags = " | ".join(f for f in flags if f != "AUTO_CALCULATE")
        if sid in design:
            d = design[sid]
            out = dict(rec, name=d["name"] or rec["name"], effects=d["effects"],
                       data=dict(data, cost=d["cost"], flags=new_flags))
            changed += 1
        elif "AUTO_CALCULATE" in flags:
            out = dict(rec, data=dict(data, cost=vanilla_cost(rec), flags=new_flags))
            kept += 1
        else:
            continue
        records.append(out)

    records.sort(key=lambda r: r["id"])  # tes3conv's own order, so the build round-trip matches
    missing = set(design) - {r["id"].lower() for r in records}
    errors += [f"designed spell {m!r} was not written" for m in sorted(missing)]
    for w in warnings:
        print("warning:", w)
    if errors:
        for e in errors:
            print("error:", e)
        print(f"{len(errors)} error(s); {args.output} not written.")
        return 1

    header = {
        "type": "Header", "flags": "", "version": 1.3, "file_type": "Esp",
        "author": "chocotrastico-ops", "description": DESCRIPTION, "num_objects": len(records),
        "masters": [[name, p.stat().st_size] for name, p in zip(
            ["Morrowind.esm", "Tribunal.esm", "Bloodmoon.esm"], args.masters)],
    }
    args.output.write_text(json.dumps([header] + records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{args.output.name}: {changed} designed spells, {kept} other spells with auto-calc turned off "
          f"(vanilla cost kept), {len(records)} records.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
