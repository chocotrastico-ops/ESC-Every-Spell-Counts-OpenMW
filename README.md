# ESC - Every Spell Counts

**A Morrowind mod for OpenMW that reworks every vanilla spell and scroll so that it is usable, useful and worth casting.**

> "What's the point of having so many diverse spells if the first thing players do is head straight for spellmaking?" (Remmy)

In vanilla Morrowind most spells for sale are too weak or too short to matter (the best Resist Common Disease spell gave 30% for 10 seconds), so players go straight to spellmaking. ESC keeps vanilla where it works and fixes what doesn't:

- **Every spell has a purpose.** Buffs last long enough to use (most 300 s), harmful spells hit hard enough to beat casting damage twice, and no spell is matched or beaten by another for the same magicka. A few are odd or useless on purpose, and cost next to nothing.
- **Spells have a personality.** Fire burns on after the hit, frost lingers, shock hits at once and costs more, poison is slow and long, a threat worth preparing for. Curses last a whole fight. Vanilla's identical twins became creative variants.
- **Magicka stays scarce, and spells can fail.** Costs are set by hand (auto-calc is off), mostly near vanilla. Cost is still the skill gate.
- **Names that sort themselves.** `[DHF1] Minor Flamebolt` is Destruction, take Health, Fire, tier 1, and `[DHF3+] Fireball` has a large area. Your spell list groups by school, then by the job a spell does: all attacks together, all resistances, all heals. [How to read a name](docs/SPELLS.md#how-to-read-a-name).
- **Something to buy at every level.** Damage has six tiers, each with a touch, a bolt for one target and from tier 3 on a ball for a group. 452 spells are for sale, 77 of them new. The higher a merchant's rank in the guild or the Temple, the stronger what they teach.
- **Protection has two jobs.** Resistances last 5 minutes or more and prepare you for a dungeon. Elemental shields really hurt whoever hits you. The first steps are cheap, so warriors have something to cast too.
- **Strong spells are earned.** Spells cost four times as much gold as in vanilla, so there is something to save for. Most first spells are still cheap, 80 to 160 gold. Making your own spells works as in vanilla, but to use Absorb Health in them, you first have to buy a spell for 5,000 gold, and for Paralyze one for 2,000.
- **Antidotes are cheap and light:** 3 gold, weight 0.1.
- **Scrolls are for using.** Most are 10 to 25% stronger than the spell they follow and cost 5 to 150 gold; a few very powerful ones stay expensive.
- **Enemies are worth fighting.** They cast the new versions, and their damage spells follow the same rules as the ones you can buy. Ghosts, bonewalkers and bonelords have a damage spell of their own. People who don't sell spells no longer know the ones that only waste their magicka, so they use their real attacks. The seven Ash Vampires have spells that fit a mini-boss. Creatures that couldn't cast, or had nothing to cast, get a spell, and Atronachs, Golden Saints, Winged Twilights and others a set of their own.

ESC is a companion to [VARI — Vanilla Alchemy Re-Implemented](https://github.com/chocotrastico-ops/VARI-Vanilla-Alchemy-Re-Implemented-Morrowind), its foundation. **Load ESC after VARI:** both change the antidotes, and the last one loaded wins.

## Status

**Testing phase.** The plugin holds 647 spells (112 of them new), 125 scrolls, 100 creatures, three antidotes and two game settings (spell prices and the damage of elemental shields). It changes no magic effects, so it works with mods that change how spells look. Vanilla spells and scrolls it doesn't change are left alone. Remmy has tried the patches in game; the changes of 0.10.0 and later are not played yet. Parts are tested in the real engine ([dev/engine_tests](dev/engine_tests/README.md)). An MWSE version comes later.

## Versions

ESC, its installer and all patches are version **0.29.1**. They have shared one number since 0.21.0. Everything becomes 1.0.0 after Remmy has played it.

## Installation (OpenMW 0.51 or newer)

Requires Morrowind, Tribunal and Bloodmoon.

**With a mod manager that supports FOMOD:** download the zip from [Releases](https://github.com/chocotrastico-ops/ESC-Every-Spell-Counts-OpenMW/releases) and install it. It installs ESC and asks on one page which patches you want.

**By hand:** unzip the same file (or download this repository) and add `main/ESC - Every Spell Counts/` as an OpenMW data directory.

**In both cases,** enable **[ESC] - [Every Spell Counts].ESP** and **[ESC] - [Every Spell Counts].omwscripts** in the launcher. Without the `.omwscripts` file, about 520 NPCs would lose their spells (see below).

**Coming from 0.14.0 or older:** every plugin has a new name since 0.15.0. Remove the old files, then enable the new ones. An old patch doesn't work with the renamed ESC. OpenMW may warn that an old save misses a file: that is the old name.

## Patches for other mods

Each folder in `patches/` is a small separate mod. Install it only if you use the mod it is for. The installer offers all of them. The last two are **merged patches**: several patches in one file, which play the same as the separate ones.

| Patch | Made for | Needs, besides ESC | Spells |
| --- | --- | --- | --- |
| [Tamriel Rebuilt](patches/Tamriel%20Rebuilt/) | TR_Mainland 26.11a, Tamriel_Data 26.08 | `TR_Mainland.esm`, `Tamriel_Data.esm` | [72, sold by its vendors, and 10 creatures](patches/Tamriel%20Rebuilt/SPELLS.md) |
| [Beware the Sixth House](patches/Beware%20the%20Sixth%20House/) | version 3.0.2, by mort | `Beware the Sixth House.ESP` | [18, cast by its enemies, and 19 creatures](patches/Beware%20the%20Sixth%20House/SPELLS.md) |
| [More Deadly Morrowind Denizens](patches/More%20Deadly%20Morrowind%20Denizens/) | version 1.05 | `MDMD - More Deadly Morrowind Denizens.ESP` | [150, cast by its enemies, and 18 creatures](patches/More%20Deadly%20Morrowind%20Denizens/SPELLS.md) |
| [More Deadly Morrowind Denizens + Beware the Sixth House](patches/More%20Deadly%20Morrowind%20Denizens%20%2B%20Beware%20the%20Sixth%20House/) | both mods, same versions | both of their plugins | the same 168, and 37 creatures |
| [All Patches](patches/All%20Patches/) | all three mods, same versions | all four of their plugins | the same 240, and 47 creatures |

To install one by hand, add its folder as a data directory and enable its ESP **below** ESC and the mod it is for. The game doesn't start with a patch if one of the plugins it needs is missing. You can use all three together, or a merged patch **instead of** the separate ones that are in it.

Good to know:

- **Tamriel Rebuilt's design comes first in its patch:** no spell loses an effect, and "perfect" spells stay at 100%. So a few of them are better than ESC's own. In the patch for Beware the Sixth House ESC's design comes first, with the ideas of the mod. The Denizens keep their author's effects, except for six spells.
- **The other mod's people cast the changed spells too,** so some fights change.
- **Another mod that edits the same creature** conflicts with ESC or a patch: the last one loaded wins. ESC changes 100: the seven Ash Vampires, most undead except ordinary skeletons, Dremora, Hungers, Hircine's Aspects, Atronachs, Golden Saints, Winged Twilights, Ogrims, Centurions, Alits, Kwama Warriors, the Bull Netch, three ash ghouls, the Goblin, the Blighted Shalk and a few unique ones ([who gets what](docs/DESIGN.md#9-npcs-and-creatures)). The Tamriel Rebuilt patch changes ten more, the one for Beware the Sixth House 19, and the one for the Denizens 18.
- **MDMD - Creatures Add-On** is part of the Denizens patch since 0.22.0, whether you use the add-on or not. If you do, load it above the patch.
- **Not covered:** scrolls and unsold spells of Tamriel Rebuilt, and the modular files of Beware the Sixth House.

### Mods that need no patch

Checked against their files on 2026-12-23. They share no spell or scroll with ESC, so any load order works.

- **Bloodmoon Rebalance 1.4.1**
- **Tribunal Rebalance 1.2.** It changes three vendors in Mournhold. In the base game and its expansions, nobody then sells Great Levitate, Absorb Strength (ranged), Sublime Wisdom tier 3, Drain Alchemy and Drain Unarmored. Tamriel Rebuilt's vendors still sell the first two.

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
| `main/ESC - Every Spell Counts/` | **The mod**: everything a player installs. The ESP is built from `ESC.json`; don't edit it by hand. The `.omwscripts` file and `scripts/ESC/` are OpenMW Lua and give auto-stat NPCs their spells, and merchants the new ones. `about.json` holds its name and files. |
| `ESC.json` | The plugin's source (tes3conv JSON), generated from the spell and scroll tables by `tools/sync_spells.py`. |
| `tools/sync_spells.py` | Spell and scroll tables, `economy.md` and master files → `ESC.json`, with consistency checks. |
| `tools/balance_checks.py` | Two balance rules that `sync_spells.py` checks: no worse copies (spells and scrolls), and no spell much dearer than a homemade version. |
| `tools/make_spell_list.py`, `tools/spells_for_sale.json`, `tools/scroll_groups.json` | `ESC.json` → `docs/SPELLS.md` and `docs/SCROLLS.md`. |
| `tools/spell_tags.py` | The families, letters and symbols of the name tags, and the check that each tag fits its spell. |
| `tools/check_rules.py` | Checks `ESC.json`: structure, masters, and spell rules (no auto-calc, 1–8 effects with one exception, names of at most 31 characters, valid effect fields), and scroll rules. |
| `tools/check_script_tables.py` | Checks `enemy_spells.lua` and `merchant_spells.lua`: every spell exists, IDs are in small letters, schools are real, rows go from strong to weak, merchants only get spells that are for sale. Needs `luajit`. |
| `tools/build_esc.py` | `ESC.json` → ESP, with a JSON → ESP → JSON round-trip check; `--check` verifies the committed ESP is up to date. |
| `patches/` | Patches for other mods, one folder each: the plugin, its source (`spells.json`), its spell list, and `about.json` (its name, and the mod it is for). A merged patch has only the plugin and an `about.json` that names its parts. |
| `tools/build_patches.py` | The patches: private tables and the other mods' files → `spells.json` and `SPELLS.md` → ESPs, with the rules for patches (DESIGN §17). It also builds the merged patches from the separate ones. `--check` verifies the committed ESPs. |
| `VERSION` | The version of ESC, the installer and all patches: the only place where the number is written by hand. |
| `tools/build.py` | Runs the tools below in the right order: one command for everything. `--check` only looks. GitHub runs it too. |
| `tools/build_fomod.py` | Builds the installer's zip from `main/` and `patches/`. It checks that the versions here and in the changelog agree, and plays every combination of choices. |
| `tools/gen_npc_spell_data.py` | Generates `npc_spell_data.lua` from the three master files. |
| `tools/hardcoded_effect_flags.txt` | Magic effect flags the engine keeps outside the ESM (from OpenMW 0.51.0). |
| `dev/engine_tests/` | Tests that run ESC in the real OpenMW 0.51, without a screen. See its [README](dev/engine_tests/README.md). |
| `.github/workflows/ci.yml` | CI: Python and Lua syntax, then `tools/build.py --check`; publishes the installer after a merge. |

## Building

Needs Python 3.10+ and [`tes3conv` v0.4.1](https://github.com/Greatness7/tes3conv/releases/tag/v0.4.1) on `PATH` (or pass `--converter`).

```sh
# Everything: ESC, the spell and scroll lists, the patches, and the installer in dist/
python3 tools/build.py
# The same after a change to the private tables. DATA holds the three master files, and the other mods' plugins if you have them.
python3 tools/build.py --design /path/to/spells --data DATA
# Only look whether everything is up to date
python3 tools/build.py --check
```

It also needs `luajit`. It runs the other tools in the right order and stops at the first problem. Each tool still works alone.

**A new version:** change the number in `VERSION`, add a section to the changelog, and run `tools/build.py`. It writes the number everywhere else, also into the plugins. This needs no private tables or master files. After the merge, GitHub makes the release.

`build_esc.py --check` rebuilds in a temporary folder and fails if the committed ESP differs (tes3conv's output is deterministic). These checks prove the data is consistent, not that the balance is right or that it plays well in game.

## NPC spell script (OpenMW)

ESC turns auto-calc off on the spells it changes so it can set its own costs. OpenMW only gives NPCs with auto-calculated stats ("auto-stat" NPCs) spells that keep the auto-calc flag, so without help the 523 vanilla NPCs that get spells this way (of 1,939 auto-stat NPCs) would lose them. NPCs with hand-made spell lists, creatures and spell vendors would not lose anything.

`npc_spells.lua` fixes this. When an auto-stat NPC who sells spells loads, it runs OpenMW 0.51's own spell-picking rules with vanilla's spell costs and load order (baked into `npc_spell_data.lua`), so that NPC gets every spell ID it gets in vanilla, except curses. Those spells carry ESC's effects. The engine still hands out the spells ESC leaves vanilla, and with fewer spells to choose from it adds about 11 odd ones to 500 NPCs. The script takes those away from enemies.

- Works out each NPC's stats from its race, class and level, like the engine does, instead of reading them. The vampires' own scripts raise their stats after the engine has picked, so reading them gave 17 vampires the wrong spells.
- **Enemies get their spells from ESC's own table,** `enemy_spells.lua`. An enemy is everyone who doesn't sell spells. By the class, skill and magicka of an enemy, the table gives the best spell for each job of its schools, such as poison, fire, blind or summon ([the rules](docs/DESIGN.md#9-npcs-and-creatures)). **You can edit the table** with a text editor; it explains itself. People you met before you installed this version change too.
- **Enemies with hand-made lists keep them,** except for a few spells: the Burden and Weary spells, the strong Drain Fatigue spells, weaknesses, most elemental shields and Rapid Regenerate. Crushing Burden needs 65 in Alteration. Instead of Sleep, the Blasts and Dire Toxic Cloud they get a weaker spell of the same kind. Enemies wasted their magicka on these instead of attacking. This list is in the same file, under `handWritten`.
- **Merchants get new spells to sell** from a fixed list, `merchant_spells.lua`: 32 people who sell spells already ([who sells what](docs/DESIGN.md#9-npcs-and-creatures)). ESC doesn't change their records, so other mods can. **You can edit the list** like the table.
- Also gives **Bandit's Cure**, a new spell, to every NPC with Restoration 20 or more who isn't a vendor (810 people in the main game). It cures their own poison, so you can't poison someone and wait out of reach.
- Runs once per NPC type per session; after that, each NPC load is one table lookup and one check per spell that the NPC knows or gets. Stores nothing in the save itself; the game remembers which spells each NPC knows.
- If a table names a spell, a merchant or a school that the game doesn't know, the script says so in the log and skips it.
- If `[ESC] - [Every Spell Counts].ESP` is not loaded, the script says so once in the log (`openmw.log`) and does nothing.
- Known difference: OpenMW gives auto-calc spells only to the first copy of an auto-stat NPC loaded at the same time; the script gives every copy its spells.

To regenerate the data table (needs `tes3conv`):

```sh
python3 tools/gen_npc_spell_data.py Morrowind.esm Tribunal.esm Bloodmoon.esm
```

## License

ESC is released under the [MIT License](LICENSE).
