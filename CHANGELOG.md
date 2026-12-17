# Changelog

Notable project and release changes are recorded here.

## Unreleased — Initial design phase (2026-12-17)

### Project
- Established VSRI (Vanilla Spells Re-Implemented) as a companion project to VARI.
- Defined the initial project purpose and design pillars.
- Recorded the intended shared five-tier spell-and-scroll framework referenced by VARI.
- Documented the relationship between VSRI and VARI.

### Documentation
- Added the initial design framework in `docs/DESIGN.md`.
- Added accepted project facts, provisional design direction, and open questions in `docs/DECISIONS.md`.

### Source and build tooling
- Added `VSRI.json` as the canonical JSON source scaffold. It currently contains only a Header record and no masters.
- Added `tools/build_vsri.py` to build an ESP through `tes3conv` and verify a JSON → ESP → JSON round trip before writing output.
- Added `tools/check_rules.py` for structural validation; gameplay balance checks remain pending.
- Added GitHub Actions CI with pinned `tes3conv` v0.4.1, Python syntax checks, structural validation, and an ESP round-trip build.
- Added `.gitignore` entries for Python cache files and the generated `dist/` directory.

### Gameplay data
- No spell, enchantment, or scroll records have been added.
- No gameplay values, master requirements, or balance rules have been finalized.
- The current empty ESP build is a pipeline test artifact, not a playable plugin.
