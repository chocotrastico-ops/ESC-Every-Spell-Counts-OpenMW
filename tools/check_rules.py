#!/usr/bin/env python3
"""Check the structural rules of the canonical VSRI.json source.

The spell and scroll balance rules have not been finalized yet. This first
validator therefore checks only TES3 source structure, the Header record,
record IDs, and the declared object count. Gameplay rules will be added when
they are accepted in docs/DESIGN.md.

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


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "VSRI.json"


def check(records: Any) -> tuple[list[str], Counter[str]]:
    errors: list[str] = []
    counts: Counter[str] = Counter()

    if not isinstance(records, list) or not records:
        return ["VSRI.json must be a non-empty JSON array of TES3 records."], counts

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

    seen: dict[tuple[str, str], str] = {}
    for index, record in enumerate(records):
        if index == headers[0][0]:
            continue
        if not isinstance(record, dict):
            errors.append(f"Record at JSON index {index} is not an object.")
            continue

        record_type = record.get("type")
        record_id = record.get("id")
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

    return errors, counts


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check VSRI.json against the current structural rules."
    )
    parser.add_argument(
        "source",
        nargs="?",
        default=str(SOURCE),
        help="Path to the canonical JSON file (defaults to VSRI.json).",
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
        f"Checked {summary}: {len(errors)} structural error(s). "
        "Gameplay balance rules are not yet implemented in this validator."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
