# VSRI — Decisions and Open Questions

This file records project decisions separately from the design rules in [DESIGN.md](DESIGN.md) and the history in [CHANGELOG.md](../CHANGELOG.md).

Do not silently resolve an open question while making an unrelated change. Record the decision here and update the design document when the rule is established.

## Accepted Project Facts

### 1. Project identity

The project is named **VSRI — Vanilla Spells Re-Implemented** and is maintained in the repository `chocotrastico-ops/Vanilla-Spells-Re-Implemented-Morrowind`.

### 2. Companion to VARI

VSRI is a companion project to [VARI — Vanilla Alchemy Re-Implemented](https://github.com/chocotrastico-ops/VARI---morrowind). VSRI covers spells and scrolls; VARI covers vendor-sold potions and ingredient effects.

### 3. Shared spell-and-scroll tiers are part of the intended architecture

VARI's current design document states that it defines its own spell and scroll tiers I–V, which a future spells-and-scrolls mod will also use. VSRI is intended to formalize that spell-and-scroll framework.

**Status:** The shared five-tier direction is established by VARI's existing design. The exact tier definitions, values, and integration contract remain open until VSRI's design is agreed.

### 4. Repository license

The repository uses the MIT License. The existing license file is retained.

### 5. Canonical JSON source and ESP build pipeline

`VSRI.json` is the canonical editable source. The generated plugin is `dist/VSRI.ESP` and must not be edited by hand.

`tools/build_vsri.py` uses Greatness7's `tes3conv` v0.4.1 (or a compatible version) to convert JSON to ESP and back to JSON. It compares the round-trip result with the source and writes the output only when serialized data is preserved.

`tools/check_rules.py` validates the current structural rules: one Header first, a matching object count, non-empty record types and IDs, and case-insensitive ID uniqueness within each record type. It does not yet validate gameplay balance.

GitHub Actions runs Python syntax checks, the source structure validator, and the JSON → ESP → JSON round-trip build. The CI workflow pins the `tes3conv` v0.4.1 Linux release by SHA-256.

**Current limitation:** `VSRI.json` contains only a Header record and declares no masters. The empty ESP build is a pipeline test artifact, not a playable plugin. Master requirements and record scope remain undecided.

### 6. Auto-calc off on every spell, plus an NPC spell script (2026-12-17)

Every base spell has auto-calc turned off and uses a cost VSRI sets by hand. Spellmaking is not changed.

*Why (Remmy):* "All spells will have 'automatic calculation' disabled; this means they will use the cost we set, rather than the cost derived from the formula (which simplifies everything). The spellmaking system remains as is for those who want to create overpowered spells, but the base spells will all now be useful."

**Consequence found in OpenMW's code:** auto-stat NPCs only receive spells that keep the auto-calc flag (`apps/openmw/mwmechanics/autocalcspell.cpp`). The check is in the engine's C++ and cannot be switched off by a mod. Remmy confirmed it in game with a test ESP.

**Chosen fix:** an OpenMW Lua global script (`scripts/VSRI/npc_spells.lua`) gives auto-stat NPCs their spells, using vanilla's own picking rules with vanilla's baked costs and record order, so the distribution stays exactly vanilla's.

*Why (Remmy):* "The idea, obviously, is for players to be affected by the negative spells." He also asked that the vanilla distribution be kept, so that "spells characteristic of certain enemies are still distributed as they were originally", and that the script be "as optimized and lightweight as possible, without compromising functionality".

**Rejected:**
- *Fixed-cost copies sold by vendors, vanilla records kept for NPCs:* edits 88 vendor NPC records, which any mod touching those NPCs would undo.
- *Removing never-picked spells from the table* (360 of 715 are never given to a vanilla auto-stat NPC): halves the table but NPCs added by other mods could no longer receive them.
- *A precomputed spell list per NPC:* no runtime picking, but a 284 KB table, and NPCs from other mods or changed by other mods would get wrong or no spells.

The table stays one file in record order (the picking rules depend on that order), written with named fields for readability (Remmy's choice).

**Platform:** OpenMW is the official target; MWSE is secondary. Remmy: "if it doesn't work in OpenMW, the project is cancelled." An MWSE version of the script is not written yet.

## Provisional Design Direction

These points describe the working direction, not finalized mechanics:

- Balance should come from purposeful roles, coherent progression, and meaningful costs, not indiscriminate reductions in power.
- Spells and scrolls should be evaluated as related but distinct ways to access magic.
- The design should preserve meaningful choices between spellcasting, scroll use, and custom spell creation, if custom spell creation remains in scope.
- VSRI should provide a reliable tier reference for VARI without allowing potion balance to dictate spell balance.

## Open Questions

### Scope

1. Does VSRI change every vanilla spell record, or only spells normally obtainable by players?
2. Are player-created spells affected directly, or does VSRI only rebalance the spells that serve as templates and references?
3. Is the vanilla spellmaking system itself within scope?
4. Which scroll records are included?
5. Do quest-specific and unique spells or scrolls remain vanilla?
6. Are spell and scroll vendor prices, inventories, and availability part of the rework?
7. Are enchanted items and other sources of magical effects explicitly outside scope?

### Tiers and progression

8. What does each of the five tiers (I–V) mean in gameplay?
9. How are effects assigned to tiers?
10. Do all effects follow the same magnitude progression, or do threshold effects need separate rules?
11. How should duration and area progress within a tier?
12. How are spells and scrolls of the same tier related?
13. How should custom spells fit into the tier framework?
14. How should tier identity be represented in spell and scroll names or descriptions?

### Spell balance

15. Which parts of vanilla casting behavior remain unchanged?
16. How should magnitude, duration, area, casting cost, and casting difficulty be balanced against one another?
17. Should spell costs be derived from effect values, standardized by tier, or handled through another rule?
18. How should effects with no magnitude or unusual mechanics be classified?
19. How should the design preserve the value of investing in magic skills and attributes?

### Scroll balance

20. What makes a scroll worth carrying and consuming rather than casting an equivalent spell?
21. How should scroll prices and scarcity relate to their tier and effect?
22. Should a scroll generally match, exceed, or fall below an equivalent spell, and what exceptions are justified?
23. Do scrolls use the same effect magnitudes as spells, or do they need their own balancing rules?

### Implementation and compatibility

24. Which game masters and expansions are required?
25. Is the target a standard ESP without gameplay scripts, like VARI?
26. Which game versions and engines are supported, including OpenMW?
27. Which master files and expansions should VSRI depend on? The current empty source declares no masters.
28. Which gameplay design rules can be checked automatically, and which require in-game testing?

## Change Log

| Date | Entry |
| --- | --- |
| 2026-12-17 | Initial project decisions and open questions recorded. |
| 2026-12-17 | Decision 6: auto-calc off on every spell, plus the OpenMW NPC spell script. |