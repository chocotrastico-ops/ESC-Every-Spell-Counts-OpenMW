# VSRI — Vanilla Spells Re-Implemented

**A gameplay-focused rework of Morrowind's vanilla spells and scrolls.**

VSRI aims to give spells and scrolls a clearer progression, distinct gameplay roles, and a consistent place within Morrowind's magic system.

The project follows the design philosophy established by VARI: balance through purpose and utility rather than indiscriminate reductions in power. Magic should remain rewarding without making other gameplay systems irrelevant or allowing individual effects to trivialize the game.

VSRI is a companion project to [VARI — Vanilla Alchemy Re-Implemented](https://github.com/chocotrastico-ops/VARI---morrowind). VARI's current design explicitly anticipates a shared spell-and-scroll tier framework, with five tiers (I–V). VSRI is intended to define that framework. Its exact rules and the integration contract with VARI remain to be formalized in the design documents.

## Project status

**Design phase. No playable plugin release is available yet.**

This repository now includes the canonical JSON source scaffold and the JSON-to-ESP build pipeline. The source currently contains only a TES3 Header: no spell or scroll records have been added. Spell values, scroll values, costs, durations, record scope, and gameplay balance rules remain undecided.

Do not treat the proposed framework or open questions in the design documents as finalized gameplay rules.

## Design principles

- **Balanced, not dominant.** Magic should be powerful and rewarding without trivializing the game's challenges.
- **Every spell has a purpose.** Effects should have distinct roles and meaningful applications.
- **Spells and scrolls have different roles.** Their convenience, reliability, availability, and consumable nature must be considered when balancing them.
- **Consistent progression.** Magnitudes, durations, costs, and tiers should follow deliberate rules rather than isolated adjustments.
- **Lore-friendly design.** Names, effects, and progression should fit the world and the established magic system.
- **No exploits.** Repeated use or combinations should not create unintended, repeatable sources of power.

See [docs/DESIGN.md](docs/DESIGN.md) for the working design framework and [docs/DECISIONS.md](docs/DECISIONS.md) for recorded decisions and unresolved questions.

## Relationship with VARI

VSRI and VARI address different parts of the same gameplay system:

- **VSRI:** spells and scrolls; establishes their progression and balancing framework.
- **VARI:** vendor-sold potions and ingredient effects; uses equivalent spell tiers as a reference for potion potency.

The projects should share compatible tier definitions without being mechanically dependent on one another unless a later implementation decision requires it.

## Repository structure

| Path | Purpose |
| --- | --- |
| `VSRI.json` | Canonical editable source for the TES3 plugin. Currently contains only the Header record. |
| `tools/build_vsri.py` | Builds an ESP from the JSON source and verifies a JSON round trip. |
| `tools/check_rules.py` | Checks the current structural rules for the JSON source. |
| `.github/workflows/ci.yml` | Runs Python, structure, and JSON → ESP → JSON checks. |
| `docs/DESIGN.md` | Design goals, balancing principles, and the rules to be established. |
| `docs/DECISIONS.md` | Accepted decisions, trade-offs, and unresolved questions. |
| `CHANGELOG.md` | Project and release history. |
| `LICENSE` | MIT License. |

## Building from source

### Requirements

- Python 3.10 or newer.
- [`tes3conv` v0.4.1](https://github.com/Greatness7/tes3conv/releases/tag/v0.4.1), or a compatible version, available on `PATH`.

### Check the source structure

```sh
python3 tools/check_rules.py
```

The validator currently checks the TES3 Header, record structure, object count, and record ID uniqueness. Gameplay balance rules will be added after they are established in `docs/DESIGN.md`.

### Build

From the repository root, run:

```sh
python3 tools/build_vsri.py
```

The default output is `dist/VSRI.ESP`. The builder creates the ESP in a temporary directory, converts it back to JSON, compares the round-trip data, and writes the requested output only if the serialized records are preserved. You can specify the converter and output path:

```sh
python3 tools/build_vsri.py --converter /path/to/tes3conv --output /path/to/VSRI.ESP
```

**Current limitation:** `VSRI.json` contains only a Header record. The resulting ESP is an empty build-pipeline test artifact, not a playable mod. Record scope, master files, compatibility, and installation requirements remain to be decided.

## Requirements and installation

There is no playable plugin to install at this stage. Supported game versions, master files, compatibility, and installation instructions will be documented when the initial gameplay records are ready.

## License

VSRI is released under the [MIT License](LICENSE).