# ESC - Every Spell Counts: design

**Sibling document:** [INTENT.md](INTENT.md) holds Remmy's intent: what he wants and why, in his own words. This document holds the *how*: every rule, number and naming convention that turns that intent into spells. **Authority:** the intent document carries slightly more authority than this one: "the rules serve the cause, not the other way around" (Remmy, 2026-12-19). If the two disagree, lean toward the intent, and raise the conflict with Remmy instead of settling it silently.

This is the single source of truth for ESC's design (updated 2026-12-21: economy, Sound rebuild, NPC-only combat spells). The spell values themselves live in the spell tables listed in §12. Project decisions and their whys are in [DECISIONS.md](DECISIONS.md). Where a point is Claude's reading rather than Remmy's decision, it says so.

ESC is a Morrowind mod for OpenMW. Every vanilla spell is reworked so that it is usable, useful and has a personality of its own, and so that a base spell is a real alternative to spellmaking. VARI (Vanilla Alchemy Re-Implemented) is its foundation.

---

## 1. Scope

1. **In scope:** every Spell record of type "spell" in Morrowind, Tribunal and Bloodmoon. That covers the 357 spells for sale (including what the 3 auto-calc vendors pick at runtime) and the NPC-only and creature-only spells, but for those only part of them (§9).
   Also three effect base costs and two game settings (§15).
2. **Out of scope for now** (Remmy: "We'll leave the scrolls and MWSE for later"): scrolls, enchanted items, potions, powers, abilities, diseases, and an MWSE version.
3. **Platform:** OpenMW 0.51+ is the official target. MWSE is secondary. If it doesn't work in OpenMW, the project is cancelled.
4. **Auto-calc is off** on every spell ESC changes, so costs are set by hand. Spells ESC doesn't change aren't in the plugin and stay pure vanilla (decision 8). Spellmaking works as in vanilla, but costs more gold, and three effects cost more magicka (§15).
5. **NPC spell script** (merged in PR 1): turning auto-calc off strips auto-calc NPCs of their spells (engine C++). A global Lua script re-runs vanilla's picking rules with the vanilla costs and the engine's load order baked in, so NPCs know every spell they know in vanilla and cast the ESC versions. The engine still hands out the unchanged spells itself, so 504 auto-stat NPCs also know extra ones (about 12 each, mostly buffs, Dispel, Weakness to diseases and attribute drains). Remmy accepted that. It also covers the 3 auto-calc spell vendors (Crito Olcinius, Laurina Maria, Bronrod the Roarer).

## 2. Engine facts and premises

1. **Cast chance** = (2 × skill − cost + Willpower/5 + Luck/10) × (0.75 + 0.5 × fatigue ratio), which is ×1.25 at full fatigue. Source: UESP, verified in game by Remmy on 2026-12-18. Magnitude and duration don't affect it, so **cost is the skill gate**. (Claude once misread the source and claimed otherwise. That was wrong.)
2. **Spells must be able to fail.** No "always succeeds" flag.
3. **Magicka = Intelligence × (1 + bonuses)**:
   - Breton +0.5, High Elf +1.5, The Mage +0.5, The Apprentice +1.5, The Atronach +2.0 (with no recovery from sleep).
   - The multiplier runs from ×1 to ×4 (×4.5 for a High Elf Atronach). Remmy's design floor is ×1.5.
   - NPCs get ×2 before any bonus, so an enemy caster has twice the magicka of a player with the same Intelligence.
