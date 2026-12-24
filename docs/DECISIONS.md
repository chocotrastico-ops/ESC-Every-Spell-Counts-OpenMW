# ESC - Every Spell Counts: decisions

Project-level decisions, each with its why and the alternatives that were turned down, so they aren't argued again. The design rules are in [DESIGN.md](DESIGN.md); Remmy's intent, in his own words, is in [INTENT.md](INTENT.md), which carries slightly more authority than both. Spell-level choices live in the design and the spell tables, not here.

Don't silently undo a decision while making an unrelated change. Record a new decision here instead.

## 1. Name: ESC - Every Spell Counts (2026-12-19)

The mod was called VSRI (Vanilla Spells Re-Implemented). Remmy renamed it before the testing phase.

*Why (Remmy):* "the name "VSRI." It's kind of odd. "VARI" … is passable… but "VSRI"? I think it would be a good idea to change the name to something more appropriate and better-sounding. This is my last real chance to do it…" He picked "ESC - Every Spell Counts", which states the mod's rule as a title: every base spell should be usable, useful and worth casting.

The plugin, the OpenMW script file and the source are all named after it (decision 6). Remmy renamed the GitHub repository to `ESC-Every-Spell-Counts-OpenMW` the same day (it was `Vanilla-Spells-Re-Implemented-Morrowind`; GitHub redirects old links).

## 2. Companion to VARI

