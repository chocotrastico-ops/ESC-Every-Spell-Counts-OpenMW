# ESC - Every Spell Counts

**A Morrowind mod for OpenMW that reworks every vanilla spell and scroll so that it is usable, useful and worth casting.**

> "What's the point of having so many diverse spells if the first thing players do is head straight for spellmaking?" (Remmy)

In vanilla Morrowind most spells for sale are too weak or too short to matter (the best Resist Common Disease spell gave 30% for 10 seconds), so players go straight to spellmaking. ESC keeps vanilla where it works and fixes what doesn't:

- **Every spell earns its place.** Buffs last long enough to use (most 300 s), harmful spells hit hard enough to beat casting damage twice, and no spell is matched or beaten by another for the same magicka.
- **Spells have a personality.** Fire burns on after the hit, frost lingers, shock is cheaper, poison is weak but long. Vanilla's identical twins became creative variants.
- **Magicka stays scarce, and spells can fail.** Costs are set by hand (auto-calc is off), mostly near vanilla. Cost is still the skill gate.
- **Names that sort themselves.** `[DFiA1] Fireball` is Destruction, Fire, Area, tier 1. Your spell list groups by school, then by what a spell does. [How to read a name](docs/SPELLS.md#how-to-read-a-name).
- **Strong spells are earned.** Spells cost twice as much gold, making your own costs even more, and Paralyze, Absorb Health and Invisibility cost more magicka to put in your own spells.
- **Scrolls are for using.** Most cost 40-120 gold and do one clear job; a few very powerful ones stay expensive.
- **NPCs and creatures keep their spells** and cast the new versions; their damage spells are never weaker than the ones you can buy.

ESC is a companion to [VARI — Vanilla Alchemy Re-Implemented](https://github.com/chocotrastico-ops/VARI-Vanilla-Alchemy-Re-Implemented-Morrowind), its foundation.

## Status

**Testing phase.** The plugin holds 456 spells, 125 scrolls, two game settings (spell and spellmaking prices) and three magic effect base costs. Vanilla spells and scrolls it doesn't change are left alone. Nobody has played this version yet; parts of it are tested in the real engine ([dev/engine_tests](dev/engine_tests/README.md)). An MWSE version comes later.

## Installation (OpenMW 0.51 or newer)

1. Download `ESC - Every Spell Counts.ESP`, `ESC - Every Spell Counts.omwscripts` and the `scripts/` folder (or the whole repository).
2. Add the folder as an OpenMW data directory.
3. In the launcher, enable both **ESC - Every Spell Counts.ESP** and **ESC - Every Spell Counts.omwscripts**.

Requires Morrowind, Tribunal and Bloodmoon. Without the `.omwscripts` file, about 520 NPCs would lose their spells (see below).

## Patches for other mods

Each folder in `patches/` is a small separate mod. Install it only if you use the mod it is for.

| Patch | What it does |
| --- | --- |
| `patches/Devilish Elemental Spells` | For [Devilish Elemental Spells](https://www.nexusmods.com/morrowind/mods/61305) 3.6.8 on OpenMW 0.51. Devilish's versions of 24 fire, frost and shock spells get ESC's damage, magicka and name tags. Fire burns on and frost lingers. |

To install it:

1. Install ESC and Devilish Elemental Spells.
2. Add the patch's folder as a data directory **after Devilish's**. It replaces ten of Devilish's small files. In the wrong order, the names and the burn are missing.
3. Enable **ESC - Devilish Elemental Spells patch.ESP** below both mods. The game doesn't start with it if one of them is missing.

**New letters in the tags**, for the kinds of spell that only Devilish has: **C** is a channel that lasts four seconds (`[DFiC3] Fire Stream`), **V** a volley of three splinters (`[DFrV2] Ice Splinters`), **J** lightning that jumps to other people (`[DSJ3] Chain Lightning`).

**Before you use it:** Devilish's fire balls, splinters, streams, winds and lightning channels never fail, whatever your skill. In ESC, the cost is what keeps strong spells away from beginners, so this makes the game easier. The patch is made for Devilish 3.6.8: with another version, use it only after it is updated.

## Documentation

| Document | What it holds |
| --- | --- |
| [docs/INTENT.md](docs/INTENT.md) | What the mod is for and why, in Remmy's own words. Carries slightly more authority than the design: "the rules serve the cause, not the other way around." |
| [docs/SPELLS.md](docs/SPELLS.md) | **Every spell you can buy**: effect, magicka, skill and gold. Made from the plugin. |
| [docs/SCROLLS.md](docs/SCROLLS.md) | **Every scroll ESC changes**: effect and gold. Made from the plugin. |
| [docs/DESIGN.md](docs/DESIGN.md) | The single source of truth for the rules: engine facts, how a spell is judged, numbers, durations, personalities, values by school, names, NPCs, exceptions and open questions, workflow, files. |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Project decisions with their whys and the rejected alternatives. |
| [CHANGELOG.md](CHANGELOG.md) | History. |

The working tables, which also hold every spell's vanilla values, are kept privately because they contain Bethesda data; the plugin is built from them (DESIGN.md §12).

## Repository layout

| Path | Purpose |
| --- | --- |
| `ESC - Every Spell Counts.ESP` | The plugin. Built from `ESC.json`; don't edit it by hand. |
| `ESC.json` | The plugin's source (tes3conv JSON), generated from the spell and scroll tables by `tools/sync_spells.py`. |
| `ESC - Every Spell Counts.omwscripts`, `scripts/ESC/` | OpenMW Lua: gives auto-stat NPCs their spells. |
| `tools/sync_spells.py` | Spell and scroll tables, `economy.md` and master files → `ESC.json`, with consistency checks. |
| `tools/balance_checks.py` | Two balance rules that `sync_spells.py` checks: no worse copies (spells and scrolls), and no spell much dearer than a homemade version. |
| `tools/make_spell_list.py`, `tools/spells_for_sale.json`, `tools/scroll_groups.json` | `ESC.json` → `docs/SPELLS.md` and `docs/SCROLLS.md`. |
| `tools/spell_tags.py` | The letters of the name tags, and the check that each tag fits its spell. |
| `tools/check_rules.py` | Checks `ESC.json`: structure, masters, and spell rules (no auto-calc, 1–8 effects, names of at most 31 characters, valid effect fields), and scroll rules. |
| `tools/build_esc.py` | `ESC.json` → ESP, with a JSON → ESP → JSON round-trip check; `--check` verifies the committed ESP is up to date. |
| `tools/gen_npc_spell_data.py` | Generates `scripts/ESC/npc_spell_data.lua` from the three master files. |
| `patches/` | Patches for other mods, one folder each. |
| `tools/build_devilish_patch.py` | `ESC.json` → the plugin of the Devilish patch. Stops if the names or numbers in the patch's Lua files don't agree with ESC; `--check` verifies the committed plugin. |
| `tools/hardcoded_effect_flags.txt` | Magic effect flags the engine keeps outside the ESM (from OpenMW 0.51.0). |
| `dev/engine_tests/` | Tests that run ESC in the real OpenMW 0.51, without a screen. See its [README](dev/engine_tests/README.md). |
| `.github/workflows/ci.yml` | CI: Python and Lua syntax, `check_rules.py`, the round-trip build and the up-to-date check. |

## Building

Needs Python 3.10+ and [`tes3conv` v0.4.1](https://github.com/Greatness7/tes3conv/releases/tag/v0.4.1) on `PATH` (or pass `--converter`).

```sh
# 1. Spell and scroll tables -> ESC.json (needs the private tables and the three master files)
python3 tools/sync_spells.py --design /path/to/spells Morrowind.esm Tribunal.esm Bloodmoon.esm
# 2. Check the source
python3 tools/check_rules.py
# 3. Build "ESC - Every Spell Counts.ESP" at the repository root
python3 tools/build_esc.py
# 4. Update the public spell and scroll lists
python3 tools/make_spell_list.py
# 5. Update the patch for Devilish Elemental Spells
python3 tools/build_devilish_patch.py
```

`build_esc.py --check` rebuilds in a temporary folder and fails if the committed ESP differs (tes3conv's output is deterministic). These checks prove the data is consistent, not that the balance is right or that it plays well in game.

## NPC spell script (OpenMW)

ESC turns auto-calc off on the spells it changes so it can set its own costs. OpenMW only gives NPCs with auto-calculated stats ("auto-stat" NPCs) spells that keep the auto-calc flag, so without help the 523 vanilla NPCs that get spells this way (of 1,939 auto-stat NPCs) would lose them. NPCs with hand-made spell lists, creatures and spell vendors are not affected.

`scripts/ESC/npc_spells.lua` fixes this. When an auto-stat NPC loads, it runs OpenMW 0.51's own spell-picking rules with vanilla's spell costs and load order (baked into `npc_spell_data.lua`), so every auto-stat NPC gets every spell ID it gets in vanilla. Those spells carry ESC's effects. The engine still hands out the spells ESC leaves vanilla, so about 500 NPCs know some extra ones.

- Works out each NPC's stats from its race, class and level, like the engine does, instead of reading them. The vampires' own scripts raise their stats after the engine has picked, so reading them gave 17 vampires the wrong spells.
- Runs once per NPC type per session; after that, each NPC load is one table lookup and one check per picked spell. Stores nothing in the save.
- If `ESC - Every Spell Counts.ESP` is not loaded, the script says so once in the log (`openmw.log`) and does nothing.
- Known difference: OpenMW gives auto-calc spells only to the first copy of an auto-stat NPC loaded at the same time; the script gives every copy its spells.

To regenerate the data table (needs `tes3conv`):

```sh
python3 tools/gen_npc_spell_data.py Morrowind.esm Tribunal.esm Bloodmoon.esm
```

## License

ESC is released under the [MIT License](LICENSE).
