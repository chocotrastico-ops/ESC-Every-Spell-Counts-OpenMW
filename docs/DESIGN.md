# VSRI — Design Document

> **Status:** Working framework. No spell values, scroll values, tier magnitudes, prices, durations, or implementation rules have been finalized.
>
> This document establishes the questions and principles that every future change must follow. It is not a change history; see [CHANGELOG.md](../CHANGELOG.md). Accepted decisions and unresolved questions belong in [DECISIONS.md](DECISIONS.md).

## 1. Purpose

VSRI (Vanilla Spells Re-Implemented) rebalances Morrowind's spells and scrolls around clear gameplay roles, consistent progression, and a coherent relationship between magical power and its costs.

The aim is not to make magic weak. Magic should remain rewarding and capable, while preserving meaningful choices between effects, spell tiers, scrolls, custom spells, and other gameplay systems.

VSRI is a companion project to [VARI — Vanilla Alchemy Re-Implemented](https://github.com/chocotrastico-ops/VARI---morrowind). VARI's current design calls for a future spells-and-scrolls system with five shared tiers (I–V), using equivalent spell tiers as the reference for potion potency. VSRI is intended to formalize the spell-and-scroll side of that framework.

The precise tier rules and the integration contract with VARI are not finalized. Until they are agreed, values in VARI should be treated as its current balancing reference, not as proof that VSRI's spell records have already been designed.

## 2. Design Pillars

Every rule must serve these goals. When rules conflict, the pillars determine which one takes priority.

1. **Balanced, not dominant.** Magic should be powerful and rewarding without allowing a single effect, spell, or combination to trivialize the game.
2. **Every spell has a purpose.** Effects should have recognizable roles and meaningful applications. A spell should not be retained at a value or cost that makes it consistently inferior to another option without a deliberate reason.
3. **Spells and scrolls have distinct roles.** Their balance must account for how they are acquired and used, their costs, their reliability, and the fact that scrolls are consumable.
4. **Progression should be coherent.** Magnitude, duration, area, cost, and availability should follow understandable rules rather than unrelated adjustments.
5. **Logical and lore-friendly.** Effects, names, and the availability of magical knowledge should fit Morrowind's world.
6. **No exploits.** The system should not create repeatable combinations that generate unintended power, bypass intended costs, or permanently damage NPCs in ways that undermine gameplay.
7. **Consistent.** Every deliberate exception must be documented with its reason. An unexplained break from an established rule is a potential bug.

## 3. Scope

The project is concerned with the balance and progression of vanilla spells and scrolls.

The following questions must be resolved before implementation:

- Which vanilla spell records are included, and whether the scope includes every spell or only spells available through normal acquisition.
- Whether player-created spells and the spellmaking system are changed, used as a balancing reference, or deliberately left untouched.
- Which scroll records are included, including unique, quest-related, and expansion content.
- Whether spell vendors, scroll vendors, stock, prices, and availability are part of the rework.
- Which game masters and expansions are required.
- Whether the final implementation can remain a standard plugin without scripts.

Do not assume that a change to a spell record automatically defines how custom spells, enchanted items, or other sources of the same effect should behave. Their scope must be explicit.

## 4. Spell and Scroll Roles

Spells and scrolls may deliver related effects, but they are not interchangeable items.

A spell is part of the character's ongoing access to magic. Its balance must account for the cost and requirements of casting, the character's investment in magic, and the opportunity to choose or create other spells.

A scroll is a consumable source of a magical effect. Its balance must account for its finite supply, acquisition cost, convenience, and the value of using it instead of spending resources on a spell.

These differences should create meaningful choices rather than making one form of magic universally superior.

The exact relationship between a spell and its equivalent scroll remains an open design decision. No universal potency ratio or price ratio is established here.

## 5. Shared Tier Framework

VARI's design specifies five spell and scroll tiers, I–V, and anticipates that a future spells-and-scrolls project will provide their shared reference.

VSRI is intended to establish this framework. The following details remain to be designed:

- What each tier represents in gameplay.
- How effects are assigned to tiers.
- How magnitude and duration progress within and between tiers.
- Whether a tier represents the same relative power for every effect, or whether functional thresholds and effect-specific rules are necessary.
- How scrolls correspond to spells of the same tier.
- How custom spells fit into the framework.
- How VSRI communicates the tier of a spell or scroll in the game.

The tier framework must be useful to VARI without forcing potion balance and spell balance to use identical rules. VARI's current model treats a potion as a fraction of a same-tier spell's magnitude, with effect-specific exceptions. VSRI must provide a clear reference for that comparison.

No numerical ladder is finalized in this document.

## 6. Balancing Dimensions

Every spell and scroll family should be evaluated using the dimensions relevant to its effect and record:

- **Magnitude:** how strong the effect is.
- **Duration:** how long the effect remains active.
- **Area and target:** how broadly and under what conditions the effect applies.
- **Casting requirements and cost:** what the player must invest or spend to use it.
- **Availability:** how easily the spell or scroll can be acquired.
- **Price and scarcity:** the economic cost of access, especially for consumable scrolls.
- **Role:** the gameplay situation the effect is meant to serve.

Not every dimension needs to change for every record. A change must have a documented gameplay reason and must be checked against the other dimensions.

## 7. Effect Roles and Exceptions

Effects should be grouped or otherwise classified in a way that makes their relative value and intended application understandable.

The classification system has not yet been chosen. It must account for differences between effects that scale smoothly and effects that have functional thresholds, as well as effects whose duration or area matters more than magnitude.

Every deliberate exception must be recorded with:
- The affected spell, scroll, or effect.
- The rule it breaks.
- The reason the exception is necessary.
- Any consequences for VARI's spell-tier reference.

## 8. Relationship with VARI

VSRI and VARI are companion projects with separate responsibilities:

- **VSRI** defines the spell-and-scroll framework and rebalances those records.
- **VARI** rebalances vendor-sold potions and ingredient effects, using equivalent spell tiers as a reference for potion potency.

The projects should share tier definitions and relevant balance references. They should not become mechanically dependent unless implementation requires it.

Changes to VSRI's tier definitions must be reviewed for their effect on VARI. Conversely, VARI's potion values must not silently dictate spell balance. Each project must preserve its own gameplay role.

## 9. Change Checklist

Before a spell, scroll, or effect is added or changed, answer the relevant questions:

1. What gameplay role is this effect meant to serve?
2. Which tier does it belong to, and why?
3. Is its magnitude appropriate for its tier and effect type?
4. Is its duration appropriate for its role?
5. Do area, target, casting cost, and acquisition cost change its effective power?
6. Does the spell remain a worthwhile option without making other forms of magic irrelevant?
7. Does the equivalent scroll have a distinct reason to exist as a consumable?
8. Does the change preserve meaningful choices for custom spell creation, where applicable?
9. Could repeated use or combinations create an exploit?
10. Does the change remain consistent with the shared VARI tier reference?
11. If it breaks a rule, is the exception recorded with its reason?

## 10. Source and Build

`VSRI.json` is the canonical editable source for the plugin header and all future spell, enchantment, and scroll-item records. The ESP is a generated build artifact; do not edit it by hand.

`tools/build_vsri.py` uses Greatness7's `tes3conv` to:

1. Convert `VSRI.json` to a candidate ESP in a temporary directory.
2. Convert that ESP back to JSON.
3. Compare the normalized source and round-trip data.
4. Copy the candidate to `dist/VSRI.ESP` only after the round-trip succeeds.

The builder defaults to `tes3conv` on `PATH` and supports an explicit `--converter` path and `--output` destination. The repository CI uses the pinned `tes3conv` v0.4.1 release and verifies its archive checksum.

`tools/check_rules.py` currently checks only source structure: the TES3 Header, declared object count, record types, and case-insensitive ID uniqueness within each record type. It does not yet check spell or scroll balance. Gameplay rules will be added only after they are established in this document.

**Current source state:** `VSRI.json` contains only a Header record, with no gameplay records or master dependencies. A successful build at this stage verifies the build pipeline's empty-plugin path; it is not a playable release.

## 11. Validation and Testing

A successful JSON → ESP → JSON round trip verifies serialized-data consistency. It does not prove that a spell is balanced, behaves correctly in game, or is compatible with another mod.

In-game testing and compatibility testing must be recorded separately from structural validation. Do not present untested balance or compatibility as verified.