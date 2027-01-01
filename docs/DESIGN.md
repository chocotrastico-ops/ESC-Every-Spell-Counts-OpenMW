# ESC - Every Spell Counts: design

**Sibling document:** [INTENT.md](INTENT.md) holds Remmy's intent: what he wants and why, in his own words. This document holds the *how*: every rule, number and naming convention that turns that intent into spells. **Authority:** the intent document carries slightly more authority than this one: "the rules serve the cause, not the other way around" (Remmy, 2026-12-19). If the two disagree, lean toward the intent, and raise the conflict with Remmy instead of settling it silently.

This is the single source of truth for ESC's design (updated 2026-12-29 for 0.26.1: decision 41). It holds rules, not copies of the values: those are in [SPELLS.md](SPELLS.md) and [SCROLLS.md](SCROLLS.md), made from the plugin, and in the spell tables (§12). Project decisions and their whys are in [DECISIONS.md](DECISIONS.md). Where a point is Claude's reading rather than Remmy's decision, it says so.

ESC is a Morrowind mod for OpenMW. Every vanilla spell is reworked so that it is usable, useful and has a personality of its own, and so that a base spell is a real alternative to spellmaking. VARI (Vanilla Alchemy Re-Implemented) is its foundation.

---

## 1. Scope

1. **In scope:** every Spell record of type "spell" in Morrowind, Tribunal and Bloodmoon. That covers the 452 spells for sale, 77 of them ESC's own (including what the 3 auto-calc vendors pick at runtime) and the NPC-only and creature-only spells, but for those only part of them (§9).
   Also the creatures that can't cast their own spell, had none, or got a set of their own (§9.5, §9.12), two game settings (§15), the antidotes (§15.7), and the 134 scrolls (§16).
2. **Out of scope for now:** enchanted items other than scrolls, potions other than the antidotes (§15.7), powers, abilities, diseases, and an MWSE version.
3. **Platform:** OpenMW 0.51+ is the official target. MWSE is secondary. If it doesn't work in OpenMW, the project is cancelled.
4. **Auto-calc is off** on every spell ESC changes, so costs are set by hand. Spells ESC doesn't change aren't in the plugin and stay pure vanilla (decision 8). Spellmaking works as in vanilla, but costs more gold, and three effects cost more magicka (§15).
5. **NPC spell script** (merged in PR 1): turning auto-calc off strips auto-calc NPCs of their spells (engine C++). A global Lua script re-runs vanilla's picking rules with the vanilla costs and the engine's load order baked in, so NPCs who sell spells know every spell they know in vanilla, in ESC's version. Enemies get their spells from ESC's own table (§9.8). The engine still hands out the unchanged spells itself. That gave about 500 enemies 11 extra ones each, so the script takes them away again (decision 30). It also covers the 3 auto-calc spell vendors (Crito Olcinius, Laurina Maria, Bronrod the Roarer). The same script hands out Bandit's Cure (§9.4), and gives 30 spell merchants the spells of a fixed list (§9.13).

## 2. Engine facts and premises

1. **Cast chance** = (2 × skill − cost + Willpower/5 + Luck/10) × (0.75 + 0.5 × fatigue ratio), which is ×1.25 at full fatigue. Source: UESP, verified in game by Remmy on 2026-12-18. Magnitude and duration don't affect it, so **cost is the skill gate**. (Claude once misread the source and claimed otherwise. That was wrong.)
2. **Spells must be able to fail.** No "always succeeds" flag; the build removes it from spells for sale.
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
8. **Starting spells** (OpenMW `autocalcspell.cpp`): a new character gets every "PC start" spell whose hand cost is at most their base Intelligence and whose chance, 2 × skill − cost + Wil/5 + Luck/10 (no fatigue factor), is at least fAutoPCSpellChance = 50. The picks match vanilla except at the margin: Feet of Notorgo needs about one more skill point. Sanctuary costs 10 instead of vanilla's 15 (decision 40), so a few more Illusion characters start with it. Exhausting Touch is off the list: at vanilla's 75 magicka no new character could get it, but at 20 almost every Destruction character would start with a spell that knocks people out.
9. **Jump height grows as encumbrance drops** (OpenMW `npc.cpp`), so Feather and Jump help each other.
10. **Fear and anger are switches** (OpenMW `aicombataction.cpp`, seen in the engine). A foe can only flee when its Flee reaches 100, and only if fleeing then beats its best attack. A person attacks when Fight, distance and dislike add up to 100. Most people start at Flee 30 and Fight 30, undead at Flee 0 or 20. Below the line nothing happens at all, so the magnitude decides *whom* the spell works on, and duration and cost decide how strong it is.
11. **An overloaded actor can't move at all** (engine). Burden is a pin, not a slow.
12. **Weakness is subtracted from resistance** (OpenMW `spellresistance.cpp`): damage × (1 − resistance% + weakness%), fixed at the moment the harm lands. So Weakness 200% means three times the damage, and it beats a resistance. Seen in the engine: Poison took 14 health, 42 after Dire Weakness to Poison, and 28 when the target also had Resist Poison 90%.
13. **Poisoned enemies cure themselves first** (OpenMW `spellpriority.cpp`, seen in the engine): an enemy that knows a cure tries it before it attacks, about every 2 s, also when it can't reach you. It never cures a friend.
14. **A dead caster's spells end** (OpenMW `actors.cpp`, seen in the engine): about 2 s after its death, everything lasting that it cast on others is gone. Damage to attributes stays.
15. **A random strength is only random once** if the effect has no duration (seen in the engine). With 1 s or more, OpenMW rolls again on every frame, so you nearly always get the middle: 10-50 for 1 s did 27 to 36, and 1-3 per second about 1.5. Without a duration, 10-50 did 14 to 48. So damage that should gamble is written as `0s` in the tables, and damage per second is a fixed number where it matters. Drain effects roll once either way. Many of ESC's older ranges still have vanilla's 1 s. A table without a duration means 1 s, so a one-time roll of another mod must be written as `0s`, or it is lost (it was, in 31 patch spells, until 0.14.0).
16. **What an enemy casts first** (OpenMW `spellpriority.cpp`): strength × duration × base cost, × 5 at range or 3 by touch, × the chance to cast it. Neither the magicka nor a good combination counts. So a long effect goes first, however weak it is. Disease weaknesses, Levitate, Rally and most other buffs count as nothing and are never cast. **Your resistance counts:** each harmful effect loses value by the resistance you have to it, elemental shields included, and gains by a weakness. At 100% it counts as nothing. Reflect, Spell Absorption and the resistance that Willpower gives are ignored. Enemies never cast Resist, Reflect or Spell Absorption spells in a fight.
17. **Below 0 fatigue you are knocked out** until you are above 0 again. Drain Fatigue can take you there; Damage Fatigue stops at 0 with OpenMW's normal settings, so it never knocks anyone out (both seen in the engine). Half of all people have 219 fatigue or less.
18. **Any Slow Fall cancels fall damage.** The strength only sets how fast you fall.
19. **An elemental shield hurts whoever hits you** (OpenMW `combat.cpp`): its strength × `fElementalShieldMult`, less what the attacker resists and saves with Destruction, Willpower and Luck. It also gives resistance to its element.
20. **Different spells of the same effect add up,** the same spell twice doesn't. **But Reflect and Spell Absorption roll one by one:** 10% and 13% stop 21.7% of the spells, not 23%.
21. **Armor never removes more than 75% of a hit,** so each further point of a Barrier helps less, and against weak hits a well-armored fighter gets nothing from it.
22. **A drain of an attribute makes a creature's fatigue and magicka follow its attributes again** (seen in the engine). The record of a strong creature often has much more than its attributes give, and the old value doesn't come back: an Ogrim went from 1000 to 260 fatigue, a Golden Saint from 755 to 60 magicka. So these drains can do far more to a creature than they say. People don't have this problem.
23. **The order of effects counts** (seen in the engine). A weakness that comes first raises the damage below it in the same cast; one that comes last doesn't. A spell can hold more than the 8 effects of the game's own editor: 10 worked.
24. **Use UESP formulas** (and the Russian guide) for vanilla mechanics. Read the engine source only for what the wiki doesn't cover.

## 3. How a spell is judged

1. **Level-1 fairness test:** "at level 1 with 40 in the school, is it fair that I can do this?" At skill 40, cast chance is about 80% at cost 28 or less, 50% at 52, and 20% at 75.
2. **"Why not cast damage twice?" test:** a support or debuff spell (Weakness, Drain skill) must be cheap or strong enough to beat spending the same magicka on damage.
3. **Better than spellmaking:** a base spell does more than a spellmade one of the same cost, or does something spellmaking can't. The build stops if a spell for sale costs over 1 magicka more than its homemade version. Exceptions go in `tools/balance_checks.py`, with a reason; there is one, Healing Word, whose numbers are vanilla's.
4. **No worse copies:** no spell for sale may be a worse copy of another (same effects, no better number, not cheaper). The build checks this.
   **But a spell doesn't have to be useful.** Every spell has a purpose, and "sometimes, a spell's very point is its uselessness" (Remmy). A quirky spell stays quirky, and cheap, so that nobody wastes magicka on it: Weakness to Common Disease, Fleabite, Doze, Crying Eye, Wild Flay Spirit.
5. **Useful at every level:** each family has a cheap entry step. Warriors and knights should have something to cast too (Remmy, 2026-12-27).
6. **What is protection worth?** The measure since decision 37 is healing: ESC's instant heals give 4 to 5 health per magicka. A Barrier, a Blind or a Burden is fairly priced if it saves about that much in one fight. Protection never costs more than the cure for the same thing.
7. **When in doubt, lean toward a nerf** (Remmy, Phase 3). Spells that only enemies cast follow the same rules as the others (§9.3).

## 4. Numbers

1. **Vanilla first.** Change only what is broken, useless or boring. Many vanilla effects are kept on purpose: the Invisibility family, Calm, Conjuration, and the instant heals.
2. **Each family is a ladder with steady steps**: Burden 200/300/400, elemental shields 10/20/30, Feather 50/200/300, skills 5/10/20. Tiny vanilla steps get spread out, and magnitudes can go far past vanilla.
3. **Costs grow faster than strength** at the top (skills 5/10/20 for 20/40/80 magicka).
4. **Costs come from vanilla's** (Remmy, 2026-12-26; decision 27). C is the vanilla cost:
   - **C is 5 or less:** no change.
   - **C is 6 to 30:** the nearest multiple of 5.
   - **C is above 30:** take off 5, and 5 more for every full 50 magicka, then round down to a multiple of 5. So 45 becomes 40, 84 becomes 70 and 165 becomes 145.
   - *Why (Remmy):* a ready-made spell should be more attractive than a homemade one, and the lower cost is "universal outside of" the exceptions.
   - **Damage for sale has its own costs** since decision 40, by tier (§6.3). The formula still holds for the damage spells that nobody sells, and for the patches.
   - **It doesn't apply to** spells that ESC redesigned, costs that Remmy set, the two Paralyze spells for sale (§7), and the four Absorb Health spells for sale, which cost 125 on purpose (§15.5). Since decision 32 it does apply to Invisibility, Sanctuary, Blind and Silence, to the Paralyze spells of enemies, but not to Hide (40, or nobody would buy Invisibility), Sound, Demoralize and Frenzy. Since decision 37 Blind has costs of its own again. Spells that do only poison skip the discount: the nearest multiple of 5.
   - **Decision 37 set the costs by hand** for shields, Barriers, Burden, Sound, Weakness, resistances, Reflect, Spell Absorption and the spells that take fatigue or magicka, by what they are worth (§3.6).
   - **Kept at vanilla's odd cost:** Hearth Heal 13, Calm 23, Variable Resist Corprus 39.
   - *Known bump:* 31 to 34 become 25, less than the 30 of 28 to 30.
   - Magnitudes go in clean steps.
