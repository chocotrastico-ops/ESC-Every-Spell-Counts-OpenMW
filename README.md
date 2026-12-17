# VSRI — Vanilla Spells Re-Implemented

**A gameplay-focused rework of Morrowind's vanilla spells and scrolls.**

VSRI aims to give spells and scrolls a clearer progression, distinct gameplay roles, and a consistent place within Morrowind's magic system.

The project follows the design philosophy established by VARI: balance through purpose and utility rather than indiscriminate reductions in power. Magic should remain rewarding without making other gameplay systems irrelevant or allowing individual effects to trivialize the game.

VSRI is a companion project to [VARI — Vanilla Alchemy Re-Implemented](https://github.com/chocotrastico-ops/VARI---morrowind). VARI's current design explicitly anticipates a shared spell-and-scroll tier framework, with five tiers (I–V). VSRI is intended to define that framework. Its exact rules and the integration contract with VARI remain to be formalized in the design documents.

## Project status

**Design phase. No playable plugin release is available yet.**

This repository currently contains the project overview and foundational design records. Spell values, scroll values, costs, durations, record scope, and implementation tooling have not yet been established.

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
| `docs/DESIGN.md` | Design goals, balancing principles, and the rules to be established. |
| `docs/DECISIONS.md` | Accepted decisions, trade-offs, and unresolved questions. |
| `CHANGELOG.md` | Project and release history. |
| `LICENSE` | MIT License. |

Implementation files, data sources, build tools, and automated checks will be added after the record scope and data model have been agreed.

## Requirements and installation

There is no plugin to install at this stage. Requirements, supported game versions, masters, compatibility, and installation instructions will be documented when an initial plugin is available.

## License

VSRI is released under the [MIT License](LICENSE).