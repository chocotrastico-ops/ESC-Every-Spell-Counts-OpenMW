#!/usr/bin/env python3
"""Build "[ESC] - [Every Spell Counts].ESP" from the canonical ESC.json source.

Requires Greatness7/tes3conv (v0.4.1 or compatible) on PATH.
The checked-in ESC.json is the source of truth (tools/sync_spells.py writes it
from the spell tables). The ESP is built in a temporary directory and written
only after a JSON -> ESP -> JSON round-trip check confirms that serialized
records were preserved. The built ESP is committed in main/ so it
can be downloaded and tested as-is; --check verifies that it matches ESC.json.
"""

from __future__ import annotations

import argparse
import json
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "ESC.json"
MAIN = ROOT / "main" / "ESC - Every Spell Counts"  # what a player installs
PLUGIN_NAME = "[ESC] - [Every Spell Counts].ESP"
DEFAULT_OUTPUT = MAIN / PLUGIN_NAME


def find_converter(explicit: str | None) -> str:
    """Find tes3conv either at an explicit path or on PATH."""
    if explicit:
        candidate = Path(explicit).expanduser()
        if candidate.is_file():
            return str(candidate.resolve())
        found = shutil.which(explicit)
        if found:
            return found
        raise SystemExit(f"tes3conv not found: {explicit}")

    found = shutil.which("tes3conv")
    if found:
        return found

    raise SystemExit(
        "tes3conv was not found on PATH. Download the Linux release from "
        "https://github.com/Greatness7/tes3conv/releases/tag/v0.4.1, "
        "make the binary executable, and add its directory to PATH. "
        "Alternatively pass --converter /path/to/tes3conv."
    )


def run_converter(executable: str, source: Path, destination: Path) -> None:
    """Run tes3conv and fail if it does not create the requested output."""
    subprocess.run(
        [executable, "--overwrite", str(source), str(destination)],
        check=True,
    )
    if not destination.is_file():
        raise RuntimeError(f"tes3conv did not create the expected file: {destination}")


def validate_source(source_data: Any) -> list[dict[str, Any]]:
    """Validate the common TES3 source structure before conversion."""
    if (
        not isinstance(source_data, list)
        or not source_data
        or not isinstance(source_data[0], dict)
        or source_data[0].get("type") != "Header"
        or sum(
            1
            for item in source_data
            if isinstance(item, dict) and item.get("type") == "Header"
        ) != 1
    ):
        raise ValueError("ESC.json must contain exactly one Header record, placed first.")

    header = source_data[0]
    records = source_data[1:]

    if not isinstance(header.get("num_objects"), int) or isinstance(header.get("num_objects"), bool):
        raise ValueError("The Header num_objects field must be an integer.")
    if header["num_objects"] != len(records):
        raise ValueError(
            f"Header num_objects is {header['num_objects']}, but the JSON contains "
            f"{len(records)} non-header records."
        )

    seen_ids: dict[tuple[str, str], str] = {}
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"Record at JSON index {index} is not an object.")
        record_type = record.get("type")
        record_id = record.get("effect_id" if record_type == "MagicEffect" else "id")
        if not isinstance(record_type, str) or not record_type:
            raise ValueError(f"Record at JSON index {index} has no non-empty type.")
        if not isinstance(record_id, str) or not record_id:
            raise ValueError(
                f"{record_type} record at JSON index {index} has no non-empty string id."
            )

        # TES3 record IDs are checked case-insensitively within each record type.
        key = (record_type.casefold(), record_id.casefold())
        if key in seen_ids:
            raise ValueError(
                f"Duplicate {record_type} record ID (case-insensitive): "
                f"{record_id!r} and {seen_ids[key]!r}."
            )
        seen_ids[key] = record_id

    return source_data


def normalize(value: Any, field_name: str | None = None) -> Any:
    """Normalize JSON numbers to TES3 f32 precision where required.

    TES3 item records store weight as f32. JSON may spell an integral weight
    as an integer (for example, 1 rather than 1.0), so normalize that field by
    schema. Other float values are also normalized to f32 precision.
    """
    is_weight_number = (
        field_name == "weight"
        and isinstance(value, (int, float))
        and not isinstance(value, bool)
    )
    if isinstance(value, float) or is_weight_number:
        try:
            return struct.unpack("<f", struct.pack("<f", float(value)))[0]
        except OverflowError as exc:
            raise ValueError(f"Float is outside the f32 range: {value}") from exc
    if isinstance(value, list):
        return [normalize(item) for item in value]
    if isinstance(value, dict):
        return {key: normalize(item, key) for key, item in value.items()}
    return value