ESC is a companion to [VARI — Vanilla Alchemy Re-Implemented](https://github.com/chocotrastico-ops/VARI-Vanilla-Alchemy-Re-Implemented-Morrowind). VARI is its foundation: durations follow VARI's categories, and a potion is generally a little weaker than a spell of the same level.

*Why (Remmy):* "Vari serves as the guide and template for these spells; the general principle is that a potion is typically 2–4 points "weaker" than a spell of an equivalent level—though this isn't always the case, as sometimes they are on par." The older plan of a strict shared tier table ("a potion is 25% of a spell") was dropped: "This is not 100% true; it is just a generalization to convey that potions are weaker than spells."

## 3. License: MIT

*Why:* Remmy wants his mods "100% free for anyone to do whatever they want with". The MIT license file is kept.

## 4. Auto-calc off on every spell, plus an NPC spell script (2026-12-17)

Every spell ESC changes has auto-calc turned off and uses a cost set by hand. (Until 2026-12-21 this covered every spell; see decision 8. Spellmaking prices changed in decision 9.)

*Why (Remmy):* "All spells will have 'automatic calculation' disabled; this means they will use the cost we set, rather than the cost derived from the formula (which simplifies everything). The spellmaking system remains as is for those who want to create overpowered spells, but the base spells will all now be useful."

**Consequence found in OpenMW's code:** auto-stat NPCs only receive spells that keep the auto-calc flag (`apps/openmw/mwmechanics/autocalcspell.cpp`). The check is in the engine's C++ and can't be switched off by a mod. Remmy confirmed it in game with a test ESP.

**Chosen fix:** an OpenMW Lua global script (`npc_spells.lua`) gives auto-stat NPCs their spells, using vanilla's own picking rules with vanilla's baked costs and record order, so the distribution stays exactly vanilla's.

*Why (Remmy):* "The idea, obviously, is for players to be affected by the negative spells." He also asked that the vanilla distribution be kept, so that "spells characteristic of certain enemies are still distributed as they were originally", and that the script be "as optimized and lightweight as possible, without compromising functionality".

**Rejected:**
- *Fixed-cost copies sold by vendors, vanilla records kept for NPCs:* edits 88 vendor NPC records, which any mod touching those NPCs would undo.
- *Removing never-picked spells from the table* (360 of 715 are never given to a vanilla auto-stat NPC): halves the table, but NPCs added by other mods could no longer receive them.
- *A precomputed spell list per NPC:* no runtime picking, but a 284 KB table, and NPCs from other mods, or changed by other mods, would get wrong or no spells.

The table stays one file in record order (the picking rules depend on that order), written with named fields for readability (Remmy's choice).

**Correction (2026-12-19):** "record order" must be the engine's load order: OpenMW keeps spells in the order the master files store them (`mwworld/store.cpp`). PR 1 took the order from tes3conv's JSON, which sorts records by ID, so 441 of 1,939 auto-stat NPCs would have got a different spell list from vanilla. The generator now reads the order from the ESM files themselves.

**Spells nobody designed by hand (replaced by decision 8):** the other 325 vanilla spells that had auto-calc on (NPC-only spells without damage, quest spells) also get auto-calc off, with their cost fixed at the value the vanilla formula gave them, and nothing else changed. *Why:* decision 4 is "auto-calc off on every spell", and the NPC script only works if the engine hands out no auto-calc spells itself; fixing the cost at the vanilla value keeps them exactly as they played. This is the same cost the NPC script bakes in, and the build checks both agree.

**Platform:** OpenMW is the official target; MWSE is secondary. Remmy: "if it doesn't work in OpenMW, the project is cancelled." An MWSE version of the script isn't written yet ("We'll leave the scrolls and MWSE for later").

## 5. The spell tables are the source; the plugin is built from them (2026-12-19)

Spell values are designed in Markdown tables, one per school plus the NPC and creature files. `tools/sync_spells.py` reads them, together with the three master files, and writes `ESC.json`; `tools/build_esc.py` turns that into the ESP.

*Why (Remmy):* "if I decide to edit all of this a month from now, I'll be looking at the .md files first, and only then the .esp files." The tables are what he reads and edits, so the plugin must follow them, not the other way round.

**The tables stay private**, in the project folder, not in this repository: they contain vanilla Bethesda data (the Vanilla column), and Remmy keeps editing them there ("The .md files containing the spells are exempt from this rule; we will continue to edit them here for convenience"). The cost of this: the sync step needs the master files, so CI can't run it. CI checks everything after it (rules, build, and that the committed ESP matches `ESC.json`).

**Safety checks in the sync:** each row is matched to its record by spell ID (a column added for this), each row's Vanilla column must still describe the master files' record, every effect is read back after writing, and a spell listed twice must have the same values both times. Any failure stops the build.

**Rejected:** *editing `ESC.json` or the ESP by hand* (two sources that drift apart, which is what happened to VARI's design doc); *keeping the table generators as the source* (they hold drafts, and re-running them erases hand edits to the tables).

## 6. One plugin, "ESC - Every Spell Counts.ESP", committed to the repository (2026-12-19)

The whole mod is one ESP, named in full "ESC - Every Spell Counts.ESP", with Morrowind.esm, Tribunal.esm and Bloodmoon.esm as masters. The script file is "ESC - Every Spell Counts.omwscripts".

*Why (Remmy):* "create the .esp file—naming it in full as "ESC - Every Spell Counts"—and I will merge it and download it directly from there." He downloads it from GitHub, so the built ESP is committed instead of left in a build folder (at the root until 2026-12-23, in `main/` since decision 17). CI rebuilds it from `ESC.json` and fails if the committed file is out of date. One ESP rather than one per school (an open question until then): Remmy asked for "the .esp file".

**Masters:** all three, because the tables cover Tribunal and Bloodmoon spells too.

## 7. Git-only workflow (2026-12-19)

Everything is edited through this repository, by branch and pull request; ESP files are never handed over in chat, and no new ESP is made until Remmy asks.

*Why (Remmy):* "from now on, we only edit via the Git repository. Please stop providing .esp files here; I will download them manually from the Git repository. Also, do not create any .esp files until I instruct you to do so. The .md files containing the spells are exempt from this rule."

## 8. Unchanged spells go back to pure vanilla (2026-12-20)

The plugin holds only the spells in the tables. The other vanilla auto-calc spells (297 now) are no longer in it, so they keep auto-calc on.

*Why (Remmy):* "I plan to do it anyway because I'm concerned about compatibility with other mods". Carrying records that changed nothing visible only created conflicts. There is no measurable performance difference either way.

**Consequence:** the engine hands these spells to auto-stat NPCs itself, and with ESC's spells out of its list it has room for more. 504 of 1,939 auto-stat NPCs know extra spells, about 12 each. *Remmy:* "If the problem is simply that the NPCs have more spells, I don't see that as a bad thing." The 3 auto-calc vendors may sell a few extra spells too.

**Script change it needed:** the NPC script stopped as soon as an NPC already knew the first spell on its list. With the engine giving spells too, 153 NPCs would have lost the rest, so it now checks every spell. `dev/engine_tests/` tests this in the real engine.

**Rejected:** *removing the extra spells by script* (more work per NPC, for something Remmy doesn't mind).

## 9. Economy by game settings and base costs, no scripts (2026-12-21)

Shop prices double (`fSpellValueMult` 20), spellmaking gold goes up (`fSpellMakingValueMult` 10; 30 since decision 11), and Paralyze, Absorb Health and Invisibility get higher base costs. Details in DESIGN.md §15.

*Why (Remmy):* "A large part of the balance is progression. We will indirectly nerf powerful spells". And: "It's not that they're overpowered—it's just that they're actually worth buying now."

**Rejected:**
- *A gold price per spell* (Remmy's first idea: keep damage spells cheap, make Paralyze and Silence cost thousands). A spell record has no gold field. It needs a replaced shop window in OpenMW or MWSE's `calcSpellPrice` event, and Remmy wanted no scripts for now.
- *Taking low-level spells off merchants:* edits vendor NPC records, which conflicts with any mod touching them (same reason as in decision 4).
- *Concealment at a doubled 180:* almost uncastable even at Illusion 100, so it is 120.
- *A stronger, dearer Sanctuary:* Remmy asked not to nerf it too hard, so only its costs went up a little.

## 10. NPC stats are worked out from the record, and tests run in the real engine (2026-12-22)

The NPC spell script computes each NPC's stats from race, class and level (a port of the engine's `autoCalculateAttributes` and `autoCalculateSkills`). It no longer reads them from the NPC.

*Why:* 17 vampires were missing 163 vanilla spells. The engine picks spells first; then the vampires' own scripts raise their stats (vampire abilities, and Restoration set directly). Our script read the raised stats and picked other spells.

The old offline check used a Python copy of the engine's rules with the NPCs' calculated stats, so it could not see this. `dev/engine_tests/` replaces it: it starts OpenMW 0.51 with and without ESC and compares all 1,939 auto-stat NPCs. It fails on the old script (17 NPCs, 163 spells) and passes on the new one.

**Rejected:** *subtracting the vampire abilities from the stats* (tried: 99 spells were still missing, because Restoration is not raised by an ability).

## 11. The 1.0 plan: every spell for sale has to work (2026-12-22)

Remmy made Claude project director for one plan and approved it as a whole. It changes 84 of the 359 spells for sale and one setting, and freezes the design until 1.0 is out. Running ESC in the real engine had shown spells that did nothing, two traps, and one spell family that broke fights.

- **Demoralize, Frenzy, Rally and Turn Undead work now.** They work like a switch (DESIGN §2.10), and vanilla's +5 almost never reaches it. Demoralize and Turn Undead are 85, Frenzy 55. *Why (Remmy):* "they sound a bit too powerful. I think they should be (just a little) useless. [...] Have them at 70-85% usefulness". The first draft (110 for 20 s) was the strongest these spells can be; 85 scares about 80% as many people. This replaces "the mind spells stay vanilla".
- **Burden is a short pin** (10-15 s instead of 30). An overloaded foe can't move at all, and enemies cast it on you too.
- **Vitality and Powerwell are no longer traps.** Vitality killed an NPC at 30 health when it ended; now it is smaller and lasts 300 s. Powerwell cost more than it gave; now it is a real loan.
- **Drain and Absorb attributes:** 20 for 60 s, at half the price or less. *Why (Remmy's own test):* "why would anyone use one of these spells instead of just casting a damage spell... twice?" This replaces "10 for 40 magicka".
- **Spellmaking gold × 30** (it was × 10, from decision 9). At × 10 a homemade spell cost half the gold of the shop's, against 70% in vanilla.
- **Blessed Touch can fail**, like every other spell for sale.
- **Two rules are checked on every build:** no spell for sale is a worse copy of another, and none costs over 1 magicka more than its homemade version (`tools/balance_checks.py`).

**Rejected:** *a Demoralize below 80* (it stops working on most animals and on all undead); *an MWSE version for 1.0*; *new spells, menus or scripts*.

## 12. Scrolls: a price for each job, and an effect you can count on (2026-12-22)

All 134 vanilla scrolls were audited in the game data and in the running engine. 102 get a new price and 99 a new effect; 21 stay fully vanilla. The rules are in DESIGN §16, and the reason for each scroll is in the table.

*Why (Remmy):* "The problem with scrolls is that nobody uses them and everyone sells them". The audit found two causes. Vanilla prices barely follow the effect: 51 scrolls cost exactly 112 gold, whatever they do. And about 38 scrolls were too weak, too short or too random to help, so a lower price alone would not save them.

- **Prices:** most ordinary scrolls cost 40-120 gold. The five exceptional ones keep their vanilla price.
- **The same durations as the spells and potions** (DESIGN §5, exceptions in §16.5). The first version had its own numbers (120, 180, 240 s). Remmy: "they don't follow the standard durations for my mods (spells and potions)".
- **The same strengths and personalities as the spells and potions** (DESIGN §16.6). The first version followed only the durations. Remmy: "The scrolls don’t follow the conventions used for other spells, aside from their durations." So 55 scrolls were corrected, and the build now checks it.
- **Restoring is instant, for scrolls and spells.** *Why (Remmy):* "that way, they would objectively be better than potions". So three spells change too: Veloth's Grace (20 health), Rest of St. Merris (100 fatigue) and Stamina (400 fatigue) give the same total as before, at once.
- **Healing is the scroll to carry:** 75 health at once for 50 gold (Remmy's numbers; it was 100 for 100 at first). Purity of Body healed 200 for 119, so it now heals 50 and cures everything instead.
- **A second look at the prices** (Remmy, 2026-12-22): Detect 10 gold, Mystic Finger 20, Summon Skeleton 25, water scrolls half price, the two scrolls that open locks twice the price. He gave no separate reason for these; about Healing he said "scrolls should be better than potions".
- **Paralyze, Silence and Invisibility keep their full strength.** Claude first wanted to nerf the first two, because ESC nerfed the spells. Remmy: "Just because a spell in the game has been nerfed, it doesn't mean that a scroll with the same magical effect should also be nerfed."
- **Nerfed on their own account:** Purity of Body, Manarape (about 225 magicka from any target, now 100) and the Black family (about 100 points of an attribute for good, now 50 plus some damage).

**Rejected:**
- *A price formula based on magicka.* Remmy: "Scrolls are single-use consumables, so why is Magika involved?" The draft would also have made 92 scrolls dearer.
- *50 gold for almost everything:* scrolls found in the world would lose about half their value, on top of ESC's doubled spell prices. Now they lose 25%.
- *Changing shops or loot lists:* conflicts with other mods (same reason as decision 9). So Healing is still not sold in Seyda Neen.
- *New texts that explain each scroll:* the item's tooltip already lists the effects.

## 13. Names start with a tag: school, function, target, reach, tier (2026-12-22)

Every spell and scroll in the plugin starts with a tag like `[DFiA1]`: **D**estruction, **Fi**re, **A**rea, tier **1**. `[RRF2]` is **R**estoration, **R**estore, **F**atigue. After it comes the vanilla name again. The rules are in DESIGN §8 and the letters in [SPELLS.md](SPELLS.md#how-to-read-a-name).

*Why (Remmy):* "The naming scheme fails to categorize spells by school and function. It's a total failure; my initial instinct was the right one—using tags like [DFRA I] (Destruction, Fire, Ranged/Area, Tier I)." And: "we need to use the fewest characters possible."

- **A digit instead of a Roman numeral**, without a space: `[DFRA I]` became `[DFRA1]`.
- **No R for ranged.** *Remmy's idea:* mark only touch. He worried that it would be inconsistent if only damage spells did it, so every school does. R stays for the few ranged spells that you would expect on yourself.
- **A second letter where two functions of a school start with the same one**: Da Damage and Dr Drain (Remmy), and by the same rule Fi Fire and Fr Frost. Claude added the reason that with a plain F the game's list would put Frost between Fireball and Fire Bite.
- **The target is in the tag** (Remmy, after the first version): "restore health [RRH], restore fatigue [RRF]". The first version wrote H for Heal and Re for every other Restore, and put the target in the name ("[DDaT] Luck Hex"). *Why (Remmy):* "the functionality of the tag is compromised just to save a character or two." So `[DDaLucT] Hex` now, and the vanilla name can stay as it is.
- **Shorter names where needed** (Remmy): "provided they retain the same or a similar meaning within the context of vanilla lore".
- **All scrolls except nine** get a tag, so 12 scrolls that stay vanilla otherwise are now in the plugin too. A list with half its scrolls tagged would be hard to read. The cost is 23 more item records in the plugin (those 12, plus 11 scrolls that only had a new effect), so ESC conflicts with more mods that edit scrolls.

**Rejected:** *"Fire II (RA) Greater Fireball"*, the old names (no school, and the effect written in full); *`[D-Fire RA I]`* (too long); *letters that aren't in the word*, like C for Frost and L for Drain (hard to learn).

## 14. No patch for Devilish Elemental Spells (2026-12-23)

A patch for this mod was built, merged (PR 11) and taken out again the same day. Remmy: "we can't maintain it without modifying 10 of its files—which is simply irresponsible for a small mod."

*Why it needed them:* Devilish's scripts run after every plugin and write their own names and numbers, so a plugin alone can't tag its spells or make them burn. Every new version of Devilish would have meant redoing ten files.

**For the next patches (Remmy):** "a straightforward approach, consistent with ESC". A patch "must require both of the involved ESP files to function".

## 15. A patch for Tamriel Rebuilt: ESC's numbers, TR's design (2026-12-23)

One plugin changes the 72 spells that Tamriel Rebuilt's vendors sell: 48 in `Tamriel_Data.esm` and 24 in `TR_Mainland.esm`. It has no scripts and replaces none of TR's files. The rules for this and later patches are in DESIGN §17, and Remmy's words in INTENT §16.

- **The original design comes first** (Remmy). The first draft gave weak spells and twins new effects, and capped the "perfect" spells at 95%. Remmy rejected both: "TR's design surpasses that of my mod". So ESC's caps, its price floor for strong effects and its rule against copies don't bind TR's spells.
- **Damage spells are the exception** (Remmy): fire and frost may get ESC's burn and chill as an extra effect.
- **Only the spells for sale** (Remmy). They are the ones a player compares with ESC's.
- **One plugin instead of two.** *Why:* TR always needs Tamriel Data, so one file is simpler to install and to maintain. *Downside:* people who use Tamriel Data for another mod, without Tamriel Rebuilt, can't use the patch.
- **Ignite Foe is Remmy's:** 0-4 for 60 s plus 1 for 65 s, so that the fire burns on for 5 s after the long hit. In the engine it dealt 185 damage, against 181 for TR's version.
- **A lower Slow Fall falls faster.** Seen in the engine: 10 falls about 2.8 m per second, 20 about 1.3 and 100 only 0.15. Any strength prevents the damage. That is why Slowfalling is 10 and Fuchon's Gentle Descent 20.

**Known costs:** a few TR spells are now better than ESC's own (Light that Holds against Medusa's Gaze, Spider's Crawl against Concealment), and Remove Enchantment is a twin of Dispel. TR's own people cast the new versions too. If a TR update changes one of these spells, the patch hides that change until the table is updated.

**Quests:** all of TR's scripts and dialogue were searched for the 72 spells. Three are used in quests (Dispel Magic, Dispel Other and Power of Oblivion), by their ID or their effect, and the patch changes neither.

**Left out:** about 69 spells of Tamriel Data that stand in for new effects, such as new summons, because its own scripts fill them in when the game loads (checked on 2026-12-23; they touch none of the 72); spells that only NPCs or creatures use; TR's 182 scrolls.

## 16. Patches for Beware the Sixth House and More Deadly Morrowind Denizens (2026-12-23)

Remmy asked for a patch for both mods and gave Claude full authority to finish them: "You have full authority to do whatever is needed […] If there's anything I don't like, I'll make adjustments at the end". So every choice below is **Claude's**, within the rules of DESIGN §17, and open to change.

**What they do.** Nobody sells these spells; they are cast by bosses and other enemies. The mods share 16 spells with ESC (14 and 2), so before, the wrong load order gave the bosses ESC's version of a spell instead of their mod's. A patch loads after both, so the order no longer matters. The rest is ESC's name tags and durations.

- **Strengths stay.** *Why:* the authors tuned these fights as a whole, and nobody here has played them.
- **Damage over time stays over time,** although ESC's own Damage Health is instant. *Why:* More Deadly Morrowind Denizens is slow on purpose, "giving you a chance to chug that Cheap Restore Health". And Dagoth Ur's Wrath would take up to 150 health in one moment.
- **ESC's durations** go in where they don't break an idea: drains and absorbs of attributes and skills at least 30 s, combat buffs 60 s, slow poison with the same total. (Since decision 19 not where that stops the enemy from repeating the spell.) Summons and bound gear keep their short times, because that is how one mage can call several creatures.
- **Burn and chill** only on a short hit of fire or frost. Fire that already lasts 5 s or has a second part of its own gets nothing extra.
- **"Always succeeds" stays** on boss spells. ESC removes it only from spells for sale.
- **Two repairs** in Beware the Sixth House. Its readme calls the Dispel of Dagoth Araynys a ward against debuffs, but at 1 it works 1% of the time; now it is 50, ESC's first step. The weakness of Dagoth Gilvoth's Wrath lasted 1 s; now 10 s (60 s until decision 19).
- **The NPC spell script and its table don't change.** Both mods write their spells on the NPCs themselves. The table is only for spells that the game hands out by itself, and the build now stops if a patch touches one that isn't in it.

**Known costs:** two more mods to follow. If one of them changes a spell, the patch hides that until its table is updated. Remmy tried the patches in game and says they work (2026-12-24): passed (user, no evidence).

**Permission:** neither readme says whether others may reuse its files. The patches hold only changed spell records, and the README names both mods. Ask the authors before a release on Nexus.

**Quests:** none of the scripts and dialogue lines of the three game files and the two mods names one of the 165 spells. The enemies' own scripts were not played.

**Left out:** the creature add-on of More Deadly Morrowind Denizens (8 spells; needing it would lock out everyone who doesn't use it), abilities, enchanted items, and the modular files of Beware the Sixth House.

**Rejected:** *one script per combination of mods* (Remmy's idea; the script already works from whatever is loaded, so all the copies would be the same); *a patch for Bloodmoon Rebalance or Tribunal Rebalance* (they share nothing with ESC; giving Tribunal Rebalance's vendors their lost spells would mean editing merchants, see decision 9).

## 17. A FOMOD installer, built by GitHub (2026-12-23)

Remmy asked for a FOMOD installer that GitHub builds on every update, with a folder for main versions and one for patches, and wants it as one more way to install: the separate files stay. The details below are **Claude's choice** under the same authority as decision 16.

- **`main/` and `patches/`.** One folder per version and per patch; the installer's pages come from the folders. *Why:* a new patch then needs no work on the installer. **Known cost:** ESC's files are no longer at the root, so everyone who uses the repository as a data directory has to change the path once.
- **No question while there is one main version.** A page with one answer only costs a click.
- **It suggests, it never decides.** A patch is ticked beforehand when the mod manager sees the other mod. No patch is blocked or installed silently, because managers don't always see every plugin.
- **The last page says to enable the `.omwscripts` file.** *Why:* it is the easiest mistake to make, and then about 520 NPCs lose their spells.
- **Every part has its own version:** the installer (`VERSION`), ESC and each patch (`about.json`). *Why:* a patch can change without a new ESC. The build stops if the README, the changelog or a plugin says something else.
- **Two downloads.** "Latest test build" is replaced after every merge, for Remmy's tests. A new number in `VERSION` makes a release that stays. **Known cost:** the repository is public, so every merge is public too. Before 1.0.0 both are marked as pre-releases.
- **0.9.0 for everything,** and 1.0.0 after Remmy has played it. *Why:* a test in the engine isn't a played game.

**Tested:** the build plays every combination of choices and compares the installed files with the originals. On 2026-12-23 the result was also checked against the FOMOD schema and with a second, independent program (pyfomod), and with an invented second main version and fourth patch. **Not tested:** a real mod manager.

**Rejected:** *writing the installer's XML by hand* (it goes out of date with the first new patch); *committing the zip* (every update would add a copy to the repository for good).

## 18. Poison: a threat to prepare for, not something to abuse (2026-12-24)

All numbers are Remmy's, except the ones marked (Claude), which Remmy approved with the list. The reasons are in INTENT §17.

| What | Before | Now |
| --- | --- | --- |
| Poison | 1/s for 30 s | 1/s for 15 s |
| Poisonous Touch | 1/s for 60 s | 1/s for 30 s |
| Dire Weakness to Poison | 50%, 35 magicka | 200%, 20 magicka (Claude: half of 35, rounded up) |
| Poisonbloom | tier 2, 40 magicka, area 10 | tier 3, 45, area 20 (Claude: the area) |
| Viperbolt | 45, area 10 | 50, area 5 |
| Deadly Poison / Toxic Cloud / Potent Poison | 45 / 60 / 70 | 50 / 65 / 75 |
| Cure Poison | 3 | 5 |
| Strong / Greater Resist Poison, Poisonguard | 15 / 25 / 40 | 10 (Claude: half, rounded up) / 20 / 25 |
| Bandit's Cure | didn't exist | cures the caster's own poison, 3 magicka, not for sale |

- **Why cheap poisons are weaker:** Remmy doesn't want poison to be abused; at 10 magicka it was the cheapest damage in the game (Claude's reading). A first draft of Claude kept their total damage and was rejected, because the point was the nerf.
- **Why Weakness 200% beats Resist Poison:** killing with poison should be possible, for two casts instead of one. **Known cost:** enemies know this spell too. 83 hostile people of the main game know it and a poison.
- **Why Bandit's Cure:** poison lasts long, so a player could poison an enemy and wait on a rock. Now many can cure themselves, about every 2 s if they have the magicka. A first idea with some resistance, and one that cured an area, were dropped: it "just" cures poison (Remmy).
- **Who gets it:** Restoration 20 or more (Remmy: "20 it is!"), no vendors (Claude: the script can't see who wanders, only who sells). That is 810 of the 3,040 people of the main game, about 270 of them hostile. At 20 the spell works at least 60% of the time.
- **Why by script:** the game has no other way to give a spell to many people without editing each of them. The script grew by a few lines; Remmy accepts it because it is needed.
- **Bigger areas** for spells of tier 3 and up (DESIGN §7). Remmy chose the Storms (35), God's Fire and God's Frost (40), Toxic Cloud (35) and Viperbolt (5); the rest is Claude's: Shockball, Greater Shockball, Lightning Bolt and Dire Noise 15, Shockbloom 20, Crushing Burden of Sin 25, Dire Earwig 30, Lightning Storm 35.

**Known costs:** Seryn's Gift, the same cure by touch, stays at 3 and is now cheaper than Cure Poison. A character who got Bandit's Cure keeps it in that save. The engine hands ESC's bigger areas to enemies too.

**Kwama Poison is vanilla's again** (0.11.1): 1-3 for 40 s, about 80 damage. Claude had made it 2 for 30 s, about 60, only to fit the pattern. *Why (Remmy):* "I don't like the nerf." It was the only poison of the main game that did less in total than in vanilla; the cost stays 10 (vanilla 12).

**Rejected:** *a cure for everyone* ("a bit broken"); *putting antidotes on enemies by script* (Remmy wants the script small).

## 19. Every enemy can cast its spells, and repeat them (2026-12-24)

Remmy asked for a check of every spell that enemies cast: "All creatures should be able to cast their spells." Claude's check found two kinds of problems. Remmy approved the list of fixes; the numbers are Claude's.

**Spells that were never cast**

| Who | Before | Now |
| --- | --- | --- |
| Centurion Spiders (5 in vanilla, 3 in Tamriel Rebuilt) | Poisonbloom costs more than their 20 magicka | They know Poison: 10 magicka, 15 damage |
| Goblin Grunt | Rapid Regenerate costs more than its 10 magicka | It knows Veloth's Grace: 5 magicka |
| Vermai (Tamriel Rebuilt) | Regenerate costs more than its 20 magicka | It knows Veloth's Grace |
| 14 Dagoths: Life Force | 0% chance | Always succeeds, for 5 s instead of 30 |
| Dagoth Odros and Dagoth Endus: their Wrath and Hand | 0% chance | Always succeed |
| Draugr: Eddard's Wrath | 0% chance for some, 28% for others | Always succeeds |
| Absorb Magicka [Ranged] | 0 to 2% chance. In vanilla nobody has the magicka; in Tamriel Rebuilt Lord Thelaro and Lord Mhas do | Always succeeds |
| 5 plaguebearers (Tamriel Rebuilt) | Their own diseases drain their magicka, some to 0 | Intelligence 80 to 110 instead of 50 |

- **Why weaker spells for weak creatures:** a spider that casts Poisonbloom would be a bigger threat than a spider should be.
- **Why Intelligence:** see DESIGN §9.5. Measured in OpenMW, eight copies of each plaguebearer: 62 to 100 magicka now, never less than their dearest spell. Healthy ones have 100.
- **Why Life Force is short:** at 30 s, a spell that suddenly works would drain up to 900 health.

**Spells that were cast too rarely.** ESC had given 24 enemy spells a longer side effect, and the enemy didn't cast the spell again until it ended (DESIGN §9.6). Their durations and the matching strengths are the original author's again, or as short as the rest of the spell: 2 in ESC (Gedna's Damage and Gothren's Gout), 3 in the patch for Beware the Sixth House, 12 in the one for More Deadly Morrowind Denizens and 7 in the one for Tamriel Rebuilt. ESC's burn and chill stay.

**Two more:** Rapid Regenerate costs 85 instead of 90, and Purify (Tamriel Rebuilt) has its random Sanctuary back, 10 to 30 for 20 s.

**Known costs**
- These fights get harder, some of them a lot: a boss that never used its spell now does.
- ESC now replaces six creatures and the Tamriel Rebuilt patch nine. If another mod changes the same creature, the one loaded last wins.
- The seven Tamriel Rebuilt spells are also for sale, so the player's version changes too. Most get a shorter side effect.
- Gothren can paralyze you again and again, as in vanilla. Each cast of ESC's own Gothren's Gout does 10 poison damage instead of 30. It turned up after the list was approved; Remmy chose vanilla's poison (2 per second for 5 s) over a longer pause between casts.

**Checked:** by calculation, every living creature of the main game, Tamriel Rebuilt and the two enemy mods can cast every spell it knows. In OpenMW, the changed creatures have the magicka. **Not tested:** the fights.

**Left alone:** the dead Centurion Spider (`centurion_spider_dead`) still knows Poisonbloom.

## Parked

- **Antidotes on enemies** (Remmy likes it, "save the idea for the future"): add antidotes to the game's potion list `l_m_potion`, one in four, without a script. By calculation about 17 of the 77 hostile people who carry that list would have one. Not tested.
- **Enchanting service, training, travel and merchant gold:** not part of the spell economy yet.

- **An MWSE version:** later (Remmy, 2026-12-19).
- **Open design questions** are listed in [DESIGN.md](DESIGN.md) §10.

## History

| Date | Entry |
| --- | --- |
| 2026-12-17 | Project started as VSRI; auto-calc decision and NPC spell script (PR 1). |
| 2026-12-19 | Renamed to ESC. The pre-design framework (old DESIGN.md and its 28 open questions) was replaced by the finished design; the questions are answered there. Decisions 5–7 added, decision 4 corrected (load order). |
| 2026-12-21 | Decisions 8 and 9 added; decision 4 narrowed to the spells ESC changes. |
| 2026-12-22 | Decision 10 added: vampire spell fix and engine tests. Decision 11 added: the 1.0 plan; it changes the spellmaking price of decision 9. Decision 12 added: scrolls. Decision 13 added: name tags. |
| 2026-12-23 | Decision 14 added: no patch for Devilish Elemental Spells, and the rule for patches. Decision 15 added: the patch for Tamriel Rebuilt. Decision 16 added: the patches for Beware the Sixth House and More Deadly Morrowind Denizens. Decision 17 added: the installer, and ESC's files moved to `main/`. |
| 2026-12-24 | Decision 18 added: poison, bigger areas and Bandit's Cure. Decision 16: the patches passed in game (user, no evidence). Decision 19 added: every enemy can cast its spells; it shortens some durations of decision 16. |