4. **No regeneration in play.** Magicka only returns by sleeping (0.15 × Intelligence per hour; waiting doesn't count) or from potions. A full refill takes about 6.7 h × the multiplier.
5. **Reference pool** for magic as a main skill set: **35 (level 1) to 150**. Remmy: Intelligence 35 is early or casual, 90 is late game, 100 is max.

   | Character | Int × multiplier | Magicka |
   |---|---|---|
   | Minimum caster, early / late | 35 / 90 × 1.5 | 52 / 135 |
   | Mage, early / late | 35 / 90 × 2.5 | 87 / 225 |
   | Min-maxed mage, late | 90 × 4 | 360 |

6. **Skill bands:** a spell's band is the skill at which its cast chance first reaches 80%, for Willpower 40, Luck 40 and full fatigue. In cost terms: Novice ≤10, Apprentice 11-46, Journeyman 47-96, Expert 97-146, Master 147+. Bands are context, never a problem to fix (Remmy: "the important thing is always what is the balance, cost, and magnitude").
7. **Vanilla cost formula**, used where a rule says "vanilla formula": per effect, 0.5 × (min + max) × 0.1 × base cost × (1 + duration) + 0.05 × area × base cost; ×1.5 on Target; ×0.5 overall. An instant Restore Health on Self or Touch comes to 0.125 × (min + max) + 0.125. This is the spellmaking version (it also counts an area of at least 1), which is why it's the yardstick for "better than spellmaking". Spells with auto-calc on use plain duration instead of 1 + duration (OpenMW `spellutil.cpp`).
8. **Starting spells** (OpenMW `autocalcspell.cpp`): a new character gets every "PC start" spell whose hand cost is at most their base Intelligence and whose chance, 2 × skill − cost + Wil/5 + Luck/10 (no fatigue factor), is at least fAutoPCSpellChance = 50. The picks match vanilla except at the margin: Sanctuary (cost 25) needs about 32 Illusion instead of 27, Exhausting Touch (50) can now go to a strong Destruction mage, and Feet of Notorgo needs about one more skill point.
9. **Jump height grows as encumbrance drops** (OpenMW `npc.cpp`), so Feather and Jump help each other.
10. **Use UESP formulas** (and the Russian guide) for vanilla mechanics. Read the engine source only for what the wiki doesn't cover.

## 3. How a spell is judged

1. **Level-1 fairness test:** "at level 1 with 40 in the school, is it fair that I can do this?" At skill 40, cast chance is about 80% at cost 28 or less, 50% at 52, and 20% at 75.
2. **"Why not cast damage twice?" test:** a support or debuff spell (Weakness, Drain skill) must be cheap or strong enough to beat spending the same magicka on damage.
3. **Better than spellmaking:** a base spell does more than a spellmade one of the same cost, or does something spellmaking can't. Known exceptions are listed in §10.
4. **No spell is pointless:** no spell may be matched or beaten by another for the same or less magicka. The only exception is the Turn Undead quirk (§10).
5. **Useful at every level:** each family has a cheap entry step.
6. **When in doubt, lean toward a nerf** (Remmy, Phase 3). The exception is unsold NPC and creature damage spells, where a buff beats a nerf (§9).

## 4. Numbers

1. **Vanilla first.** Change only what is broken, useless or boring. Many vanilla effects are kept on purpose: the Invisibility family and Paralyze (at higher costs, §15), the mind spells, Sanctuary magnitudes, Conjuration, Turn Undead, and the instant heals.
2. **Each family is a ladder with steady steps**: Burden 200/300/400, shields 10/40/80, Feather 50/200/300, skills 5/10/20. Tiny vanilla steps get spread out, and magnitudes can go far past vanilla.
3. **Costs grow faster than strength** at the top (skills 5/10/20 for 20/40/80 magicka).
4. **Round numbers:** costs are multiples of 5, and costs under 5 stay as they are. Magnitudes go in clean steps. Deliberate exceptions: Bound items 6, Hearth Heal 13, Calm 23, Variable Resist Corprus 39 (all vanilla).
5. **Cheap entry spells exist** (cost 3-5).
6. **No immunities:** resistances cap at 95%.
7. **Loans cost more than they give:** Fortify Health, Magicka and Fatigue are taken back when they end (Powerwell: 60 magicka for +50).
8. **Gold price = cost × 20** (vanilla × 10), before haggling (§15).

## 5. Durations

1. VARI categories: Pre-adventure 600 s, Adventure 300 s, Combat 60 s, Utility 5 s, Regeneration 100 s.
2. **Buffs: 300 s** (Fortify, resists, Feather, Light, Night-Eye, Water Walking, Swift Swim).
3. **Harm on enemies: 30-60 s** (Burden 30, Weakness 60, Drains 30-60). Shields and Reflect: 60 s and 30 s.
4. **Restoration is instant** unless healing over time is the spell's gimmick (Regenerate 1 or 3 HP/s for 300 s).
5. Per-spell exceptions where they make sense: Levitate 5/10/30 s, Wild Levitate 60 s, Cold Aura 180 s, Charm 5 s, the wards 30 s, Detect 5 s.

## 6. Personality

1. **No two spells do the same thing.** Vanilla twins (two sold spells that were exact copies under different names) become **creative variants (~)**. That means not just a stronger copy, a random magnitude or a Touch/Ranged copy (Remmy, 2026-12-19):
   - Ulms's Juicedaw's Feather: Feather 150 + Jump 10 for 300 s, cost 35.
   - Hide: Invisibility 30 s + Chameleon 10 for 60 s, cost 40.
   - Demoralize Beast and Rally Beast: area 10, costs 6 and 3.
   - Energy Leech: Absorb Fatigue 5-10 + Absorb Magicka 1 for 30 s, cost 75.
2. **Don't combine effects that work against each other** (Jump + Slow Fall, Water Walking + Water Breathing).
3. **Damage personalities** apply to every damage effect, in any school:
   - **Fire:** the vanilla hit, plus a second effect of 20% of it over 5 s (at least 1 per second).
   - **Frost:** the vanilla hit, plus 10% of it over 3 s.
   - **Shock:** same damage, with the cost rounded *down* to a multiple of 5.
   - **Damage Health, Fatigue and Magicka:** instant.
   - **Poison:** 1-3 per second for a long time (30-300 s). This gives antidotes and cure spells a reason to exist.
4. **Variants (~)** are "oh, and you can also have this", not steps:
   - random ranges (Variable, Wild: the gamble),
   - wards (-guard: 95% for 30 s),
   - long and weak (Assured: 5 for 600 s, cost 25),
   - combos (Shadow Weave, Cold Aura, Veloth's Grace, Father's Hand),
   - the twins above.
5. **Touch vs Ranged:** a ranged spell isn't automatically an upgrade over a touch one, nor the reverse. They can share a tier.
6. Gimmick spells stay small. Black Hand deals Damage Health 1 and Poison 1-2 for 10 s.

## 7. Decided values by school

Full values are in the spell files. These are the rules behind them.

**Alteration**
- Feather: 50/200/300 for 300 s at costs 5/35/50.
- Burden: three lines, all 30 s, each rising by 100 per step. Burden runs 200/300/400 (Touch 500/600), Weary 300-500 plus Damage Fatigue 5/10/15, and Burden of Sin 300-500 with an area.
- Shield: seven steps, 10 to 60 for 60 s. Elemental shields: 10/40/80 for 60 s at 5/30/85, plus Cold Aura (Frost Shield 5 for 180 s, cost 20).
- Levitate: 10 for 5 s (cost 10), 20 for 10 s (25), 30 for 30 s (60); Wild Levitate 50 for 60 s (100). Short hops sit near the formula, and long flight is discounted.
- Jump 20 and Slow Fall 100, both 300 s at 10. Tinur's Hoptoad is Jump only.
- Water Breathing 60/300 s at 5/10; Water Walking 300 s at 10; Swift Swim 40/80 at 10/15.
- Locks: Fenrick's Doorjam Lock 20 (5); Open 50 Touch (25), 75 Target (45); Wild Open 35-100 (30).

**Restoration**
- Instant heals: vanilla with the minimum raised by 50%, at vanilla costs. All are Heal I, and Hearth Heal is Heal II. A bigger I-V ladder was tried and **reverted**: about 70 NPCs cast these heals, so enemy healers would restore hundreds of HP.
- Hearth Heal is a starting spell: **don't touch**.
- Regenerate: 1 or 3 HP/s for 300 s, at 40 and 90. Veloth's Grace stays vanilla.
- Fortify attributes: Fort I = 10 for 25, Fort II = 20 for 50, both 300 s. Speed is 40/80 at the same costs. Divine Aid gives 5 each for 10. Turn of the Wheel is vanilla, at 20 for 60 s.
- Fortify skills: 5/10/20 for 20/40/80, 300 s. Assured is 5 for 600 s at 25.
- Resist Fire, Frost and Shock: 20/50/75% for 300 s, at 40/90/155. Variable is 25-50% for 30 s at 50. Wards are 95% for 30 s at 140.
- Resist poison and disease: VARI ladders, 600 s, capped at 95%. Cures are instant, and the vanilla twins get a second effect (a Resist).
- Restore attributes: 50 instantly, cost 5.

**Illusion**
- Kept vanilla: all Calm/Frenzy/Demoralize/Rally (only the twins changed), and the effects of the Invisibility family and Paralyze.
- Invisibility costs double: 20/60 for 10/30 s, Hide 80; Concealment (90 s) is 120, because 180 was almost uncastable. Paralyze costs 5 magicka per second: 25 for 5 s, 75 for 15 s. Silence: 10 s for 25, 30 s for 50.
- Sanctuary: fixed 20 for 60 s at 25; the random ones at 10 (1-20) and 20 (5-40, 30 s); Shadow Weave 35.
- Chameleon: vanilla magnitudes for 30/40/60 s, at costs 10/15/90.
- Light and Night-Eye: 20 for 300 s (Light on Self).
- Charm: 5 s, with the most magnitude the vanilla formula gives at cost 20/30.
- Blind: a 30 s ladder.
- Sound: every spell is Ranged with an area and has two Sound effects that add up: a weak, random one for 30 s (5-15, 10-30, 20-60) and a strong one for 5 s (20, 40, 80), "a loving reminder of the useless durations of the vanilla versions" (Remmy). Noise has area 10 (5/20/30 magicka), Earwig area 20 (10/25/40). Wild Earwig is the gamble (5-60 and 20-80, for 30).

**Destruction**
- Fire, Frost, Shock and Poison follow §6.3.
- Weakness: 50% for 60 s at 35, plus a cheap first step of 25% at 25. Weakness to Common Disease: 90% for 300 s at 10.
- Drain skills: 25 for 60 s at 20. Drain attributes: 10 for 40, but Strength Leech keeps vanilla 20. Drain Health 10, Fatigue in steps of 100, Magicka in steps of 20.
- Damage attributes: 5 until cured, cost 5. Damage Fatigue in steps of 50; Damage Magicka 20.

**Conjuration**
- Vanilla, with costs rounded to 5. Bound items keep cost 6. Summons last 60 s.
- Command Creature and Command Humanoid now reach level 10: Creature 60 s at 40, Humanoid 60 s at 120, Commanding Touch 30 s at 60.

**Mysticism**
- Vanilla, with costs rounded to 5, except:
  - Reflect and Spell Absorption: one magnitude ladder each, 30 s.
  - Absorb attributes: 10 for 30 s, at 40 Touch and 55 ranged.
  - Absorb Health (hard nerf): 10 and 35.
  - Dispel: 50 for 5, 100 for 10.
  - Detect: 150 for 5 s (Detect Key 50/150 at 5/10).
  - Mark and Recall cost 20; the Interventions cost 10.

## 8. Names and tables

1. **Pattern:** Effect, step, range tag, short lore name, for example "Fire II (RA) Greater Fireball" or "Heal II Hearth". "Fort" stands for Fortify.
2. **Name limits:** at most 31 characters, Windows-1252 only. If a name is too long, shorten the lore word, never the tag.
3. **Tiers are cost levels.** Spells of the same cost share a tier (I, II, III…), ordered by magicka. A Touch or Ranged copy shares the tier of the spell it copies. The instant heals are tiered by hand.
4. **Variants** get **~** instead of a numeral ("Resist Fire ~ Variable"). OpenMW sorts spell names alphabetically, ignoring case, and "~" sorts after every letter, so variants appear after the ladder in game.
5. **Curses** (vanilla name contains "Curse") that only NPCs cast get **(!)** after the step and tag.
6. **Range tags** go right after the step: (T) Touch, (R) Ranged, plus A for area, as (TA) or (RA). Every Destruction spell has one. Elsewhere, only spells that exist in both Touch and Ranged forms get one.
7. **Lore protection:** a proper noun in the vanilla name (Veloth, Balyna, Vivec, St. Olms…) stays in the new name. Other words may go.
8. **Table columns:**
   - *New name*, *Vanilla name*, *ID* (the spell's record ID; the build matches rows to records by it), *Skill band*.
   - *Vanilla (magicka)*: the vanilla effects, with the vanilla cost in brackets. The build checks this column against the master files. *ESC*: the new effects, which go into the plugin. *Magicka*: the hand-set cost, which goes into the plugin.
   - *80% at skill*, *Casts (35 / 150)*: casts per full pool at both ends of the reference range. *Gold*, *Role*. Skill band, 80% at skill, Casts and Gold follow from the cost; the build warns when they are out of date.
   - The creature table: *Spell*, *ID*, *Vanilla (magicka)*, *ESC*, *Magicka*, *Why*. Its spells keep the vanilla name. The NPC table has the same columns as the school files.
   - **Effect text** in the ESC and Vanilla columns: `Name magnitude[-max] [duration s] [area N] Self|Touch|Target`, several effects joined by `<br>`. No duration means instant; effects without a magnitude in game (summons, Mark, cures) may show none or 1.
   - The word "tier" means only the Roman step in a name.
9. **Table order:** grouped by effect. Each ladder comes first, cheapest first within a tier, then its variants. Tables without a ladder are sorted by cost.

## 9. NPCs and creatures

1. NPCs keep the spells they had in vanilla, plus a few extra (§1.5), and cast the ESC versions.
2. **NPC spells nobody sells** (Remmy, 2026-12-20): only the harmful combat ones are changed: Fire, Frost, Shock, Poison; Damage, Drain and Absorb of Health, Fatigue and Magicka; Paralyze, Silence, Blind, Sound, Burden, Disintegrate; Weakness to an element, Magicka or Poison. They are treated like sold spells: a tier borrowed from the sold ladder, a new name, and the cost rounded down to a multiple of 5 (under 5 stays). Damage effects use the personalities of §6.3; other effects stay vanilla, except Sound. Drains and damage of attributes and skills stay vanilla ("overreaching").
   **Creature spells:** only their damage effects change, and they keep their vanilla name. Self-cast damage is left alone.
3. **They are never weaker per magicka than the sold spells.** For a Touch spell, the floor is Fire/Frost/Shock 4.5, Poison 6 (total), Fatigue 5, Health 3 and Magicka 1.33 damage per magicka. Divide by 1.5 for Target, and by (1 + area/20) for area. A spell more than 10% below the floor has its magnitudes raised, at most ×3. Claude fitted these rates on a handful of sold spells.

## 10. Known exceptions and open questions

**Kept on purpose**
- **Turn Undead:** Blessed Touch (100 for 30 s, cost 5) beats Turn Undead I (50 for 10 s) and Holy Touch (10 for 60 s) at the same cost, as in vanilla. Claude offered to make it a ladder; no answer yet.
- **Spellmaking is cheaper** for Remmy's deliberate nerfs: Absorb Health and the Drains. It is also cheaper for the cost-5 attribute spells, where spellmaking costs about 2, because anything under 5 would be nearly free.
- **The Beast spells** keep vanilla magnitude 5, which barely moves a creature. Raising it is offered, not decided.

**Open**
- Should random (~) spells cost less than the ladder step they gamble against?
- Long names may be cut off in the spell window. Check in game.
- **Blessed Touch always succeeds** (the vanilla flag, kept by the build) while §2.2 says spells must be able to fail. The build keeps every vanilla "always succeeds" flag; for a sold spell this is the only one. Remove it?
- Does Fenrick's Doorjam stop NPCs in OpenMW? Untested.
- Magic Rebalance and Fixes 1.4.1 edits the same spells. Compatible or an alternative? Undecided.

## 11. Workflow

1. **Git only** (Remmy, 2026-12-19): everything is edited through this repository, by branch and pull request. ESP files are never handed over in chat; Remmy downloads them from GitHub. **No new ESP until Remmy asks.**
2. **Exception: the spell tables** stay in the private project folder and are edited there, by hand (§12). The build reads them.
3. Design happens in the .md files first. Remmy reads them before any ESP, even months later, so they must stay clean and self-explanatory.
4. Claude drafts and fills gaps, and Remmy corrects at the end. Lean vanilla first, because Claude tended to redesign too much early on.
5. Remmy is the primary tester and tests in game. If he reports no problems, a test is recorded as "passed (user, no evidence)".
6. Repo rules: branches and PRs only, never push to main, never merge your own PR ([AGENTS.md](../AGENTS.md)).

## 12. Files and build

**In this repository**

| Path | What |
|---|---|
| `docs/INTENT.md` | Remmy's intent and whys (sibling of this file) |
| `docs/DESIGN.md` | This file |
| `docs/DECISIONS.md` | Project decisions, with their whys and the rejected alternatives |
| `ESC.json` | The plugin's source, in tes3conv JSON. Generated by `tools/sync_spells.py`; don't edit by hand |
| `ESC - Every Spell Counts.ESP` | The plugin, built from `ESC.json` by `tools/build_esc.py` and committed so it can be downloaded as-is |
| `ESC - Every Spell Counts.omwscripts`, `scripts/ESC/` | The NPC spell script (§1.5) |

**In the private project folder** (`/mnt/project-files/esc/`, because it holds Bethesda data)

| Path | What |
|---|---|
| `spells/design-<school>.md` | The six schools: every sold spell, vanilla vs ESC. **The source of every sold spell's name, effects and cost** |
| `spells/design-npc-spells.md`, `spells/design-creature-spells.md` | Unsold NPC combat spells, and creature spells (damage only) |
| `spells/economy.md` | Game settings and effect base costs (§15), with the reasons. The build reads its two tables |
| `reference/` | Vanilla tables: all 924 vanilla spells with sellers and casters, and the inputs for the NPC and creature files |
| `tools/` | The generators that drafted the tables, with a spells-only extract of the three ESMs |

**How to change a spell:** edit its row in the spell table (the ESC and Magicka cells, and the New name), then rebuild the plugin:

```sh
python3 tools/sync_spells.py --design /mnt/project-files/esc/spells Morrowind.esm Tribunal.esm Bloodmoon.esm
python3 tools/check_rules.py
python3 tools/build_esc.py
```

`sync_spells.py` stops with an error if a row's ID is unknown, an effect can't be read, or the Vanilla column (or a vanilla value in `economy.md`) no longer matches the master files, and warns when the derived columns are out of date. The old generators (`tools/design_<school>.py`, `rebuild.sh` in the project folder) rewrite the tables from scratch, so **running them would erase hand edits**; they are kept for reference only.

**What the plugin holds:** every spell in the tables, with its ESC name, effects and cost, auto-calc off; two game settings; and three magic effects (whole vanilla records with a new base cost). Spells not in the tables are not in the plugin (decision 8 in DECISIONS.md). Abilities, powers, diseases and blights are not in the plugin.

## 13. Repository

`chocotrastico-ops/ESC-Every-Spell-Counts-OpenMW` (renamed by Remmy on 2026-12-19 from `Vanilla-Spells-Re-Implemented-Morrowind`; GitHub redirects old links). It is public, so Bethesda data beyond the plugin's own records (the vanilla tables and ESM extracts) stays in the private project folder (§12).

## 14. History

- **2026-12-17:** the origin audit of vanilla spells for sale, the auto-calc decision and the NPC spell script (PR 1).
- **2026-12-18:** Phase 2, design by school: Alteration, Restoration, Illusion, Destruction.
- **2026-12-19:** Conjuration and Mysticism.
- **2026-12-19:** Phase 3 refinement (pointless spells removed, the naming scheme, the NPC and creature damage files) and the stress test (heal revert, Levitate, starting spells, twins as variants).
- **2026-12-19:** renamed from VSRI to ESC - Every Spell Counts.
- **2026-12-19:** moved into the repository (git-only workflow), spell ID column added to the tables, first plugin built ("ESC - Every Spell Counts.ESP"). The NPC spell data was re-baked in the engine's load order (PR 1 had it in alphabetical order).

- **2026-12-21:** economy (§15), Sound rebuilt, Silence, Paralyze and Invisibility made dearer, NPC-only combat spells redesigned, unchanged spells returned to vanilla.

The review logs and the early magicka framework were folded into this file and deleted.

## 15. Economy and spellmaking (2026-12-21)

The goal is progression (INTENT §12): strong spells stay strong, but the player has to earn them. No scripts.

1. **Prices follow magicka.** The game has no gold price per spell: the shop price is magicka cost × `fSpellValueMult`, then haggling. ESC sets it to **20** (vanilla 10). So "expensive" always also means "needs more skill". Every spell doubles, damage spells and Restore Fatigue included, because an exception would need a script.
2. **Spellmaking** costs magicka × `fSpellMakingValueMult`: **10** (vanilla 7).
3. **Strong effects** are those that decide a fight or a dungeon (VARI's top group), judged by their cheapest sold spell: Paralyze, Silence, Command, Sanctuary, Invisibility, Reflect, Spell Absorption, Absorb Health.
4. **The gate:** their cheapest sold spell should cost at least 25 magicka (500 gold). Accepted exceptions: Brevusa's (Invisibility 10 s, 20), Sotha's Grace and Father's Hand (random Sanctuary, 10 and 20) and Righteousness (Absorb Health 10, cost 10). It is done with costs, never by taking spells off merchants: editing their NPC records would conflict with other mods.
5. **Effect base costs** stop homemade copies from undercutting the shop:

   | Effect | Vanilla | ESC | Why |
   |---|---|---|---|
   | Paralyze | 40 | 80 | A homemade 5 s Paralyze cost 13 magicka, against 25 in the shop; now 26 |
   | Absorb Health | 8 | 24 | "Above all" (Remmy): the strongest one to make at home |
   | Invisibility | 20 | 40 | Doubles together with the sold spells |

6. **Side effects of a base cost:** new enchantments with these effects cost more. About 30 existing vanilla items with auto-calculated enchantments keep their number of uses but take 2-3 times longer to recharge. "Life Force" (14 Dagoth creatures) is in the plugin only to pin its vanilla cost of 315, so they can still cast it with their 340 magicka. A magic effect record is replaced whole, so another mod that edits the same three effects conflicts, and the last one loaded wins.