def canonical(value: Any) -> str:
    """Serialize normalized data consistently for semantic comparison."""
    return json.dumps(
        normalize(value),
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )


def first_differences(left: Any, right: Any, limit: int = 10) -> list[str]:
    """Return a path-oriented summary of the first semantic differences."""
    differences: list[str] = []

    def brief(value: Any) -> str:
        rendered = repr(value)
        return rendered if len(rendered) <= 120 else rendered[:117] + "..."

    def walk(a: Any, b: Any, path: str) -> None:
        if len(differences) >= limit:
            return
        if type(a) is not type(b):
            differences.append(
                f"{path}: type {type(a).__name__} != {type(b).__name__}"
            )
            return
        if isinstance(a, dict):
            for key in sorted(set(a) | set(b), key=str):
                child = f"{path}.{key}"
                if key not in a:
                    differences.append(
                        f"{child}: missing from source; round-trip has {brief(b[key])}"
                    )
                elif key not in b:
                    differences.append(
                        f"{child}: source has {brief(a[key])}; missing from round-trip"
                    )
                else:
                    walk(a[key], b[key], child)
                if len(differences) >= limit:
                    return
            return
        if isinstance(a, list):
            if len(a) != len(b):
                differences.append(f"{path}: list length {len(a)} != {len(b)}")
            for index, (item_a, item_b) in enumerate(zip(a, b)):
                walk(item_a, item_b, f"{path}[{index}]")
                if len(differences) >= limit:
                    return
            return
        if a != b:
            differences.append(f"{path}: {brief(a)} != {brief(b)}")

    walk(left, right, "$")
    return differences


def main() -> int:
    parser = argparse.ArgumentParser(
        description=f"Build {PLUGIN_NAME} from the canonical ESC.json source."
    )
    parser.add_argument(
        "--converter",
        help="Path to tes3conv. Defaults to searching PATH.",
    )
    parser.add_argument(
        "--output",
        default=str(DEFAULT_OUTPUT.relative_to(ROOT)),
        help="Output ESP path (relative to the repository root, or absolute). "
        "Defaults to the committed ESP in main/.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Build in a temporary directory and fail if the result differs from the "
        "output file (default: the committed ESP). Writes nothing.",
    )
    args = parser.parse_args()

    if not SOURCE.is_file():
        raise SystemExit(f"Missing source JSON: {SOURCE}")

    try:
        with SOURCE.open("r", encoding="utf-8") as handle:
            source_data = json.load(handle)
        source_data = validate_source(source_data)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        raise SystemExit(f"Could not validate {SOURCE}: {exc}") from exc

    converter = find_converter(args.converter)
    output = Path(args.output).expanduser()
    if not output.is_absolute():
        output = ROOT / output
    if output.suffix.lower() != ".esp":
        raise SystemExit(f"Output must have an .esp extension: {output}")

    try:
        with tempfile.TemporaryDirectory(prefix="esc-build-") as temp_dir:
            temp = Path(temp_dir)
            candidate = temp / "candidate.esp"
            roundtrip = temp / "roundtrip.json"
            composed = temp / "source.json"

            with composed.open("w", encoding="utf-8") as handle:
                json.dump(source_data, handle, ensure_ascii=False)

            # Do not touch the requested output until the round-trip passes.
            run_converter(converter, composed, candidate)
            run_converter(converter, candidate, roundtrip)

            with roundtrip.open("r", encoding="utf-8") as handle:
                roundtrip_data = json.load(handle)
            roundtrip_data = validate_source(roundtrip_data)

            if canonical(source_data) != canonical(roundtrip_data):
                details = first_differences(source_data, roundtrip_data)
                summary = "\n".join(f"  - {item}" for item in details)
                if not summary:
                    summary = "  - No scalar difference found."
                raise RuntimeError(
                    "Round-trip mismatch: ESC.json -> ESP -> JSON changed one or "
                    "more typed fields. No output file was written.\n"
                    "First differences:\n" + summary
                )

            if args.check:
                if not output.is_file():
                    raise RuntimeError(f"{output} does not exist; build it first.")
                if candidate.read_bytes() != output.read_bytes():
                    raise RuntimeError(
                        f"{output.name} is out of date: it differs from a fresh build of "
                        "ESC.json. Re-run tools/build_esc.py and commit the result."
                    )
                print(f"{output.name} matches a fresh build of ESC.json.")
                return 0

            output.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(candidate, output)

    except subprocess.CalledProcessError as exc:
        return exc.returncode or 1
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1

    print(f"Built and round-trip checked: {output}")
    print(
        "This verifies serialized data, not balance or in-game behaviour. "
        "Test the ESP in Morrowind or OpenMW before release."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