5. **Cheap entry spells exist** (cost 2-5).
   - **When is a failing spell a problem?** (Remmy, 2026-12-26; decision 32) "Only if it was intentional for those NPCs to cast those spells and they can no longer do so because of ESC." People who already failed a spell in vanilla stay as Bethesda made them.
6. **No immunities from one spell:** a resistance caps at 95%. Resist Paralysis is the exception (100%, decision 48), because 95% already stopped practically every paralysis. Together they may add up: the three steps give 90% for an element, 45% for magicka and 125% for poison (Remmy, decision 37). *Known:* with a Barrier on top you are immune to an element for a minute, and a Dark Elf needs less. Only a script could stop that.
7. **Loans must be safe to take:** Fortify Health, Magicka and Fatigue are taken back when they end. So the health loans are small and long (300 s, time to heal), and Powerwell costs less than it lends (25 for 50).
8. **Gold price = cost × 40** (vanilla × 10), before haggling (§15).

## 5. Durations

1. VARI categories, for spells and scrolls: Pre-adventure 600 s, Adventure 300 s, Combat 60 s, Utility 5 s, Regeneration 100 s.
2. **Buffs: 300 s** (Fortify, resists, Feather, Light, Night-Eye, Water Walking, Swift Swim).
3. **Harm on enemies: 30-60 s** (Weakness 30, Drains 60). Harm that takes a foe out of the fight is short: Burden 10-15 s, Drain Fatigue 10 s, fear and Frenzy 10 s. Curses, Wraths and Life Force, which only enemies cast, last a whole fight: 300 s (§9.7, §9.9). Shields: 60 s. Reflect and Spell Absorption: 300 s (Remmy: "keep 300sg").
4. **Restoring health, magicka or fatigue is instant**, for spells and scrolls. *Why (Remmy):* "that way, they would objectively be better than potions" (VARI's take 4 s). Only regeneration is slow on purpose: the Regenerate spells (1 or 3 HP/s for 300 s), Stamina, Tireless and Endless March (fatigue, 300 s), the regeneration scrolls (100 s) and the extra Fatigue on Rally.
5. Per-spell exceptions where they make sense: Levitate 5 s, Wild Levitate 60 s, Tinur's Hoptoad 5 s, Cold Aura 180 s, Charm 5 s, the wards 5 s, Detect 5 s.

## 6. Personality

1. **No two spells do the same thing.** Vanilla twins (two sold spells that were exact copies under different names) become **creative variants**. That means not just a stronger copy, a random magnitude or a Touch/Ranged copy (Remmy, 2026-12-19):
   - Ulms's Juicedaw's Feather: Feather plus Jump.
   - Hide: Invisibility plus a longer, weak Chameleon.
   - Demoralize Beast and Rally Beast: an area.
   - Energy Leech: Absorb Fatigue plus Absorb Magicka.
2. **Don't combine effects that work against each other** (Jump + Slow Fall, Water Walking + Water Breathing).
3. **Damage for sale: six tiers** (Remmy, 2026-12-28 and 29; decision 40). 97 spells in five ladders: fire, frost, shock, poison, Damage Health.

   | Kind | Words in the name | Reach | Tiers |
   |---|---|---|---|
   | Touch | Bite | touch | 1-6 |
   | Single target | Bolt | ranged, area 1: "the smallest possible area of effect" (Remmy) | 1-6 |
   | Area | Ball; Toxic Cloud for poison | ranged, 20 ft at tier 3 and 5 ft more per tier (Dire Toxic Cloud: 30) | 3-6; poison 3 and 5; Damage Health none |
   | Gimmick | names of their own | touch for the fists and Black Hands, else single target | 2, 3 and 5; poison 2, 4 and 6 |
   | Blast | Blast | ranged, 10 ft at tier 4, 15 ft at tier 6 | 4 and 6, fire, frost and shock |

   - **The word for the tier:** Minor, Lesser, none, Greater, Dire, Daedric. *Why:* vanilla's names don't say what a spell does, and Remmy allowed new ones.
   - **Instant** (`0s`, one real roll, §2.15), "unless a spell's specific gimmick is damage-over-time" (Remmy). The burn and the chill of the table below come on top, except for gimmicks and Blasts.
   - **One pattern** from tier 3 on (Claude): touch is steady, its lowest hit is half of the highest. Bolts are wilder: a fifth, shock a sixth. Balls are the wildest: an eighth. *You pay for the area:* a ball does about a quarter less than the bolt of its tier for about the same magicka.
   - **Magicka** by tier (Claude): about 5, 10, 25, 40, 70 and 95. Shock is a little dearer, as in vanilla. No spell costs more than a homemade one (§3.3).
   - **Gimmicks** (Remmy: "based on *Skyrim* conventions"): fire comes with a weakness to fire for 5 s, frost takes fatigue, shock takes magicka. At tier 5 they do more: a stronger weakness, Paralyze for 1 s, a weakness to shock for 3 s. The fists of tier 2 are half element, half true damage.
   - **Blasts** (Remmy): "a small, instantaneous explosion", half element and half health damage, instead of the storms, which have "no actual storm animation". At tier 6 also one effect for 2 or 3 s.
   - **Poison plus** (Remmy): Pyrolysis, Cryolysis and Electrolysis do an element and poison together for 30 s. Black Hand and Black Bolt mix poison and health damage.
   - **Enemies Explode** (Remmy): only fire, tier 6, a nod to *Oblivion*.
   - **Damage Health is "true damage"** (Remmy): almost nothing resists it, so it does a bit more than half of fire's damage for the same magicka, "costly", "functional", and never the main path.
   - *Known costs:* instant damage works against you too: up to 100 can land at once from an enemy's Flamebolt. "Fireball" is now a tier 3 spell, and vanilla's Fireball is called Minor Flamebolt. Tiers 5 and 6 kill nearly anybody in one cast.

   **All other damage** (Remmy, 2026-12-25 and 26; decision 27), so what nobody sells. Vanilla's damage is already well balanced, so ESC changes it only a little. Poison is the exception: a complete rework. A spell follows the **first** line that fits it:
   1. **Remmy's own design** keeps its numbers: Hand of Vivec, Vivec's Wrath, the creatures of §9.12, the curses, the Ash Vampires.
   2. **A gimmick** is kept and made clearer; the buffs give way.
   3. **Only poison, or only Absorb Health:** their own rules below.
   4. **Several kinds of damage** (fire, frost, shock, poison, health): vanilla's numbers, no burn, no chill. Where a spell needs it, the damage can go on for 2 s, 5-20% extra (Vivec's Wrath). A "potent poison", a poison next to another damage over time, is a gimmick instead.
   5. **Damage that already lasts 5 s or longer:** vanilla's numbers.
   6. **Everything else** gets the buff of its element:

   | Kind | Rule |
   |---|---|
   | **Fire** | vanilla's hit, plus a second effect: 20% of the lowest and of the highest number over 5 s, at least 1 per second |
   | **Frost** | the same with 10% over 3 s |
   | **Shock** | no second effect; the highest number goes up one step: 5, or 10 if the spell costs more than 30 in vanilla |
   | **Damage Health** | nothing |
   | **Absorb Health** | a nerf: vanilla's damage × 0.75 in steps of 5. The four for sale cost 125 magicka, those of enemies 15 to 30 (§15.5) |
   | **Damage Fatigue and Magicka** | instant |

   *Why (Remmy):* "making base spells more attractive than custom-created ones, while also increasing enemy difficulty". The burn and the chill also make mages change spells, because nobody casts a spell again while it still works (§9.6).
   Scrolls keep the numbers of §16.
   **Poison** (Remmy): slow and long, so that antidotes and cures have a purpose, and a threat that you prepare for (INTENT §17). From vanilla: *total* = average damage × duration; *tier* by vanilla's cost, up to 30 is 1, up to 50 is 2, above that 3; KP = total × tier.

   | | Lowest per second (at least 1) | Highest per second | Seconds: the nearest of |
   |---|---|---|---|
   | Touch | tier − 1 | tier, from tier 3 on tier + 1 | KP × 1.5: 30, 45, 60, 90, 120, 150, 300 |
   | Ranged, area below 20 | tier − 2 | tier, from tier 3 on tier − 1 | KP: 25, 30, 45, 60, 75, 90, 120, 150 |
   | Ranged, area 20 or more | 1 | tier | KP: the same; with an area above 20 it is 15, 20, 30, 45, 60, 90, 120, 150 |

   **Only the two Toxic Clouds have an area** (Remmy, decision 39): the other poisons hit one target, because they "end up poisoning fellow bandits". Traps keep the 1 ft of every trap. Spells that mix poison with other damage, such as True Destruction, count by their own theme.
   Touch is strong, because the caster takes a risk; a big cloud is spread thin. On a tie, the shorter time. The two weakest cost 5 (Remmy's price). The poisons for sale follow the same idea in six tiers.
4. **Variants** are "oh, and you can also have this", not steps:
   - random ranges (Variable, Wild: the gamble),
   - wards (-guard: 95% for 5 s; 7 magicka for an element, 3 for poison, 4 for all magic). *Why (Remmy):* "nobody use them", and now a ward has its own job: to stop one spell or to pass one trap. Resistance is checked when a spell lands (§2.12), so a ward also weakens the rest of a long poison. It doesn't help against lava, which is a script and not fire,
   - long and weak (Assured: 5 for 600 s, cost 25),
   - combos (Shadow Weave, Cold Aura, Father's Hand),
   - the twins above.
5. **Touch vs Ranged:** a ranged spell isn't automatically an upgrade over a touch one, nor the reverse. They can share a tier.
6. Gimmick spells of a low tier stay small.

## 7. Rules by school

Every value is in [SPELLS.md](SPELLS.md), which is made from the plugin. This section holds only the rules and reasons that a list of values can't show.

**Alteration**
- **Feather and Burden** go far past vanilla (Remmy).
- **Burden** pins the target (§2.11), so it is short: 10 s, or 15 s for the Crushing spells. In the engine, 300 pins about half of hostile people and 400 about 9 in 10. **Weary** pins less and also drains stamina. **Of Sin** hits an area. They cost 2 to 45 magicka since decision 37 (were 10 to 100): 10 s without hits saves a mage about 20 to 40 health, so a sure pin is worth 5 to 10, and the rest pays for your free hits.
- **Shield** is one ladder of seven steps with vanilla's armor, 5 to 60, for about half as much magicka: 2, 3, 10, 15, 20, 25, 30 (decision 37; the second one was 5 until decision 45). *Why (Remmy):* they should be cheap enough to cast in a fight, balanced as a resistance to physical damage, and the first two cheap for warriors and knights. *Known cost:* the Sixth Barrier is no longer a late reward.
- **Elemental shields** have three steps, 10, 20 and 30 for 60 s, for 2, 10 and 20 magicka, and do real damage: up to 5, 10 or 15 to whoever hits you, because ESC raises `fElementalShieldMult` from 0.1 to 0.5 (§15.8). *Why (Remmy):* "right now, they're just a worse version of the elemental resistance spells". So the resistances prepare you for a dungeon, and the shields are for whoever gets hit in a fight. Cold Aura is the long variant: 10 for 180 s.
- **Levitate** lasts 5 s (Remmy) and is a hop: 50, 100 or 220 for 20, 40 or 75 magicka (Remmy, decision 47), about 19, 30 and 55 m with Speed 40 and no load. The strength is added to your Speed, so a small one would hardly be felt in 5 s. **Wild Levitate** (50 for 60 s, 80 magicka) is for flying far: about 230 m. A homemade copy costs a little more in every case. *Known cost:* if the 5 s end high up, you fall. Telvanni towers need Wild Levitate, a scroll, a potion or several casts. Scrolls don't change.
- **Slowfall** is 5 for 300 s: you fall quickly, and land without harm (§2.18). At 100 you almost hovered (Remmy).
- **Jump is short and strong as a spell, long and weak as a scroll** (Remmy, decision 47): Tinur's Hoptoad is 20 for 5 s, its scroll 10 for 300 s. *Why:* 20 for 5 minutes was "a bit broken". Hoptoad is Jump only, and its landing hurts: in a test with little to carry, people went 10 to 14 m up and lost 16 to 29 health. With 40 most of them died.

**Restoration**
- **Instant heals:** vanilla, with the minimum raised by 50%, at vanilla costs. All are Heal I, and Hearth Heal is Heal II. A bigger ladder was tried and **reverted**: about 70 NPCs cast these heals, so enemy healers would restore hundreds of HP. So tiers 3 and 4, Greater Hearth Heal and Veloth's Mercy, are new spells that only their merchants know (decision 40). Two old heals for others, Great Heal Companion and Healing Word, are for sale now.
- **Restore Fatigue** has four tiers: five instant spells for 2 to 14 magicka, and three for 300 s: 1, 3 or 5 per second (Remmy's numbers and names). The heals for a few seconds are cheap: Catch Breath twice beats the next one, "working as intended" (Remmy).
- **Hearth Heal** is a starting spell: **don't touch**. Veloth's Grace and Turn of the Wheel keep their vanilla strength; Veloth's Grace gives its 20 health at once.
- **Fortify attributes and skills** are 300 s ladders. Speed gives more points at the same cost. Assured is the long, weak variant.
- **Fortify Health and Powerwell** are loans (§4.7).
- **Resist Fire, Frost and Shock** are 20, 30 and 40% for 300 s, for 3, 20 and 30 magicka. The big step after the first one is on purpose: the first tier of a family gives the most use for the least magicka (Remmy, decision 48). *Why (Remmy):* "if you add them all together, they total 90% (not 100%), with each spell lasting 5 minutes", so that "you might choose to cast one or two before entering a dungeon". With the older 20, 50 and 75%, two were enough to be immune.
- **Resist Magicka** is half as strong, 10, 15 and 20% (45% together), for 3, 15 and 25. *Why (Remmy):* "a way to indirectly boost magic damage". It works against Damage Health, Absorb Health, curses, drains, Silence, Blind, Sound and Burden.
- **Resist Poison** is 30, 40 and 55% (125% together) for 3, 4 and 10 magicka, for 600 s, and **Cure Poison** costs 3. *Why (Remmy):* it must "always be very good and inexpensive, as it functions as a preparation check". One alone protects less than before, two give 70 to 95%.
- **Resist Paralysis** is a preparation check, "much like poison" (Remmy, decision 48), for 300 s. Free Action is 50% for 3 magicka: anyone can afford it, and it stops about 7 of 10, because Willpower helps (`spellresistance.cpp`). Resist Paralysis is 100% for 40: a mage is immune, and enemies then pick another spell (`spellpriority.cpp` multiplies the value of Paralyze by what gets through).
- **Resist Common Disease and Blight** are preparation checks too: 3 to 10, and 3 to 20 magicka. Corprus is unchanged.
- **A cure with something extra is no worse than its parts** (decision 48): Panacea 60 (its three cures: 63), Balyna's Antidote 5 with Resist Poison 50 for 300 s, Vivec's Tears 55 with the 70% of Vivec's Mercy.
- **The Variable resistances** are quick gambles for 3 magicka (fire, frost and shock) or 4.
- **Resist poison and disease** follow VARI: 600 s. Cures are instant, and vanilla's twins get a second effect (a Resist).

**Illusion**
- **Kept vanilla:** Calm, and the effects of the Invisibility family. Their costs follow §4.4 again: 10, 30 and 80 (decision 32).
- **Paralyze** is long and expensive for the player, short for enemies (Remmy, decision 47): Paralysis 25 s by touch for 50 magicka, and Medusa's Gaze, "a true 'fight-ender' spell", 30 s for everyone in 50 ft for 150. Both follow vanilla's formula, the second one rounded up in your favor (by the formula it is 165). It never hits the caster, but it does hit friends. Enemies have versions of 6, 9 and 15 s (§9.8).
- **Mind spells** are switches (§2.10). Demoralize is 85, Frenzy 55, and Rally 85 to cancel fear, plus Fatigue. Remmy asked for "70-85% usefulness". In the engine, Demoralize scared 27 of 58 charging fighters, against 33 with a spell that can't get any stronger (82%), and Frenzy made 55 of 64 calm people attack (86%).
- **Sanctuary** is 10, 25 and, as the gamble, 5-25, for 60 s at 3, 10 and 5 magicka, and **Shadow Weave** costs 20 (Remmy, decision 40). *Why (Remmy):* "worth casting in a fight".
- **Blind** lowers the chance to hit by its strength, and on the player it also darkens the screen by as much (OpenMW `combat.cpp`, `player.cpp`). It does nothing to spells. Enemies cast it only on someone with a weapon in hand (`spellpriority.cpp`). The sold ones are 25, 50 and 5-75 for 30 s, all by touch (Remmy, decision 32), at 2, 10 and 5 magicka (decision 37). The two that enemies know, both called Blind, are 40 for 30 s, one ranged for 10 magicka and one by touch for 5 (decisions 30 and 37). *Why (Remmy):* "a genuine threat to the player".
- **Charm** lasts 5 s, with the most magnitude spellmaking gives for its cost.
- **Sound:** every spell is Ranged and lasts 30 s, with one effect. Noise is stronger and hits one target (15-20, 25-30, 35-40), Earwig is weaker and hits an area (10-15, 20-25, 30-35 in 25, 30 and 35 ft). Both cost 2, 5 and 10 (decision 37; were 5, 10 and 15), because Silence stops every spell for 15. So you choose strength or area. Wild Earwig is the gamble: 5-50 in 27 ft for 5. *Known:* it does little to strong mages and almost nothing to creatures, whose chance to cast is far above 100%. *Why (Remmy):* the old costs were an "unjustified" nerf, and the strength should be "between useful and fair" (decision 31).
- **Silence** has vanilla's costs, 15 and 30, and lasts twice as long, 10 and 20 s (decision 31).

**Destruction**
- Fire, Frost, Shock and Poison follow §6.3.
- **Areas** of damage spells follow the tier (§6.3); in other schools they grow with the price, 15-30 (Remmy). Allies and bystanders in the area are hit too.
- **Weaknesses** have three tiers each, all ranged for 30 s (Remmy's numbers, decisions 40 and 41): **Fire, Frost and Shock** 25, 50, 100% for 2, 5, 10 magicka; **Magicka** 10, 20, 30% for 1, 3, 5; **Poison** 50, 100, 200% for 2, 5, 10. **Weakness to Elements** is an extra: fire, frost and shock in one, for twice the price of one element. *Why (Remmy):* "casting one spell just to make the next one stronger feels odd". So they are cheap (Claude): one element pays off once you spend more than 10 magicka on damage. The three for poison beat Resist Poison on purpose: "the idea is also for the player to kill things using poison." *Known cost:* they add up. All nine that work on fire (fire, Elements and Magicka) cost 61 magicka and make it hit about 6.6 times as hard; the best of each kind, 35 magicka, 3.6 times (calculated). Weakness to Magicka makes the other weaknesses stronger, but not fire, frost, shock or poison itself (OpenMW `loadmgef.cpp`).
- **Weakness to Common Disease** is a quirky spell for 2 magicka, useless in a fight on purpose (Remmy); so are the ones to Blight (2) and Corprus (5).
- **Drains, and Damage Fatigue** (Remmy, decision 40) "should be worth casting in a fight, providing an effect that is fair in relation to their Magicka cost":
  - **Drain Fatigue** (§2.17): 100, 200, 300 and 400 for 10 s, for 5, 15, 20 and 25 magicka; the gamble 100-500 for 20. It is a short knock-out, like Burden. Only Sleep works from afar. *Known cost:* at full fatigue 300 knocks out almost nine in ten people.
  - **Damage Fatigue**: 100, 200 and 300 at once, for 3, 10 and 15.
  - **Drain Health** (6, 10, 15 or 20 for 60 s, for 1 to 15) kills whoever has less, and is given back otherwise. **Drain Magicka** goes from 8-12 for 2 to 85-125 for 25.
  - **Drain attributes**: 20 to 60 for 60 s, mostly for 10 or 15 magicka. Personality costs 2. **Drain skills**: 25 for 60 s, by how much the skill matters in a fight: 10 for weapons, 5 for magic and armor, 2 for the rest.
- **Damage attributes** last until cured.

**Conjuration**
- **Vanilla**, at the costs of §4.4. A single bound item costs 4. Summons last 60 s.
- **Command** spells reach level 10, because vanilla asked 169 magicka to control a level-5 target for 30 s.
- **Turn Undead** is 85 everywhere, because less turns nothing. The spells differ in duration, range and area. By the game's data, 85 turns 18 of the 53 kinds of undead right away (mostly skeletons) and 9 more once they can't cast. Bonewalkers and most ghosts never flee. Creatures can't be tested in the engine without the game's models, so nobody has seen this yet.

**Mysticism**
- **Vanilla**, with costs rounded to 5, except: Detect is 150 for 5 s, for 2 magicka (Key), 3 (Creature) and 4 (Enchantment) (Remmy, decision 41), with a Detect Key of 50 for 1; Dispel has two steps.
- **Reflect and Spell Absorption are a gamble** (Remmy, decisions 37 and 38): 3, 5, 8, 10 and 13% for 300 s, for 2, 5, 10, 20 and 50 magicka, and a Wild 1-8% for 5. *Why (Remmy):* "I like the idea that a mage has a 1/20, 1/10, or even 3/20 chance to negate a spell—but if you want to play that gambling game, it will constantly cost you all your mana and require a high level of mysticism." Each spell rolls by itself (§2.20): five of a kind stop 34% for 87 magicka, all ten 56% for 174, with both Wild ones 60% for 184. *Known costs:* the four cheapest stop 15% for only 14 magicka, and no spell gives a high chance for one hard fight any more; the scrolls still do.
- **Absorb attributes** work like Drain, and you gain what the target loses, so they cost more: 30 by touch, 40 at range.
- **Energy Leech** costs 35, because it gives 30 magicka back.
- **Absorb Health** is something you buy once, to use it in spells of your own (Remmy, decision 45): each of the four spells for sale costs 125 magicka, so 5,000 gold. Their effects are the old ones, so casting them is a bad deal on purpose. Enemies have their own versions (§9.8).

## 8. Names and tables

1. **Pattern:** a tag, then the vanilla name: `[DHF1] Minor Flamebolt`. The tag is school, family, effect, reach, tier, symbols, always in that order, so the game's alphabetical list groups the spells by school, then by the job they do, then by effect (Remmy, 2026-12-30; decision 44). *Why (Remmy):* the tags are "a miniature classification system for the player's spellbook, rather than a technical description of the underlying magic effects". The families and letters are listed in [SPELLS.md](SPELLS.md#how-to-read-a-name) and defined in `tools/spell_tags.py`.
2. **Every spell and scroll in the plugin has a tag**, creature and NPC spells included. The tag names only the **main effect**, the one the spell is known for.
3. **School and family: one letter each.** A family holds the effects that do the same job for the player. Every family of a school has its own letter; the same letter may mean something else in another school.
   - **The job counts, not the theme** (Remmy). Poison stands with the attacks, but Resist Disease not with the resistances to damage. Restore Attribute stands apart from the heals. Opposites are two families (Feather and Burden, Open and Lock), and so are effects that only sound alike: Shield raises armour, an elemental shield hurts whoever hits you.
   - **The order counts more than the letter** (Remmy). A family whose first letter is taken gets any free one, if possible one that puts it next to its relatives: Damage Attribute, Drain Attribute and Drain Skill are A, B and C.
   - Demoralize Humanoid is a Mysticism spell in `Morrowind.esm`, so it can't stand next to Demoralize Creature, which is Illusion.
4. **Effect:** one letter, only if the family has more than one effect. It means the same everywhere: F, I, P, S and M are fire, frost (ice), poison, shock and magicka; H, F and M are Health, Fatigue and Magicka; D and E are damage and drain; C and H are creature and humanoid. It is never T or R, because those are the reach. *Why I for frost:* with C, damage (D) and drain (E) would stand between frost and fire.
   - **Attributes and skills** have families of their own, with the letter of the attribute or skill in this place: `[RFS1]` is Fortify Strength. X means several, or a skill without a letter of its own.
   - **X among the weaknesses** is several at once, equally strong: Weakness to Elements has no main effect.
5. **Reach** is left out when it is the obvious one (Remmy): on yourself for a spell that helps you, ranged for one against or for others. **T** is touch, **R** is a ranged spell that you would expect on yourself. Rally, Command, Open and Lock count as spells for others.
6. **Tiers:** a higher number is a stronger or dearer spell. Spells of the same cost share a tier, and a Touch or Ranged copy shares the tier of the spell it copies. The heals and Turn Undead are tiered by hand. The damage spells for sale have the tiers of §6.3, and a spell that nobody sells has the number of the tier at or below its cost. No number means there is no ladder, or that there is no room. A **scroll** has the tier of the spell it follows (decision 46), and no number if that spell has none. Curses have no number: there was no room for one when a tag had 4 characters, and it stayed that way.
7. **Length:** letters and number are at most 5 characters; symbols come on top. Remmy's limit was 4 until the family came (decision 44). Only 78 names of 1,007 need the fifth, mostly touch spells. Tag and name together are at most 31, the game's limit.
8. **Symbols** (Remmy's choice and meanings). At most one of the first five. `!` wins over the others, and `^` and `?` replace `~`.
   - `!` a harmful effect that lasts more than 60 s, such as a curse or a Wrath; for poison, more than 100 s.
   - `&` two or more different effects. Two fire effects are one kind. Different summons or bound items count as different (Claude).
   - `^` perfect or nearly so, 95% and up, often with a catch such as a short duration.
   - `?` a gamble: the Wild and Variable spells and a few others. An ordinary range such as a Flamebolt's is none.
   - `~` an uncommon spell in its family, without another kind of effect.
   - `+` an area of 20 feet or more. It always comes last and can join one of the others.
   - *Why so few:* "if everything is "special," then nothing is" (Remmy).
9. **The build checks the tags** and stops if one doesn't fit the effects, if a name is used twice, if two families of a school or two effects of a family share a letter, if a family or an effect doesn't stay together in the game's order, or if a tag or name is too long or has a character outside Windows-1252. `!`, `&` and `+` are checked in both directions; `^`, `?` and `~` are chosen by hand.
10. **The name after the tag** is the vanilla name. The damage spells for sale, the weaknesses and Restore Fatigue have new ones (decision 40), and Remmy's own names come before Claude's.
   - If it is too long, it gets shorter with the same meaning ("Great Resist Disease", "Fortify Alchemy"), and the tier replaces "Surpassing" and "Masterful". Three curses are shortened too, such as "Grave Curse: Intellect". Proper nouns stay (Veloth, Balyna, Vivec, St. Olms…).
   - "Spell Points" is Magicka.
   - Scrolls drop "Scroll of": in the inventory, everything with a tag is a scroll. Two names that vanilla cut short or misspelled are repaired: Prince Ov's Brightball and Radrene's Spellbreaker.
11. **Table columns:**
   - *New name*, *Vanilla name*, *ID* (the spell's record ID; the build matches rows to records by it), *Skill band*.
   - *Vanilla (magicka)*: the vanilla effects, with the vanilla cost in brackets. The build checks this column against the master files. *ESC*: the new effects, which go into the plugin. *Magicka*: the hand-set cost, which goes into the plugin.
   - *80% at skill*, *Casts (35 / 150)*: casts per full pool at both ends of the reference range. *Gold*, *Role*. Skill band, 80% at skill, Casts and Gold follow from the cost; the build warns when they are out of date.
   - The creature table: *New name*, *Vanilla name*, *ID*, *Vanilla (magicka)*, *ESC*, *Magicka*, *Why*. The NPC table has the same columns as the school files.
   - **Effect text** in the ESC and Vanilla columns: `Name magnitude[-max] [duration s] [area N] Self|Touch|Target`, several effects joined by `<br>`. No duration means 1 s for damage, as in vanilla, and `0s` a single roll (§2.15); effects without a magnitude in game (summons, Mark, cures) may show none or 1.
   - The word "tier" means only the number in a tag.
12. **Table order:** grouped by effect. Each ladder comes first, cheapest first within a tier, then its variants. Tables without a ladder are sorted by cost.

## 9. NPCs and creatures

1. People who sell spells keep the ones they had in vanilla, plus a few extra (§1.5). Everybody else is a possible enemy. If the game would pick their spells, ESC picks them instead, from its own table; if Bethesda chose them by hand, a few go (§9.8). All of them cast the ESC versions.
2. **NPC spells nobody sells** (Remmy, 2026-12-20): only the harmful combat ones are changed: Fire, Frost, Shock, Poison; Damage, Drain and Absorb of Health, Fatigue and Magicka; Paralyze, Silence, Blind, Sound, Burden, Disintegrate; Weakness to an element, Magicka or Poison. They are treated like sold spells: a tier borrowed from the sold ladder, a new name, and the rules for damage (§6.3) and cost (§4.4); other effects stay vanilla, except Sound. Damage of attributes and skills stays vanilla ("overreaching"), except in the curses (§9.7).
   **Since decision 37** also the elemental shields, and every drain, absorb, weakness, Frenzy and Command spell that somebody knows or a lock uses: 48 more spells, among them the traps on about 150 doors and chests. *Why (Remmy):* "this mod [ESC] should address all harmful spells (such as blindness, burden, or paralysis) as well as those that deal damage. Elemental shields—even though their names might not suggest it—actually deal damage to the attacker." Most have the numbers of their twin for sale. Five spells that worked on the wrong target by Bethesda's mistake now do what their name says: Absorb Intelligence, Luck and Willpower at range, Drain Acrobatics and TouchDrain Alteration. **Still vanilla:** harmful spells that nobody knows, spells whose point is to be odd, and powers, diseases and quest spells.
   **Creature spells:** only their damage effects change, except for the curses, the Ash Vampires and a few of Remmy's own designs (§9.7, §9.9). Their vanilla name gets a tag. Self-cast damage is left alone.
3. **No extra damage because nobody sells them** (Remmy, 2026-12-25; decision 27). Until 0.13.0 this was a rule of Claude's, "never weaker per magicka than the sold spells", which raised 18 enemy spells by up to 60% without Remmy's yes. It is gone.
4. **ESC has 113 spells of its own.** 77 are for sale: 60 for damage, 8 weaknesses, 6 for fatigue, two heals and Blood Tithe. Nobody sells the other 36: the three Leeching spells, Mephala's Touch and Petrifying Gaze (§9.8), eight for the dead (§9.7), two for the Dremora (§9.11), 19 for Remmy's creatures (§9.12), Scathebloom for enemy mages (§9.8) and **Bandit's Cure** (`esc_bandits_cure`, decision 18): Cure Poison on yourself for 3 magicka, not for sale. The NPC script gives it to everyone with Restoration 20 or more who isn't a vendor (sells no goods and no spells), also in other mods. *Why (Remmy):* otherwise a player poisons someone and climbs out of reach. Not everyone may have it: that would be "a bit broken".
5. **Every creature can cast every spell it knows** (Remmy, 2026-12-24; decisions 19 and 22). *Why:* a spell that is never cast doesn't count. Four ways:
   - A **weak creature** gets a weaker spell that fits its threat, not more magicka. That edits its Creature record.
   - A **boss** or another strong enemy with the magicka but no chance gets a spell that always succeeds. Only for spells that nobody sells.
   - **Sick creatures** get just enough Intelligence (Remmy: "just enough"): the Blighted Shalk, Dagoth Ralas (Beware the Sixth House patch) and the six plaguebearers of Tamriel Rebuilt. OpenMW works out a creature's magicka as 2 × Intelligence again as soon as a disease drains it, so a higher magicka in the record does nothing. The numbers for the first two and for the Plaguebearer Lich are the smallest that were enough for all of 480 copies in the engine.
   - A creature with magicka but **no spell to use it on**, or only curses, gets one (§9.7, §9.12).
6. **A long side effect must not stop an enemy from repeating its spell** (decision 19). *Why:* the game's AI doesn't cast a spell again while any effect of it, from the same caster, is still active on the target. A hit that comes with 30 s of slow poison is cast once in 30 s. So in a spell that only enemies cast, no side effect outlasts the vanilla or original spell's longest effect, except ESC's 5 s burn and 3 s chill. A spell that is only a poison, or only a drain, may be long. Curses, Wraths and Life Force are long on purpose: they are cast once, and the caster has another spell for the rest of the fight.
7. **Curses** (Remmy's formula, decision 22). 35 curses, all except the three Ash Curses, do two things. *Why (Remmy's idea):* a curse should be more than a small hit, and stay with you.
   - **On impact, once:** damage to the attribute in the name, from max(0, T − 2) to T, where T is the curse's tier. Curses named after Health, Fatigue or Magicka damage Endurance, Agility or Intelligence (Claude).
   - **For 300 s, or until the caster dies** (§2.14):

     | Tier | Attribute | For 300 s | Dread Curses, for 300 s | Magicka | Example |
     |---|---|---|---|---|---|
     | 1 | 0-1 or 0-2 | see below | none | see below | Ghost Curse, Blood Curse: Fatigue |
     | 2 | 0-2 | Drain Fatigue 50 or Drain Health 15 | none | 15 | Bonewalkers' curses |
     | 3 | 1-3 | Damage Fatigue or Magicka 1 per second | Damage Fatigue 2 per second | 20 | Grave Curse: Agility |
     | 4 | 2-4 | Damage Fatigue 1-2, Magicka 1 or Health 1 per second | Damage Fatigue 2-4 per second | 25 | Curse Luck |
     | 5 | 3-5 | Damage Health 2 per second | Frost Damage 2, Damage Magicka 2 or Health 1 per second | 30 | Dread Curse: Speed |

     *Why:* Remmy set the numbers of Grave Curse: Agility, Curse Fatigue and Dread Curse: Fatigue, and wanted the rest balanced "logicaly per tier" (2026-12-26). So the drain comes first, then fatigue, then health, and a Dread Curse is the strongest of its tier. Grave Curse: Fatigue also drains 50 fatigue, Grave Curse: Health 20 health (Claude).
   - **Every curse is ranged,** the three Ash Curses too (Remmy, 2026-12-27; decision 35). *Why:* the game's AI repeats a curse until it lands. With a curse by touch, ghosts chased you and hardly came to their second spell.
   - **Magicka curses take your magicka** (Remmy, 2026-12-26), not your fatigue.
   - **Two exceptions, both tier 1** (Remmy): **Ghost Curse** drains 50 fatigue for 20 magicka, and **Blood Curse: Fatigue** damages Agility by 0-2 and fatigue by 1 per second, for 5 magicka.
   - **Fatigue comes back by itself,** 2.5 + 0.02 × Endurance per second in OpenMW 0.51. So 1 per second only slows it by about a third. Two or three curses together empty it.
   - **Who has curses** (Remmy, decision 29): the undead and the Daedra, not people. The NPC script gives nobody a curse and takes them from people met in an older save. 14 kinds of people have one in the game's own files and keep it, such as the Ordinators. In Tamriel Rebuilt more do.

     | Family | Who got one more curse in 0.16.0 |
     |---|---|
     | Grave Curses | Ancestor Guardian, Gateway Haunt, Galos Heleran (Personality), Kanit Ashurnisammis (Intellect), Greater Ancestor Ghost (Magicka), Skeleton Champion (Agility) |
     | Dread Curses | Beldoh (Agility), Greater Skeleton Champion and Skeleton Pirate Captain (Fatigue), Lich (Magicka), Profane Acolyte (Willpower), Skeleton War-Wizard (Intellect), Barilzar (Luck), Gedna Relvel (Personality) |
     | Curses | Dremora Lord (Endurance), Khash-Ti Dhrur (Magicka), Dregas Volar (Health), Hunger (Fatigue), Menta Na (Willpower), Hircine's Aspects (Agility, Speed, Strength) |
     | Blood Curse | Dremora |

     Winged Twilights, Molag Grunda and Golden Saints had one until 0.25.0; now they have a set of their own (§9.12). No curse for ordinary skeletons, Scamps, Clannfears, Atronachs, Ogrims and Daedroths: they are fighters, too weak for it, or already have enough spells.
   - The tier follows who casts the curse and how dangerous they are. The dead use frost, the Daedra damage health (Claude).
   - **Spells for the dead,** all ranged. Each kind has its own, and the strong ones a stronger version. *Why (Remmy):* "so they have a way to spend their magicka"; "the spells should be more powerful than their physical attacks", with "a mana cost so they can't just spam them"; and more damage "exept on low level creatures".

     | Spell | Who | Per second | Time | Magicka |
     |---|---|---|---|---|
     | Ghostly Chill | ghosts of level 1-4 | frost 1-3, health 1, fatigue 2-5 | 3 s | 80 |
     | Ancestral Chill | Greater Ancestor Ghost, Wraith of Sul-Senipul, Kanit Ashurnisammis | frost 5-12, health 3, fatigue 6-18 | 3 s | 80 |
     | Dwemer Chill | Dwarven Spectres | frost 3-7, health 2, fatigue 5-10 | 3 s | 20 |
     | Greater Dwemer Chill | Radac Stungnthumz | frost 7-15, health 3, fatigue 10-20 | 3 s | 20 |
     | Grave Fire | bonewalkers | fire 1-3, health 1, fatigue 2-5 | 5 s | 15 |
     | Greater Grave Fire | Greater Bonewalkers | fire 3-7, health 2, fatigue 5-15 | 5 s | 15 |
     | Grave Lightning | bonelords | shock 8-16, health 4, fatigue 10-20 | 2 s | 90 |
     | Deathly Chill | Skeleton War-Wizard, Barilzar | frost 40-70, once | | 110 |

     Remmy set the numbers of Ghostly Chill and Grave Fire, and first numbers for the bonelord; the others, the names and the magicka are Claude's, approved by Remmy. The magicka follows what each creature has (75 to 400), so that by calculation it casts the spell 2 to 4 times after its curses and then has to come close.
   - **Forgotten creatures** also got a spell: Ancestor Guardian, Gateway Haunt and Kanit Ashurnisammis (Ghost Curse too), the Skeleton War-Wizard (Dread Curse: Speed too), and Dagoth Velos, Ganel and Mulyn (Ash Feast).
   - **Seen in the engine** with the older frost spells: they cast each curse once, then the damage spell every few seconds.
   - *Known costs:* a tier 4 or 5 curse can kill you if you run away and can't dispel it. Curses from two enemies add up. Ghosts now keep their distance while they have magicka.
8. **What enemies know** (Remmy's goals, decision 39). An enemy whose spells the game would pick gets them from the table in [`enemy_spells.lua`](../main/ESC%20-%20Every%20Spell%20Counts/scripts/ESC/enemy_spells.lua), which anyone can edit. *Why (Remmy):* no spell should eat all their magicka, every spell should be a problem for the player, and "a specialized mage's focus should be reflected in the spells they cast".
   - **Jobs.** Each school has jobs, such as poison, fire, blind or summon. An enemy gets the best spell it can use for each job. So it knows about 9 spells instead of 24, and every one has a use in a fight.
   - **Specialty.** A major school of the class gives all its jobs, a minor school one spell, and the others nothing. A class without magic has no spells, except Bandit's Cure.
   - **Minimum skill** for each spell, in steps: 35 (vanilla's own limit, more or less), 40, 50, 60 and 70. Wearying Touch and Crushing Burden stay at 65. There is no maximum: whoever is good enough for the stronger spell doesn't get the weaker one. *Why:* vanilla's requirements come from its magicka costs, so nobody had chosen them.
   - **Cost limit:** no spell above a third of their magicka. Otherwise they get the next weaker one.
   - **Equals.** Up to four spells share a row, and the person's ID decides which one they get. It is always the same one, so nothing has to be saved. *Why:* in vanilla two people with the same class, race, sex and level know the same spells.
   - **Poison:** everyone with Destruction as a major or minor school knows one, from skill 20 on.
   - **No Toxic Clouds and no Blasts:** they would hit their friends, and half of a Blast ignores your resistance. From skill 50 on, one row holds the bolt and the ball of tier 3, for fire also Scorch. So a ball of 20 ft is the largest thing they throw (decision 40).
   - **Wearying Touch instead of Sleep** (Remmy): 100 by touch, not 200 from afar.
   - **Five spells of ESC's own** are in the table. The first one is for sale since decision 40.

     | Spell | Effect | Magicka | From skill | Place |
     |---|---|---|---|---|
     | Lesser Viperbolt (was Netch Sting) | Poison 1-2 for 60 s, ranged | 25 | 40 | between Minor Viperbolt (25 damage) and Viperbolt (135) |
     | Scathebloom | Poison 1-2 for 75 s, ranged | 30 | 40 | the same |
     | Leeching Bite | Absorb Health 5-25, touch | 15 | 35 | the first step |
     | Leeching Touch | Absorb Health 5-40, touch | 30 | 50 | the second step, for about half of them |
     | Leeching Bolt | Absorb Health 5-15, ranged | 20 | 50 | the second step, for the others |

     *Why:* Remmy asked for the two poisons, "so that NPCs can use a poison spell without depleting all their mana". The Leeching spells do what the four Absorb Health spells for sale did for enemies until 0.27.0. Those cost 125 magicka now, and nobody could cast them in a fight (decision 45). *Why (Remmy):* "We could simply create a spell they can cast and put it in the poll." The names and numbers of all five are Claude's. Like the stronger ones, the dearer one of the two poisons gives a little more for its magicka.
   - **Poison first:** the AI rates some spells above a poison (§2.16). Enemies with Destruction as a major school don't get Cold Aura, the two bigger elemental shields, Flame Atronachs or Bonelords. They get the small shields (Fire, Frost or Shock Barrier). By calculation (0.25.0; Flamebolts and poisons are worth the same to the AI since), 123 of the 201 such mages of the main game open with poison. The others start with a shield, a summon, a Blind or Crushing Burden. The poison is among the first three spells of 220 of the 234 mages who have one.
   - **No curses** in the table: they are for the undead and the Daedra (§9.7). The two Blinds still add up.
   - **Known limits:** Restoration has no spell that harms you, so a Healer's threat comes from Mysticism and Illusion. The AI chooses what to cast; the table only decides what it can choose from.

   **People with a hand-written list** keep it, except for these spells (decisions 21, 30, 39 and 40): the Burden and Weary spells, the strong Drain Fatigue spells, five of the weaknesses, Fire, Frost and Lightning Shield with their Strong versions, two cures by touch, and **Rapid Regenerate** (85 magicka, more than some of them have; 38 in vanilla). Crushing Burden needs 65. **Five more they lose for another one:** Sleep for Wearying Touch (from 65 on), Greater Shockblast (vanilla's Lightning Storm) for Shockball, the two Daedric Blasts (God's Fire and God's Frost) for Fireball and Frostball, Dire Toxic Cloud for Viperbolt. That reaches about 50 people. The Dagoths are creatures, so the script doesn't touch them: they keep the cloud. *Why:* they know many spells at once, so the AI would still cast the shields and weaknesses before a real attack. The list is in `enemy_spells.lua` too, under `handWritten` (decision 42).
   Both rules also reach people you met in an older save.

   **Absorb Health and Paralyze for sale are for the player.** Whoever knows one of those six spells and doesn't sell spells gets the enemies' version, by the table `enemyVersion` in `enemy_spells.lua`: Leeching Touch for the first one, Leeching Bolt for the ranged one, Leeching Bite for Blood Tithe and Righteousness, Spider Touch for Paralysis (6 s by touch for 10 magicka) and Petrifying Gaze for Medusa's Gaze (15 s at range for 40; decisions 47 and 48). Mephala's Touch, 9 s for 15, is for mages with Illusion 60. All three are slightly better than vanilla's calculation (5, 7.5 and 13 s). That also holds for creatures: the Hungers, the Ascended Sleepers and the Dagoths know Paralysis, the Devourers and some liches of Tamriel Rebuilt an Absorb Health. It is the only thing that the script changes on creatures.

   **Vampire Touch** (Remmy: "a special one for vampires, cheap and effective") absorbs 20-40 health for 8 magicka and never fails (vanilla: 10-30). The game's own scripts give it to vampires, and to you when you become one. So a vampire gets the effect for spells of their own without paying for it. Claude suggested keeping that as a perk, and Remmy knew it before the go.
9. **Ash Vampires** (Remmy's design, decision 23): **Wrath** is a debuff for the whole fight, 300 s and 25 magicka, with two or more effects. **Hand** is immediate damage, 15 or 25 magicka. **Wrath is on target, Hand is on touch** (Remmy, decision 25). *Why (Remmy):* Wrath is a curse, "cast once at the start of the fight", and a Hand is "logically" a touch. Every brother has his own theme. *Seen in the engine* with thrown Hands: all seven cast Wrath first, once, then Hand every 3 to 8 s. **Speed 50** (vanilla 4; decision 26): by calculation they walk about 153 units per second and a player about 150, so their Hand reaches you unless you run. The patch for Beware the Sixth House has the same spells and Speed.
10. **Life Force** (14 Dagoths, by touch, always succeeds) absorbs 1-2 health, fatigue and magicka per second for 300 s, for 5 magicka. **Ash Feast** drains 10-50 health for 30 s, for 5. **Dagoth's Bosom** (Ascended Sleepers) drains 100 fatigue for 60 s, for 20. All three are Remmy's numbers.
11. **Dremora fire** (Remmy's design, decision 36). **Deadlands Brand** for the Dremora, for 10 magicka: 20 fire and 40 fatigue at once, then 1-3 fire and 1-5 fatigue per second for 10 s. **Deadlands Pyre** for the Dremora Lords, instead of vanilla's Fire Storm, for 20: 40 fire and 100 fatigue, then 1-5 and 1-10 per second for 10 s. Both have an area of 1 ft. *Why:* Remmy's balance idea; Brand is the Dremora's only damage spell. The burn is an exception to number 6: they cast it about once in 10 s, and fight with the weapon in between. Summoned Dremora know Brand too, also the one you summon.
12. **Sets for creatures of the base game** (Remmy's design, 2026-12-28 and 29; decision 40). *Why (Remmy):* "I'm struck by the lack of consistency among these creatures." So every version of a creature, summoned and quest ones too, knows the same spells. 42 creature records. The names, effects and damage are Remmy's; the flowers' numbers and most of the magicka are Claude's.

    | Creature | Spells | Instead of |
    |---|---|---|
    | Flame, Frost, Storm Atronach | Cinderbrand, Rimebrand, Stormbrand: weakness to their element 25-50% for 30 s, then 25-50 damage, 20 ft. The elemental shield of tier 2. A flower: Fire Azalea, Ice Anemone, Storm Orchid | vanilla's Firebloom, Frostbloom, Shockbloom; Shock Shield |
    | Golden Saint, Staada | Curse of Madness (300 s), Saint's Malison (touch, 10 s, 100 magicka), Sheogorath's Protection (60 s) | a curse; Shock Shield. They keep Dispel |
    | Winged Twilight, Molag Grunda | Dusk (300 s), Dawn (60 s, on herself), Fury of Azura (10 s) | a curse |
    | Alits | Alit Bite: poison 1-2 for 10 s | none for the healthy one |
    | Kwama Warriors | Kwama Spark, Kwama Poison | Spark, and only for some the poison |
    | Bull Netch | Bull Netch's Venom: poison 30 at once and 1-2 for 60 s: "a special case, as it's quite unusual" (Remmy) | vanilla's Poisonbloom |
    | Centurion Spiders | Stun Attack (touch), Slug Bomb | Poison |
    | Centurion Spheres | Major Stun Attack (touch); they keep Shock Shield | |
    | Steam Centurions | Steam Barrier: Fire Shield 10 and Lightning Shield 5 for 60 s, one cast | none |
    | Ogrims, Ogrim Titans | Ogre Regeneration: 5 health and 25 fatigue per second for 10 s | none |

    - **They never fail** (Remmy), because they are "designed to be creature-only spells". Not the shields and other spells that a player can buy. Alit Bite never fails either; two people and a trap have it too.
    - **Madness starts at 0:** "I like the idea of inconsistency being a core feature" (Remmy). The Curse hurts only the mind: Intelligence, Willpower and Personality.
    - **The flowers** are five explosions inside each other, 13, 8, 5, 3 and 2 ft: "layered, much like a flower" (Remmy). A direct hit takes all five petals. The edge takes one. 1-8 per petal, for the storm 1-15.
    - **Ascended Sleepers and 14 Dagoths** cast Fireball and Frostball, because these took over the IDs of vanilla's Fire Storm and Frost Storm. So their records don't change for it, and it also holds with Beware the Sixth House.
    - **Seen in the engine,** on people with these spells: Curse of Madness, Protection, then the Malison about every 13 s, at close range and from afar; Steam Barrier and Ogre Regeneration once each. Real creatures can't be tested there. The magicka drain of the Curse is about 0.2 to 0.8 per second.
13. **What merchants sell** (Remmy, decision 40). [`merchant_spells.lua`](../main/ESC%20-%20Every%20Spell%20Counts/scripts/ESC/merchant_spells.lua) is a fixed list of 32 people who sell spells anyway, with the spells that ESC adds to them. The NPC script gives them the spells, so ESC doesn't touch their records and no other mod conflicts. *Why (Remmy):* "Only give the spells to people who are already spell merchants".

    | Merchant | Rank | Sells |
    |---|---|---|
    | Estirdalin, Marayn Dren (Balmora), Uleni Heleran (Wolverine Hall) | 1, Mages Guild | damage of tiers 1 and 2 |
    | Medila Indaren (Caldera), Urtiso Faryon (Sadrith Mora) | 2, Mages Guild and Telvanni | tier 3, with Toxic Cloud |
    | Heem-La (Ald-ruhn) | 4, Mages Guild | tier 4, with the Blasts and the three mixes with poison |
    | Salver Lleran (Vivec) | 5, Telvanni | tier 5, with Dire Toxic Cloud |
    | Malven Romori (Vivec) | 7, Mages Guild | tiers 5 and 6, everything |
    | Elynu Saren (Suran) | 1, Temple | Damage Health, tiers 1 to 3 |
    | Llathyno Hlaalu (Balmora), Danso Indules (Vivec), Mehra Drora (Gnisis) | 4, Temple | Restore Fatigue, tiers 1 to 3, and heals for others |
    | Folvys Andalor (Ald-ruhn) | 4, Temple | the same, Endless March, Greater Hearth Heal, Damage Health of tier 4 |
    | Dileno Lloran (Vivec) | 6, Temple | Veloth's Mercy, Damage Health of tiers 5 and 6, Vivec's Wrath |

    - **The merchant's rank decides,** never the player's. Remmy, about a script that looks at the player's rank: "I don't like that at all"; "If a player wants to cast the spells, let them". The game's own rule stays: a merchant of rank 5 or more only serves members, at most three ranks below.
    - **Weaknesses:** whoever sold one of the old ones sells the three tiers of its kind, and with an elemental one also Weakness to Elements (11 people). **The first Resist Fire, Frost and Shock** (Remmy, decision 41): Sharn gra-Muzgob (Balmora), Lloros Sarano (Ald-ruhn), Ygfa (Pelagiad), Elynu Saren (Suran), Idonea Munia (Vivec), Eldrilu Dalen (Vos); Scelian Plebo (Wolverine Hall) gets the one for shock. **Fire, Frost and Shock Barrier:** Marayn Dren (Balmora), Orrent Geontene (Ald-ruhn), Medila Indaren (Caldera); Malven Romori (Vivec) gets the one for shock. **Absorb Health:** Aunius Autrus and Felara Andrethi, who sell it already, also sell Blood Tithe and the ranged one (Claude's choice). **Five spells that nobody sold** (Remmy, decision 42): Fanildil (Ebonheart) gets Great Resist Shock, Nerile Andaren (Mournhold; rank 5 in the Temple) the first Fortify Alchemy and Assured Unseen Wisdom, and Estirdalin (Balmora) Noise and Cruel Earwig.
    - *Known costs:* a merchant knows what they sell, and casts it when attacked. A spell taken out of the list stays with that merchant in old saves. Nobody has a rank high enough to make tier 6 wait for the end of a guild.

## 10. Known exceptions and open questions

**Kept on purpose**
- **Spellmaking is 1 magicka cheaper** for 10 spells, from rounding costs to 5. It also costs less gold (§15).
- **Fear may feel random:** strong fighters stand firm, and mages rarely run while they can cast. That is the engine's rule, not a bug.

**Open**
- Does the law treat Frenzy or Demoralize on a peaceful person as a crime? By OpenMW's code neither counts as an attack; not seen in play.
- Long names may be cut off in the spell window, and nobody has seen the symbols `! & ^ ? ~ +` in the game's own font. Check in game.
- About 98 older effects have a random strength with vanilla's 1 s, so they hardly vary (§2.15). Change them? Undecided.
- Does Fenrick's Doorjam stop NPCs in OpenMW? Untested.
- Magic Rebalance and Fixes 1.4.1 edits the same spells. Compatible or an alternative? Undecided.

## 11. Workflow

1. **Git only** (Remmy, 2026-12-19): everything is edited through this repository, by branch and pull request. ESP files are never handed over in chat; Remmy downloads them from GitHub. **No new ESP until Remmy asks.**
2. **Exception: the spell tables** stay in the private project folder and are edited there, by hand (§12). The build reads them.
3. Design happens in the .md files first. Remmy reads them before any ESP, even months later, so they must stay clean and self-explanatory.
4. Claude drafts and fills gaps, and Remmy corrects at the end. Lean vanilla first, because Claude tended to redesign too much early on.
5. Remmy is the primary tester and tests in game. If he reports no problems, a test is recorded as "passed (user, no evidence)".
6. **Comments are collected first** (Remmy, 2026-12-24): while Remmy is still sending changes, nothing goes into Git. An update starts with an explicit go.
7. Repo rules: branches and PRs only, never push to main, never merge your own PR ([AGENTS.md](../AGENTS.md)).

## 12. Files and build

What each file of this repository is for is in the [README](../README.md#repository-layout).

**In the private project folder** (`/mnt/project-files/esc/`, because it holds Bethesda data)

| Path | What |
|---|---|
| `spells/design-<school>.md` | The six schools: every sold spell, vanilla vs ESC. **The source of every sold spell's name, effects and cost** |
| `spells/design-npc-spells.md`, `spells/design-creature-spells.md` | Unsold NPC combat spells, and creature spells (damage only) |
| `spells/design-scrolls.md` | All 134 scrolls, vanilla vs ESC, with the reason for each. **The source of every scroll's name, effects and price** (§16) |
| `spells/design-tr.md` | The Tamriel Rebuilt patch: TR vs ESC, with the reason for each. **The source of that patch** (§17); `tools/build_patches.py` reads it |
| `spells/design-btsh.md`, `spells/design-mdmd.md` | The same for Beware the Sixth House and More Deadly Morrowind Denizens. The rows whose numbers changed come first |
| `spells/economy.md` | Game settings and antidotes (§15), with the reasons. The build reads these two tables |
| `reference/` | Vanilla tables: all 924 vanilla spells with sellers and casters, and the inputs for the NPC and creature files |
| `tools/` | The generators that drafted the tables, with a spells-only extract of the three ESMs |

**How to change a spell:** edit its row in the spell table (the ESC and Magicka cells, and the New name with its tag), then rebuild the plugin:

```sh
python3 tools/build.py --design /mnt/project-files/esc/spells --data DATA   # DATA: a folder with the three master files
```

`sync_spells.py` stops with an error if a row's ID is unknown, an effect can't be read, or the Vanilla column (or a vanilla value in `economy.md`) no longer matches the master files, or a tag doesn't fit its spell (§8), or a spell for sale breaks a rule of §3.3 or §3.4, and warns when the derived columns are out of date. The old generators (`tools/design_<school>.py`, `rebuild.sh` in the project folder) rewrite the tables from scratch, so **running them would erase hand edits**; they are kept for reference only.

**How to change a scroll:** edit its New name, its ESC cell ("unchanged" keeps the vanilla effect) or its Gold cell in `design-scrolls.md`, then run the same command.

**A spell that can't fail:** "always" behind its magicka ("315 always"). Only for spells that nobody sells.

**A spell that got cheap enough to be a free starting spell** (§2.8): "no start" behind its magicka ("20 no start").

**How to change what enemies know:** edit `main/ESC - Every Spell Counts/scripts/ESC/enemy_spells.lua` (§9.8). Nothing has to be built. `tools/check_script_tables.py` finds mistakes, also on GitHub, and the script names a wrong ID in `openmw.log`. **What merchants sell:** the same with `merchant_spells.lua` next to it (§9.13); the spell must also be in a sold school's table, so that the checks and SPELLS.md know it.

**How to give a creature another spell or Intelligence:** a row in the "Creatures" table of `design-creature-spells.md` (ESC) or of a patch's table. An empty "Loses" adds the spell; several IDs in "Gets" add several. The build copies the rest of the creature from its master file.

**How to add a spell of ESC's own:** a row with a new ID and "new" in the Vanilla column. There are 108.

**What the plugin holds:** every spell in the tables, with its ESC name, effects and cost, auto-calc off; the scrolls except nine special ones (§16.7); 100 creatures (whole vanilla records with other spells, more Intelligence or more Speed); two game settings; and three antidotes (whole vanilla records with a new price and weight). Spells not in the tables are not in the plugin (decision 8 in DECISIONS.md). Abilities, powers, diseases and blights are not in the plugin.

## 13. Repository

`chocotrastico-ops/ESC-Every-Spell-Counts-OpenMW` (renamed by Remmy on 2026-12-19 from `Vanilla-Spells-Re-Implemented-Morrowind`; GitHub redirects old links). It is public, so Bethesda data beyond the plugin's own records (the vanilla tables and ESM extracts) stays in the private project folder (§12).

## 14. History

See [CHANGELOG.md](../CHANGELOG.md) for what changed and [DECISIONS.md](DECISIONS.md) for why.

## 15. Economy and spellmaking (2026-12-21)

The goal is progression (INTENT §12): strong spells stay strong, but the player has to earn them. No scripts for the prices.

1. **Prices follow magicka.** The game has no gold price per spell: the shop price is magicka cost × `fSpellValueMult`, then haggling. ESC sets it to **40** (vanilla 10; 20 until 0.27.0). So "expensive" always also means "needs more skill". It counts for every spell, damage spells and Restore Fatigue included, because an exception would need a script. *Why (Remmy):* "spells are underpriced, especially considering that they're actually useful now", and "A problem with this game is that you often don't know what to do with all that gold."
2. **Spellmaking is vanilla** (Remmy, decision 45): its gold price (`fSpellMakingValueMult` 7) and the base costs of all effects. *Why:* "let's not mess with spellmaking balance." *Known cost:* a homemade spell costs about a sixth of the gold of a bought one with the same magicka.
3. **Strong effects** are those that decide a fight or a dungeon (VARI's top group), judged by their cheapest sold spell: Paralyze, Silence, Command, Sanctuary, Invisibility, Reflect, Spell Absorption, Absorb Health.
4. **The gate:** their cheapest sold spell should cost at least 25 magicka (1,000 gold). Accepted exceptions: the first four steps of Reflect and Spell Absorption (3 to 10% for 2 to 20: a small chance, not a strong effect; decision 38), Silence (10 s, 15; decision 31), Brevusa's (Invisibility 10 s, 10) and Sanctuary (3 to 10; decisions 32 and 40). It is done with costs, never by taking spells off merchants: editing their NPC records would conflict with other mods.
5. **Absorb Health is expensive to unlock** (Remmy, decision 45). You can only use an effect in spells of your own once you know a spell that has it. So each of the four Absorb Health spells for sale costs 125 magicka and 5,000 gold. *Why (Remmy):* "This way, unlocking the spell for spellmaking is expensive on its own". And: "5,000 gold is a reasonable price to pay for a spell in the mid-late game." *Known gaps:* Lifesteal of Tamriel Rebuilt costs 60 magicka (2,400 gold) and unlocks it too, which Remmy keeps, and a vampire gets the effect for free (§9.8). Paralyze is unlocked for 2,000 gold (Paralysis; decision 47), in Tamriel Rebuilt for 600 and up.
6. **ESC changes no magic effect records.** Until 0.27.0 it raised the base costs of Paralyze, Absorb Health and Invisibility. The record of an effect also holds its look and its sounds and is always replaced whole, so ESC undid mods that change how spells look, or they undid ESC. The build refuses such records now.
7. **Antidotes** (Remmy, decision 28): Potion of Cure Poison costs 3 gold and weighs 0.1 (vanilla 20 and 1), so everyone can carry a few. The two Spoiled ones, which also drain you, cost 1 (10) and weigh 0.1, because the bad ones must not be dearer than the good one. Effects, names and pictures stay vanilla. **ESC loads after VARI,** which changes the same three potions.
8. **Elemental shields do half of their strength as damage** (`fElementalShieldMult` 0.5, vanilla 0.1; 0.6 until 0.27.0, decision 37). *Why (Remmy):* half is an easier number to remember. By calculation Strong Fire Shield does about 39 damage to a typical creature and 116 to a bandit over 8 hits, 2 to 6 per magicka. At 0.1 it was 8 and 23, for a shield nobody noticed. *Known costs:* the setting counts for every elemental shield in the game, so for enchanted items and homemade spells too, and for enemies: each hit on a creature with a Shock Shield of 10 costs you up to 5 health. A mod that changes the same setting conflicts; the last one loaded wins.

## 16. Scrolls (2026-12-22)

The goal: players buy scrolls to use them, not only to sell them (INTENT §15). Every value is in [SCROLLS.md](SCROLLS.md).

1. **How scrolls work in OpenMW** (0.51; "tested" means seen in the running game, the rest is read in the source):
   - The price is a fixed number on the scroll. The settings of §15 don't touch it. With equal haggling you buy at 100% and sell at 50%.
   - A scroll needs no skill or magicka and never fails. It works while silenced (tested) and casts almost at once (tested). You can't use one while paralyzed.
   - Enemies can still resist: with vanilla's Paralyze and Silence scrolls, about 6 in 10 people were affected (tested).
   - The same scroll twice replaces itself; different scrolls add up (tested). For the Barriers that matters little, because armor never removes more than 75% of a hit.
   - Dispel removes spells but not scroll effects (tested).
   - Clicking a scroll in the inventory only opens its text. It is cast from the magic menu or a quick key.
2. **A scroll costs about a fifth of its spell.** That is measured at the prices of 0.27.0 (magicka × 20). *Why:* after five scrolls the spell would have been cheaper, but the spell needs skill and magicka. A scroll must not be a mere commodity: too cheap breaks the game, too dear means that nobody reads it (Remmy). It is a guide, not a formula: prices that Remmy chose win, and many are far below it, such as the Barriers (6 to 41) and Healing (25). Exceptional scrolls cost 500 and up. The median of the ordinary ones is 72.5 (vanilla 112). *Known cost:* spells became twice as dear in 0.28.0 and the scrolls didn't, so a scroll is now nearer a tenth of its spell.
3. **A scroll must do its job when you read it.** Nothing below the point where the engine ignores it (§2.10). Damage at once is a real roll (0 s), as in the spells, so it can disappoint: Hellfire does 10 to 100.
4. **A nerfed spell doesn't mean a nerfed scroll** (Remmy). You pay for every use and get one try, so a scroll is judged by itself: 15 s of Paralyze, 30 s of Silence and 60 s of Invisibility stay. **No scroll gets better by lasting longer** (Remmy, decision 46: "If you need to buff with duration, don't do it; buff the gold cost or just do nothing.").
5. **Durations follow §5, like the spells and the potions** (Remmy). In short: Restore is instant (Healing takes 3 s; Remmy), regeneration 100 s, adventure 300 s, Resist Poison 600 s, one fight 60 s, one action 5 s (Detect, Telekinesis, Charm, Personality: talking and the map pause the game), and fear, frenzy, calm and Burden 10 s. The exceptions:
   - **Invisibility** 60 s; **Paralyze** and **Silence** keep their vanilla time (rule 4).
   - **Flameguard, Frostguard and Shockguard** 25 s (Remmy, 30 until decision 46). The spells of the same name last only 5 s since decision 32 (rule 4).
   - **Reflect and Spell Absorption** 30 s. The spells last 300 s and are weak since decision 37; the scrolls keep the strong, short version for one hard fight (rule 4).
   - **Uth's Hand of Heaven** 30 s and **Windform** 10 s of flight: 5 s takes you nowhere.
   - **Vigor** 2 per second for 300 s: it is for the road (Remmy). **Bloodfire** 60 s: it is for a fight.
   - **Damage over time** keeps its own time, and so do the exceptional (rule 10) and special scrolls.
6. **A scroll is 10 to 25% stronger than the spell it follows** (Remmy, decision 46). *Why:* a scroll is used up and has to be bought again, and it lets people without magic use spells. Spells stay better in every other way: cheaper to use, longer, and always with you. Then come the scrolls, then the potions, which "will need to be stacked to reach the effectiveness of a spell". So scrolls follow ESC's spells, not VARI's potions. The build stops if a scroll is weaker than every spell for sale with that effect, or more than 25% stronger than the next one below it (`tools/balance_checks.py`).
   - **A few cheap ones only match their spell or are weaker** (Remmy): most Barriers, Celerity (Quicksilver's 40 for 5 minutes) and Jump (both decision 47), the summoning scrolls, Ondusi's Unhinging and Galmes' Seal. Atronachs "are very powerful now, so the duration stays".
   - **Some effects can't be better,** such as Dispel 100% or Recall. They stay as they are.
   - **Damage** follows the first version of the rules for "all other damage" in §6.3, and stays that way (Remmy approved these numbers): fire burns on for 20% over 5 s, also if the hit already lasts, frost lingers for 10% over 3 s, shock doesn't. Poison is 1-3 per second for 30 s or more. The touch scrolls follow tier 2, the bursts tier 3, and only Black Death tier 4, so tiers 5 and 6 stay special to mages.
   - **Damage Health and Magicka, Absorb Health and Magicka, and Damage attribute** are instant.
   - **Exceptions** are listed in `tools/balance_checks.py`, each with a reason. Far stronger than their spell are the three weakness scrolls (200%, for half as long as before; Remmy), Red Death, Golnara's Eye-Maze, Reflect and Spell Absorption, the attributes and magicka for 60 s, Vaermina's Promise, the Black family, and Calm (85 instead of the spells' 30, so that it works). Restoring, the exceptional scrolls and Grey Death have numbers of their own.
   - **Same name, same job:** a scroll named after a spell does what that spell does. The Barriers are as strong as theirs (the first one 10% stronger), the -guards are 95% wards (but for 25 s), Hoptoad is Jump without Slow Fall, but weak and long (§7), Ulm Juiceda's Feather also has Jump, and Elevram's Sty is a gamble. Vigor is the exception: it restores fatigue for 300 s, which Remmy likes.
7. **What already works stays vanilla:** 20 ordinary scrolls keep their vanilla effect and only change name or price. The nine special ones (quest items and unique finds) are not in the plugin at all and keep their vanilla name. Texts, weights, shops and loot lists are not touched.
8. **No two scrolls do the same thing,** and none is a worse copy of another (the build checks the second part). The three vanilla pairs were split: Breva's Averted Eyes is the thief's Invisibility, Spelltwist is half Reflect and half Spell Absorption, and Windform is a 10 s dash.
9. **Three color families for attributes:** Grey drains 25 to 50 from a distance, 17 to 25% more than the spell for that attribute (plus 50 Fatigue), Red absorbs 25 by touch (plus 25 Health), Black damages 50 for good by touch (plus 50 Health). The second effect gives even Luck and Personality a use.
10. **Exceptional scrolls** keep their vanilla price: Windwalker, Summon Golden Saint, The Ninth Barrier, Greater and Supreme Domination. The last three were expensive without being powerful, so they got stronger. The Ninth Barrier is the ninth step of the Barriers: the Sixth is 60 and each step adds 10, so it is 90.
11. **Loot is worth less:** the 240 scrolls lying around the world lost 25% of their total value in the first rework, and about 5% more in 0.29.0.
12. **Compatibility:** a Book or Enchanting record is replaced whole, so another mod that edits the same scroll conflicts, and the last one loaded wins.

**Open**
- Creatures can't be tested in the engine, so the scrolls that calm, scare or command them are only tested on people.

## 17. Patches for other mods (2026-12-23)

The goal: the other mod's spells fit next to ESC's and stay what their authors made (INTENT §16). **Exceptions: Beware the Sixth House and More Deadly Morrowind Denizens.** The first follows ESC's design, with the ideas of the mod (decision 26). The second has its own order of rules, in number 9 (decision 33). So rules 1 to 5 don't apply to them. Decision 15 has the first patch, for Tamriel Rebuilt.

1. **The other mod's design comes first** (Remmy). *Why:* "since it is a patch, it should respect the original mod". ESC's numbers go in wherever they fit.
2. **No effect is added, removed or moved,** and its reach and area stay. Only magnitude, duration, magicka and the tag on the name change. The build stops if a patch breaks this.
3. **Damage stays the other mod's too.** Remmy's damage rules are "for vanilla damage spells only", so a spell that a mod invented gets no burn, no chill and no higher number, only ESC's cost. (Until 0.11.0 of the Tamriel Rebuilt patch, seven fire and frost spells had a burn or a chill.) Poison may get slower and longer. **"Poison+"** (Remmy): a spell that Remmy names becomes a potent poison: its poison and its other effect both last. So far Poison of Mephala (Tamriel Rebuilt), Bitter Coast and Corruptive Brush (Denizens).
4. **A gimmick is kept, and made clearer** (Remmy). A spell that is perfect stays perfect: the 95% cap (§4.6) is only for ESC's own spells. The price floor (§15.4) and the rule against worse copies (§3.4) also give way. The build lists those exceptions in the patch's script, each with a reason.
5. **Costs stay near the original's** (Remmy), "even if it means slightly nerfing the spell's raw power". *Claude's reading of "slightly":* about a quarter of the total at most, and about 15 magicka. Damage spells take the cost rule of §4.4 instead; Lifesteal costs 60 (24 in TR), because absorbing health is dear in ESC. Spells that blind, paralyze, make you invisible or give Sanctuary follow the formula of §4.4 with the mod's cost as C, as ESC's own do since 0.19.0 (decision 35).
6. **A patch is one plugin that needs both mods,** so the game refuses to start without them. It has no scripts and no edited files of the other mod (decision 14). *Why:* a small mod must stay easy to maintain.
7. **Say the implications before building** (Remmy): files, upkeep, risks and what gets lost.
8. **Search the other mod's scripts and dialogue** for every spell that changes, before it is built. A quest finds a spell by its ID or its effect type, so a patch never changes those.
9. **More Deadly Morrowind Denizens** (Remmy, decision 33). In this order; a later step wins:
   1. **Magicka costs** by §4.4, with the mod's cost as C. A buff, or a spell whose effects never changed, keeps an earlier, lower cost of the patch.
   2. **Harmful spells follow the balance guide** (§6.3): a spell that a mod invented keeps its own damage and effects, so there is no burn, no chill and no brake against repeating it. Enemies may paralyze you every 5 s: "it's because the mod author intended for it", Remmy says.
   3. **The poison treatment** for a spell that feels poisonous, acidic or putrid by its name, cost and effects: slow damage for a long time, with a second effect such as a weakness that doubles it.
   4. **Remmy's own reworks** come before everything: Bitter Coast, True Destruction, Ash Burn and Corruptive Brush.
   - **All else is as the mod's author made it.** Only slips are repaired, such as a shield that protected the player.
   - **The Creatures Add-On is part of the patch,** "even if the add-on is not active" (Remmy, decision 36). *Why:* loaded below ESC, it took ESC's spells from the undead, the Dremora and the Hungers. The undead keep ESC's version: "my mechanics are more dangerous for the player" (Remmy). Dremora, Dremora Lords and Hungers have the spells of both. The patch copies ESC's version of these creatures, so build it again when ESC changes one; the check stops if you forget.
10. **No patch needs the NPC spell script's table** (§1.5), because mods write their spells on the NPCs themselves. The build stops if a patch would take an auto-calculated spell away from NPCs.
11. **A creature that ESC changes too** has to be in the patch, or ESC's plugin would undo the other mod's version. The seven Ash Vampires and three ash ghouls are in the patch for Beware the Sixth House, built from that mod's version.
12. **Every patch has the same version as ESC** since 0.21.0 (Claude, after Remmy asked for patches that are "up to date"), also in the plugin's description. *Why:* you see at once that they belong together. A new version of ESC checks every patch against its new rules.
13. **A merged patch** (decision 28) is one plugin with the records of several patches. Its `about.json` names the parts and nothing else is written for it, so it can't differ from them. Two parts may never change the same record; the build stops if they do.

## 18. Installer and versions (2026-12-23)

1. **A folder per download.** `main/<name>/` is a complete version of the mod, and the player gets one. `patches/<name>/` is an extra for another mod, and the player picks any number.
2. **`about.json` in each folder** gives the name, description and files. The installer's pages come from it, so nobody edits the installer by hand.
3. **The installer suggests, it never decides** (decision 17). It has one page, with all patches, separate and merged (Remmy, decision 29).
4. **File names** (Remmy, decision 28): `[ESC] - [Every Spell Counts]` for the mod, `[ESC] - [patch name]` for a patch, with the brackets.
5. **Versions** have three numbers. Everything below 1.0.0 is a test version. ESC, the patches and the installer share one number since 0.21.0. It is written by hand only in `VERSION`; `tools/build.py` puts it everywhere else (decision 43). How to release is in the [README](../README.md#building).
