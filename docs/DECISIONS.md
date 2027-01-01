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

**Chosen fix:** an OpenMW Lua global script (`npc_spells.lua`) gives auto-stat NPCs their spells, using vanilla's own picking rules with vanilla's baked costs and record order, so the distribution stays exactly vanilla's. (Since decision 21 only for people who sell spells.)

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

*Since 0.15.0 the files are called "[ESC] - [Every Spell Counts]" (decision 28).*

## 7. Git-only workflow (2026-12-19)

Everything is edited through this repository, by branch and pull request; ESP files are never handed over in chat, and no new ESP is made until Remmy asks.

*Why (Remmy):* "from now on, we only edit via the Git repository. Please stop providing .esp files here; I will download them manually from the Git repository. Also, do not create any .esp files until I instruct you to do so. The .md files containing the spells are exempt from this rule."

## 8. Unchanged spells go back to pure vanilla (2026-12-20)

The plugin holds only the spells in the tables. The other vanilla auto-calc spells (232 since decision 37) are no longer in it, so they keep auto-calc on.

**Narrowed by decision 37:** harmful spells that somebody casts or a trap uses are in the tables now, also when nobody sells them.

*Why (Remmy):* "I plan to do it anyway because I'm concerned about compatibility with other mods". Carrying records that changed nothing visible only created conflicts. There is no measurable performance difference either way.

**Consequence:** the engine hands these spells to auto-stat NPCs itself, and with ESC's spells out of its list it has room for more. 504 of 1,939 auto-stat NPCs know extra spells, about 12 each (about 15 since decision 21). *Remmy:* "If the problem is simply that the NPCs have more spells, I don't see that as a bad thing." The 3 auto-calc vendors may sell a few extra spells too.

**Script change it needed:** the NPC script stopped as soon as an NPC already knew the first spell on its list. With the engine giving spells too, 153 NPCs would have lost the rest, so it now checks every spell. `dev/engine_tests/` tests this in the real engine.

**Rejected then:** *removing the extra spells by script* (more work per NPC, for something Remmy doesn't mind). Decision 30 does it after all, because of which spells they are.

## 9. Economy by game settings and base costs, no scripts (2026-12-21)

Shop prices double (`fSpellValueMult` 20), spellmaking gold goes up (`fSpellMakingValueMult` 10; 30 since decision 11), and Paralyze, Absorb Health and Invisibility get higher base costs. Details in DESIGN.md §15. **Replaced by decision 45,** except for the idea that shop prices do the work: spellmaking is vanilla again.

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
- **Spellmaking gold × 30** (it was × 10, from decision 9; vanilla again since decision 45). At × 10 a homemade spell cost half the gold of the shop's, against 70% in vanilla.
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

*The idea of a tag stays. Its letters and symbols were replaced by decision 20, and the letters again by decision 44.*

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
- **Damage spells are the exception** (Remmy): fire and frost may get ESC's burn and chill as an extra effect. (Ended by decision 27.)
- **Only the spells for sale** (Remmy). They are the ones a player compares with ESC's.
- **One plugin instead of two.** *Why:* TR always needs Tamriel Data, so one file is simpler to install and to maintain. *Downside:* people who use Tamriel Data for another mod, without Tamriel Rebuilt, can't use the patch.
- **Ignite Foe is Remmy's:** 0-4 for 60 s plus 1 for 65 s, so that the fire burns on for 5 s after the long hit. In the engine it dealt 185 damage, against 181 for TR's version. (On 2026-12-26 Remmy chose TR's own 1-5 for 60 s again: "leave this vanilla".)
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
- **The last page says to enable the `.omwscripts` file** (gone since decision 29)**.** *Why:* it is the easiest mistake to make, and then about 520 NPCs lose their spells.
- **Every part has its own version** (replaced by decisions 35 and 43)**:** the installer (`VERSION`), ESC and each patch (`about.json`). *Why:* a patch can change without a new ESC. The build stops if the README, the changelog or a plugin says something else.
- **Two downloads.** "Latest test build" is replaced after every merge, for Remmy's tests. A new number in `VERSION` makes a release that stays. **Known cost:** the repository is public, so every merge is public too. Before 1.0.0 both are marked as pre-releases.
- **0.9.0 for everything,** and 1.0.0 after Remmy has played it. *Why:* a test in the engine isn't a played game.

**Tested:** the build plays every combination of choices and compares the installed files with the originals. On 2026-12-23 the result was also checked against the FOMOD schema and with a second, independent program (pyfomod), and with an invented second main version and fourth patch. **Not tested:** a real mod manager.

**Rejected:** *writing the installer's XML by hand* (it goes out of date with the first new patch); *committing the zip* (every update would add a copy to the repository for good).

## 18. Poison: a threat to prepare for, not something to abuse (2026-12-24)

All numbers are Remmy's, except the ones marked (Claude), which Remmy approved with the list. The reasons are in INTENT §17. *Since 0.12.0 Poison lasts 30 s and Poisonous Touch 60 s again, enemies no longer know Dire Weakness to Poison, and Kwama Poison is 1-2 for 60 s (decisions 21 and 24). Since 0.25.0 only Toxic Cloud has an area (decision 39).*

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

**Rejected:** *a cure for everyone* ("a bit broken"); *putting antidotes on enemies by script* (Remmy wants the script small).

## 19. Every enemy can cast its spells, and repeat them (2026-12-24)

Remmy asked for a check of every spell that enemies cast: "All creatures should be able to cast their spells." Claude's check found two kinds of problems. Remmy approved the list of fixes; the numbers are Claude's. *Since 0.12.0 Life Force and the Wraths and Hands of the Ash Vampires are new spells (decision 23), and Poison does 30 damage again (decision 24).*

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

## 20. New name tags: one letter per effect, and symbols (2026-12-24)

*The symbols and the reach stay. The letters were replaced by decision 44.*

`[DFiA3] Fire Storm` is now `[DF3+] Fire Storm`. The rules are in DESIGN §8, the letters and symbols in [SPELLS.md](SPELLS.md#how-to-read-a-name), and Remmy's words in INTENT §7. This replaces the letters of decision 13.

*Why (Remmy):* a tag must be short enough to read at a glance, and no two effects of a school may look the same. The symbols "add personality" and carry what the letters leave out.

- **Letters:** Remmy's rule, "prioritizing the more useful or common effect". Claude picked the letters, also the ones for skills, which the rule didn't mention: without them two different Wisdoms had the same tag.
- **Symbols:** `!`, `&`, `^`, `?`, `~`, `+` and their meanings are Remmy's. Claude's readings: `?` only for spells built as a gamble, because a third of all spells have some range, and `^` from 95%.
- **Better tier numbers:** Regenerate 3 and 4 instead of 1 and 2, Blessed Touch 2, Holy Touch 3, Saintly Touch and Word 4. *Why:* a higher number should mean a stronger spell.
- **Some names lost letters** to fit 31 characters: Ulms' Juicedaw's Feather and three curses.
- **Tried on all names first:** 97 effects, no school runs out of letters, no tag has more than 4 characters.

**Known costs:** some letters must be learned by heart (Y for Weakness to Frost). A tag shows only the main effect. Without a letter for the reach you must know the rule. Nobody has seen the symbols in the game's font yet.

**Rejected:** *parentheses around the symbols*; *`%` for a variable strength and `*` for a famous enemy's spell* (too many symbols); *`&` only for helpful spells* ("I made it unnecessarily complicated").

## 21. Enemies choose from a shorter spell list (2026-12-24)

*Since 0.25.0 this list only counts for enemies whose spells Bethesda chose by hand (decision 39).*

Whoever doesn't sell spells never knows these any more: the Burden and Weary spells, the strong Drain Fatigue spells, the five Dire Weaknesses, and Fire, Frost and Lightning Shield with their Strong versions. Sleep and Crushing Burden stay for Destruction and Alteration 65 or more (Claude's number; it was about 55). Spell sellers and the player lose nothing. The game picks other spells for the free places.

*Why (Remmy):* a poison should be "the very first spell they use", and some spells are only "unnecessary" or "obstructive". Claude had first blamed the nerf of poison. The real cause is how OpenMW chooses (DESIGN §2.16): a long weakness beats every attack, so enemies spent their magicka on it.

| People who can cast… | 0.11.0 | 0.12.0 |
| --- | --- | --- |
| a cheap or middling poison, and open with it: main game | 2 of 210 | 62 of 218 |
| … with Tamriel Rebuilt and the two enemy mods | 121 of 732 | 316 of 746 |
| a damage spell, but never do in 40 s: main game (vanilla 145) | 245 of 602 | 89 of 601 |
| … with Tamriel Rebuilt and the two enemy mods (vanilla 349) | 631 of 2,425 | 196 of 2,429 |

Calculated from the engine's rules with the spell lists read in the engine; not played.

- **By script**, like the rest of these lists: about 40 more lines. It also covers the 180 people of the main game with a hand-written list that has one of these spells, and people you already met in a save.
- **Checked:** no script or dialogue line of the main game or Tamriel Rebuilt needs an enemy who knows one of these spells.

**Known costs:** enemies hit harder and defend themselves less. 57 people of the main game also lose another spell or two, because the game's own rule for full lists swaps differently (Recall, Detect Creature, Shadow Weave and others). Many poison casters open with Blood Curse: Fatigue or Ghost Curse, because the new curses last 300 s; see decision 22.

**Rejected:** *a higher base cost for poison* (homemade poisons would cost eight times as much); *a rule per enemy type* (more script).

## 22. Curses last a fight, and the dead throw frost (2026-12-24)

35 curses, all except the three Ash Curses, follow Remmy's formula now, and 24 creatures got a spell to spend their magicka on. The rules are in DESIGN §9.7, and Remmy's words in INTENT §18.

*Why:* most vanilla curses were a small hit or a weak drain for 30 s, and the dead who cast them had hundreds of magicka and nothing else to do with it.

- **The frost spells of the dead** were replaced in decision 27.
- **Remmy's:** 300 s, attribute damage on impact with min = max(0, T − 2) and max = T, what each tier does, the frost spells of 1-5, and forgotten creatures too. Blood Curse in tier 3 and the 1 health per second of Dread Curse: Health as well.
- **Claude's:** the tier of each curse, the exact numbers, the costs, the two stronger frost spells, and which creatures were forgotten.
- **Blood Curse: Fatigue and Ghost Curse** got their own numbers from Remmy on 2026-12-25 (DESIGN §9.7).
- **People keep both** (until decision 29)**.** *Why (Remmy):* "It’s not a problem that they have them, but it *is* a problem if they cast them and then run out of mana." They don't: each is cast once per target, and by calculation one takes at most a fifth of the caster's magicka. Every creature that knows Ghost Curse can pay 20.
- **No script for the end:** Remmy wanted a curse to end with its caster. OpenMW already does that.
- **A fixed number per second** instead of 0-3, because OpenMW rolls a range again on every frame (DESIGN §2.15).

**Known costs**
- A tier 4 curse does 300 damage in its full time, a tier 5 curse 600. Killing the caster or Dispel ends it; running away doesn't.
- People can know curses too: 113 in the main game, 60 of them Blood Curse.
- **Tamriel Rebuilt casts curses on you by script in two places:** two doors in the Dulandos shrine (2 or 3 health per second, and no caster to kill) and one line of dialogue (Dread Curse: Luck, 2 per second). The old curses hardly hurt there. By calculation the new ones do 600 to 900 damage in 300 s, so you need Dispel or strong healing. A patch doesn't edit another mod's scripts (DESIGN §17.6), so this stays unless Remmy decides otherwise.
- ESC now replaces 31 creatures. If another mod changes the same one, the one loaded last wins.
- Tamriel Rebuilt's own undead, about 86 kinds, get the new curses but no frost: a patch doesn't add spells for flavor (DESIGN §17).
- A Nord is immune to frost.

**Left alone:** Winged Twilight, Ogrim, Scamp and Spriggan have magicka and no spell, but vanilla made them fighters.

## 23. The Ash Vampires and other big enemies (2026-12-24)

The seven Ash Vampires have 14 new spells. *Why (Remmy):* "These are supposed to be mini-bosses, but I didn’t even know they could cast spells—it’s just poor design." In the engine, three of the seven cast nothing at all from a distance.

- **Wrath** is a debuff for the whole fight with at least two effects, **Hand** is immediate damage (Remmy). Gilvoth's poison and weakness are Remmy's; the other themes and numbers are Claude's, with Remmy's full permission.
- **Hands are thrown** (Claude; they were touch). *Replaced by decision 25: they are on touch again.* *Why:* the brothers walk so slowly that they hardly ever reach you.

| Brother | Wrath, 300 s | Hand |
| --- | --- | --- |
| Araynys | Blind 25, Sound 25, Drain Willpower 25 | Health 40-60, Magicka 20-40 |
| Endus | Drain Speed 30, Weakness to Frost 50%, a Frost Atronach | Frost 40-60, then 2 per second for 3 s |
| Gilvoth | 1-2 health per second, Weakness to Poison 50% | Health 30-40, Absorb Health 15-25, Poison 10-20 |
| Odros | Drain Health 50, Drain Agility 30 | Health 60-80 |
| Tureynul | Weakness to Shock 50%, 3 fatigue per second | Shock 40-50 |
| Uthol | Absorb Luck 40, Absorb Magicka 1-2 and Fatigue 3 per second | Health 10-110 |
| Vemyn | Armor breaks 2 per second, Weakness to Magicka 50% | Health 35-45, Fatigue 40-60 |

- **Life Force, Ash Feast, Dagoth's Bosom:** Remmy's numbers (DESIGN §9.10). Life Force drained 5-30 for 5 s and cost 315; Ash Feast took 3 health; Dagoth's Bosom cost 90 magicka for "minor inconvenience".
- **Just enough Intelligence** for the Blighted Shalk (43), Dagoth Ralas (103) and the Plaguebearer Lich (110). Their diseases sometimes left them without the magicka for a spell.

**Known costs:** these fights are much harder, and nobody has played them. Wrath ends when the brother dies, not when you run away. Several Dagoths can each put a Life Force on you. With the Beware the Sixth House patch, the seven brothers keep that mod's own spells; only Ash Feast is the same.

## 24. Quirky spells, knockouts, Levitate and other corrections (2026-12-24)

| Spell | 0.11.0 | 0.12.0 | Who chose it |
| --- | --- | --- | --- |
| Weakness to Common Disease | also Weakness to Poison 25%, 15 magicka | only itself, 2 magicka | Remmy |
| Wearying Touch / Sleep / Exhausting Touch / Wild Exhaustion / Ordeal of St. Olms | 25 / 35 / 50 / 60 / 75 magicka, 30-60 s | 10 / 15 / 20 / 25 / 30 magicka; 10 s, Wearying Touch 50 for 30 s | costs Remmy, the rest Claude ("you balance them out") |
| Hand of Sleep, Exhaustion (not for sale) | 75, 165 magicka | 5, 10 | Claude, same reason |
| The six Grey scrolls | Drain Fatigue 100 | 50 | Claude, same reason |
| Levitate / Strong / Great | 10, 20 for 10 s, 30 for 30 s; 10 / 25 / 60 magicka | 25 / 50 / 100 for 5 s; 10 / 20 / 40 | duration Remmy, the rest Claude, as asked |
| Slowfall | 100 | 5 | Remmy |
| Poison / Poisonous Touch | 15 s / 30 s | 30 s / 60 s | Remmy |
| Kwama Poison | 2 per second for 30 s (0.10.0) | 1-2 for 60 s | Remmy: "same total damage range […] longer duration" |
| Shalk's Fire Bite | Fire 9-18, then 1 per second | Fire 3-6, then 1 per second | Remmy: "Leave the base damage as it was" |

- **Why Weakness to Common Disease shrank:** Remmy saw an NPC spend its magicka on it. It was meant as a quirky spell. This corrects how Claude read the rule "every spell has a purpose" (INTENT §2, DESIGN §3.4).
- **Why the knockouts are short:** below 0 fatigue a person is helpless, just like someone pinned by Burden, so they last as long as Burden.
- **Exhausting Touch is no longer a possible starting spell** (Claude). At 20 magicka almost every Destruction character would have begun with it for free; in vanilla nobody did.
- **Kwama Poison** has the least damage a whole number allows: 1 per second for 60 s is 60, vanilla's lowest is 40. In the engine a range per second mostly gives its low half, so expect 60-90.

**Known costs:** cheap poisons do twice the damage for the player too. Slowfall no longer lets you glide across a gap. Levitate can leave you in the air when it ends.

**Rejected:** *Slowfall 20* (Claude's idea); *50 gold for the Vitality scroll*, to match VARI's best regeneration potion ("vari is wrong here").

## 25. Wrath on target, Hand on touch (2026-12-25)

The seven Hands of the Ash Vampires go back from ranged to touch, in ESC 0.12.1. *Why (Remmy):* "logically, the "Hand" spells should be "on touch," while the "Wrath" spells should be "on target."" Wrath is a curse of 300 s, "cast once at the start of the fight", and Hand is "their primary damage-dealing" spell. Throwing them was Claude's choice in decision 23, not Remmy's.

- **Only the reach and the name tags change.** Damage and costs stay. All Wraths were already on target.
- **Known cost:** the brothers have Speed 4. Whoever keeps away from them only meets their Wrath, so archers and mages have it easier again. Claude suggested Speed 50 for all seven (about as fast as a player walks); done in decision 26.
- **The patch for Beware the Sixth House** doesn't change: its own Hands are already on touch. (Decision 26 replaces them.)

## 26. The Sixth House: ESC's design comes first (2026-12-25)

*Remmy:* "I want the design spirit of ESC to supersede that of these two mods in the patch", about Beware the Sixth House and More Deadly Morrowind Denizens. And about the first: "I want this to supersede the original mod—or perhaps create a hybrid that incorporates my own rules alongside some elements from "Beware the Sixth House."" Remmy went through every spell and approved all changes, and chose to build them in the patch and in ESC. This replaces decision 16 for Beware the Sixth House. More Deadly Morrowind Denizens followed in decision 27. Tamriel Rebuilt keeps the old rule.

- **The Ash Vampires have the same 14 spells and the same Speed with and without the mod.** Wrath and Hand keep the roles of decision 25.
- **Remmy's numbers:** everything in Hand of Uthol; Luck 1-100 and fatigue 1-3 in his Wrath; 2 s of paralysis for Vemyn's Wrath and Hand; fatigue 1-3 in Wrath of Odros; Weakness to Shock 100 and Strength 1-5 for Tureynul; Burden 200 for 5 s in Dagoth's Fury.
- **Claude's suggestions, approved by Remmy:** the ideas taken from the mod (Araynys's Dispel, Gilvoth's Silence, the fatigue of Odros and Vemyn), the numbers of Wrath of Dagoth and Dagoth's Desire, the ghouls' new spells, and Speed 50.
- **Speed 50.** *Why:* with Speed 4 (17 units per second, by calculation) a touch spell hardly ever reaches a player, who walks about 150 and runs about 340. At 50 the brothers do about 153. So you can't walk away, but you can run.
- **Dagoth Ur keeps all seven Wraths** that the mod gives him in the last fight. If that is too much in play: only those of Araynys, Uthol and Vemyn.
- **Eleven ash ghouls** get a ranged spell that the mod's other ghouls already use. *Why:* they had 300 to 500 magicka and only Ash Feast, a touch spell that works for 30 s.
- **One-time damage is written as 0 s** in these spells, so the game really rolls it (DESIGN §2.15).

**Known costs:** ESC now changes the seven brothers themselves, and the patch 19 creatures. Another mod that changes one of them conflicts: the last one loaded wins. Whoever keeps running is still safe from every Hand. After his Wrath, Tureynul's Hand does 80 to 100 health. Dagoth's Fury can be repeated about every 7 s (by calculation), so a Dagoth can pin you for most of a fight. The vampire Kjeld also casts Wrath of Uthol. Nothing of this has been played.

## 27. Remmy's damage and cost rules, and spells for the dead (2026-12-26)

*Since 0.26.0 the damage spells for sale have their own six tiers. The rules here still hold for the spells that nobody sells (decision 40).*

For ESC 0.14.0 and two patches. The rules are in DESIGN §4.4, §6.3, §9.3, §9.7 and §17, Remmy's words in INTENT §18 and §19. Remmy read one list of all changes and answered "YES TO EVERYTHING; I approve your changes, and I trust your judgment—make whatever changes you deem necessary."

**What went wrong before.** Claude had added a rule of its own, "enemy spells are never weaker per magicka than the sold ones". It raised 18 enemy spells by up to 60%, Remmy saw odd numbers in the game files and asked why. That rule is removed, and those spells follow the same rules as all others. The lesson: a rule that changes numbers needs Remmy's yes, even inside a rule that Remmy approved.

- **Damage** (Remmy): vanilla's numbers with a small buff per element, nothing for spells that already last or that deal several kinds of damage. Poison is a rework with its own formula. Absorb Health is weaker and dearer.
- **Cost** (Remmy): lower above 30 magicka, for every spell that ESC didn't redesign. Also 33 spells that don't deal damage, mostly summons and bound items.
- **Remmy's own numbers:** Poison and Poisonous Touch for 5, Hand of Vivec (vanilla's numbers for 90), Vivec's Wrath, Bitter Coast, True Destruction, Ash Burn, Poison of Mephala, and the weakest spells of the ghosts and bonewalkers. Remmy left Ignite Foe as Tamriel Rebuilt made it.
- **Claude's choices, approved with the list:** Greater Shockball 20 and Black Hand 5 magicka, Lifesteal 60, one real roll for Wild Shockbloom, health 10-20 in Vivec's Wrath, the numbers of the stronger spells for the dead, their magicka and names, and nearly all numbers in the Denizens patch.
- **More Deadly Morrowind Denizens: ESC's design comes first** (DESIGN §17.9). This replaces decision 16 for that mod.
- **Tamriel Rebuilt keeps its own damage.** Remmy's buffs are "for vanilla damage spells only", so the burns and chills of decision 15 are gone.

**Changed while building** (Claude)
- **The base cost of Absorb Health stays 24.** The list said 27, so that a homemade copy wouldn't be cheaper. That was a mistake in Claude's calculation: OpenMW's spellmaker charges 54 for a copy of the 30-magicka spell. 27 would only have slowed down the recharging of enchanted items.
- **Archmage Wardrobe has no Bound Gloves.** With the new Shield it had nine effects, and the game allows eight.
- **Summon Skeleton 30** (Denizens) is called Summon Skeleton, because the 30 was its old time.

**Known costs**
- Many enemies hit less hard than in 0.13.0: Hand of Vivec 806 to 600, Wrath of Vivec 267 to 200, Shockbite 126 to 85.
- Deadly Poison by touch goes from 240 to 450 damage in all.
- Undead of level 5 and up are clearly more dangerous until their magicka is gone.
- Deadly Poison and Potent Poison at range, which only enemies cast, are the same spell now, for 70 and 100 magicka.
- Shockbloom (30 magicka) is a bit worse than Lightning Bolt (25). 25 for both was tried: then Tamriel Rebuilt's Lightning would be a worse copy of it.
- Skeletal Minion and Least Bonewalker cost as much as a scamp now, 30.
- A Poison of Mephala is cast once in 120 s, because an enemy waits for its spell to end.
- The Denizens' curses of 300 s add up if you fight several of them.

**Not decided:** spells for the undead that Tamriel Rebuilt adds, ranged spells for ESC's own ash ghouls, and the cost rule for the other spells of the Tamriel Rebuilt patch. **Not tested:** the fights.

## 28. Antidotes, file names and merged patches (2026-12-26)

For ESC 0.15.0. Remmy asked for these three things, read the implications and said "ok go". Remmy's words are in INTENT §17 and §20.

**Antidotes: 3 gold, weight 0.1** (Remmy's numbers). Remmy gave no reason; *Claude's reading:* it fits the older wish that the player "buys potions, and prepares for poison".
- **The two Spoiled antidotes cost 1** (Claude, approved): at vanilla's 10 they would be dearer than the good one. They get the weight of 0.1 as well, because they cure poison too.
- **The picture stays vanilla's for now.** Remmy wants "perhaps a special bottle" if one fits. Claude's candidate is the Telvanni Bug Musk bottle, which no other vanilla item uses, but Claude can't see the game's pictures. Remmy decides after looking at it.

**Known costs:** poison is a smaller threat when its cure costs 3 gold, and the Cure Poison spell (100 gold) is less worth buying. **VARI changes the same three potions** (50, 5 and 5 gold, weight 1): the last one loaded wins, so ESC has to come after VARI. VARI itself doesn't change. The spoiled antidotes that Tamriel_Data adds stay at 10 gold.

**File names** (Remmy): "[ESC] - [Every Spell Counts]" and "[ESC] - [*patch name*]", with the brackets. The `.omwscripts` file follows (Claude, approved), so that both stand together in the launcher. The folders in `main/` and `patches/` keep their names, so data paths stay right.

**Known costs:** everyone has to remove the old files and enable the new ones once, and patches of 0.12.0 and older don't work with the renamed ESC. By OpenMW's code, an old save asks whether to load without the old file name; not tried.

**Merged patches** (Remmy): one for More Deadly Morrowind Denizens and Beware the Sixth House, one for all three. They are built from the separate patches, which stay, and hold the same records. *Why built and not written:* a second source would drift apart from the first. **Known cost:** the game doesn't start if one of the mods is missing. The installer asks first: separate or merged.

**Tested:** the game loads the new names, and shows the new prices and every spell of the merged patches (OpenMW 0.51, engine tests). **Not tested:** the installer's new page in a real mod manager.

## 29. Curses for the dead and the Daedra, and a shorter installer (2026-12-26)

For ESC 0.16.0. Remmy: "A problem I've detected: curses", after seeing that 113 kinds of people cast them. Remmy went through a draft, changed five numbers and said "ok go". The words are in INTENT §18 and §20, the rules in DESIGN §9.7.

**People get no curses** (Remmy: "take out all curses from the script table"). The 38 curses, with the three Ash Curses, are gone from `npc_spell_data.lua`. The tool that makes the file leaves them out, so they don't come back. This replaces "people keep both" of decision 22.
- **99 of the 113 lose them all.** Their places go to other spells, mostly damage: Frost Storm, Greater Shockball, Strength Leech. No spell seller changes in the main game.
- **14 keep theirs,** because the game's own files give them the curse: the Ordinators, Melvure Rindu, Seanwen and others.
- **People met in an older save lose theirs too** (Claude proposed it before the go). The game stores the spells that the script gave, so `npc_spells.lua` takes them away, only from auto-stat people. None of those has a curse of their own, also in Tamriel Rebuilt.

**The undead and the Daedra get them** (Remmy: "Distribute the curses appropriately"). 40 creatures get one more. The choice of who gets which is Claude's, approved. Every curse has a caster now.

**The numbers** (Remmy: "fix the numbres balance nerf/buff logicaly per tier"). Remmy's: Blood Curse 5 magicka and 1 per second, Grave Curse: Agility 1, Curse Fatigue 1-2, Dread Curse: Fatigue 2-4, and Magicka curses take magicka. Claude's, approved: Grave Curse Speed, Intellect, Health and Fatigue at 1 per second, Curse Endurance at fatigue 1-2, Dread Curse Intellect and Magicka in tier 5.

**Known costs**
- **Daedra are harder.** Most plain Curses take 1 health per second, up to 300. The curses of two enemies add up.
- **Summoned Daedra curse too,** the player's and the enemy's.
- **ESC changes 71 creatures** (was 38). If another mod changes the same one, the one loaded last wins. No clash with the three mods that have a patch.
- **Tamriel Rebuilt:** 58 of its people and creatures have Blood Curse in their own list and cast the weaker version. Its own undead and Daedra get no new curse. The people who get their spells from the script lose their curses.
- Fatigue 1 per second is gentle, because fatigue comes back faster than that.

**The installer has one page** (Remmy: "add al patch options on the first page and no "do this" page as is not necesary"). It replaces the first question of decision 28 and the last page of decision 17. **Known costs:** nothing stops you from ticking a merged patch and its separate ones together. By design that is harmless, because they hold the same records, but it wastes two plugins; the merged ones say so. The reminder to enable the `.omwscripts` file is now only in the README and in `Read me first.txt`.

**Tested** in OpenMW 0.51: nobody gets a curse from the script, people who already had one lose it (a stand-in for an older save), and all 71 creatures have the magicka for every spell they know. **Not tested:** real fights, a real old save, and the installer in a real mod manager.

## 30. No odd spells for enemies, and a Blind that threatens (2026-12-26)

*Since 0.25.0 enemies get their spells from ESC's own table, which replaces the rule here, the exceptions and the special case of Blind. The Blind spells and the two cures by touch stay as decided here (decision 39).*

For ESC 0.17.0. Remmy asked to review the spells that enemies get, for "any unusual ones that probably shouldn't be there", then chose this rule and asked for care: "Make no mistakes." The words are in INTENT §8, the rules in DESIGN §7 and §9.8.

**The cause:** the odd spells hardly come from the script. The game itself hands out the 273 spells that ESC leaves vanilla (decision 8), and without ESC's own spells to compete with, it reaches for the worst. In vanilla 2 enemies know Slave Belt (Dispel 5%), with 0.16.0 it was 297.

*Why it matters:* the number of spells is no problem (Remmy, decision 8), but OpenMW rates many of these above a real attack (DESIGN §2.16). A drain of a skill outranks Greater Fireball, and Red Despair, which takes 6 Willpower for 5 s, was, by calculation, cast by half of those who knew it.

**The rule:** auto-stat enemies keep what the script picks by vanilla's rules. What the game adds goes, with four exceptions. Claude judged each of the 103 kinds of extras:

| Extra | How many had it | Verdict |
| --- | --- | --- |
| Troll's Blood, Strong Heal Companion | 179, 43 | **stay**: they heal the caster, and for 130 enemies they are the only healing |
| Shard, Ghost Guard | 86, 176 | **stay**: a cheap ranged attack, and a ghost for 30 s |
| Bone Guard | 153 | goes: a skeleton for 10 s, and 151 of the 153 have a better summon |
| Ironhand, Red Despair | 151, 170 | go: they were cast instead of real damage. Remmy had already kept such fatigue spells for sellers (decision 21) |
| Fierce Fire, Frost and Shock Shield, Shock Shield | 249 to 281 | go: the small versions of the shields that decision 21 took away |
| Dispel 5% (Slave Belt, Self Dispel, Touch Dispel) | 258 to 297 | go: they nearly always fail |
| Weakness to Blight, Corprus and "Corpus" Disease | 235 to 268 | go: never cast |
| Weak drains of attributes and skills | 1 to 138 | go: long and weak, so they come before damage |
| Great Open, Great Heal Companion, Frenzy, Calm, Resist, Fortify and the rest | 1 to 285 | go: never cast in a fight |

- **Thirteen go even if vanilla's rules pick them:** Test Spell, the three Dispels, the four small shields, the three weaknesses, and Absorb Luck and Absorb Willpower [Ranged], which both absorb Agility by Bethesda's mistake. They leave after the picking, so no other spell loses its place.
- **Cures by touch** (Seryn's Gift, Cure Poison on Touch) are for sellers only. *Seen in the engine:* a poisoned enemy with only one of these casts it again and again, on its opponent, and stays poisoned. An enemy who also knows Bandit's Cure uses that.
- **Never taken away:** a spell that ESC changed and another mod's script teaches (Krieps in Tamriel Rebuilt learns Poisonous Touch), and the spells of a race.

**Blind** (Remmy: "a genuine threat to the player"). Two vanilla spells have this name. One blinds the caster, by 10% for 10 s; the other hits by touch, 20% for 10 s. Both are 40% for 30 s now, for 15 magicka, and the first is thrown at you. The numbers are Claude's. *Why:*
- **40:** by the engine's formula, a player with weapon skill 50 and full fatigue hits an enemy with 15 evasion about 65% of the time, and 25% when blinded. With skill 90 it falls from 100% to 75% (Agility 50, Luck 40). The sold ones by touch are 50 for 25 magicka and 20-60 for 15.
- **30 s**, like ESC's other Blinds, so an enemy casts it once per half minute. *Seen in the engine:* six of six cast it on the player first, then went on with other spells.
- **Ranged,** because a mage who has to touch you walks into your sword.
- **Who:** auto-stat enemies with Illusion 40 or more who aren't vendors, 149 in the main game, vampires among them. The game had given the useless one to 174. Without this rule nobody would get it, because the game doesn't hand out a spell that ESC changed.

**Known costs**
- 510 kinds of people in the main game lose about 10 spells each, also in an older save.
- **Tamriel Rebuilt:** 1,545 kinds of its and the main game's people lose about 9 each, 382 know Blind, and 81 with a hand-written list lose a cure by touch. Five of its people end up without a spell, because all they had was the three Dispels of 5%. In the main game nobody does.
- **Harder enemies:** Blind hurts warriors and archers; a mage only sees less. Cure: Dispel, or kill the caster. It can be resisted in part, and a thrown spell can miss.
- By calculation, enemies cast damage spells about as often as before: the odd spells go, and Blind takes some of the time. Poison still comes first for 187 of the 196 who know a cheap one.
- 17 people with a hand-written list lose Seryn's Gift. Five others with a hand-written list keep Blind, which now hits you.
- Arara Uvulas teaches the player the Blind by touch, so that reward is better too.
- In an older save, about 37 people below Illusion 40 keep the Blind that the game gave them.

**Rejected:** *a list of all odd names* (about 45 more names, and others would take their places); *Blind left to the game* (it would cost 60 magicka or more); *a Blind for everybody*.

**Tested** in OpenMW 0.51, with all 3,040 people of the main game and 12,784 with Tamriel Rebuilt: nobody loses a normal spell of vanilla's by this rule, except a few that do nothing in a fight, such as Great Open. Enemies cast Blind on a player with a weapon in hand. The test had to put the Blind on the player itself, because bolts hit nothing without the game's models. **Not tested:** real play, a real old save, how dark the screen looks.

## 31. Sound and Silence cost what they did in vanilla (2026-12-26)

For ESC 0.18.0. While playing 0.17.0, Remmy met Melar Baram, who failed Earwig again and again, and then said: "My original nerf to sound and silence was unjustified." The words are in INTENT §13, the rules in DESIGN §7.

| Spell | Until 0.17.0 | Now | Cost in vanilla |
| --- | --- | --- | --- |
| Noise | 5-15 for 30 s + 20 for 5 s, 10 ft, cost 5 | 15-20 for 30 s, cost 5 | 4 |
| Cruel Noise | 10-30 + 40, 10 ft, cost 20 | 25-30, cost 10 | 12 |
| Dire Noise | 20-60 + 80, 15 ft, cost 30 | 35-40, cost 15 | 35 |
| Earwig | 5-15 + 20, 20 ft, cost 10 | 10-15, 25 ft, cost 5 | 6 |
| Cruel Earwig | 10-30 + 40, 20 ft, cost 25 | 20-25, 30 ft, cost 10 | 9 |
| Dire Earwig | 20-60 + 80, 30 ft, cost 40 | 30-35, 35 ft, cost 15 | 13 |
| Wild Earwig | 5-60 + 20-80, 20 ft, cost 30 | 5-50, 27 ft, cost 15 | 17 |
| Silence | 10 s, cost 25 | 10 s, cost 15 | 15, for 5 s |
| Far Silence | 20 s, cost 50 | 20 s, cost 30 | 30, for 10 s |

- **Who chose what:** the Sound numbers are Remmy's. The costs, and that only Earwig has an area, are Claude's, approved by Remmy.
- *Why one effect:* two effects that add up reached 140%, which shut every caster down for 5 s.
- **Dire Noise costs 15, not vanilla's 35,** because Dire Earwig did the same for 13 in vanilla.
- This replaces the Sound part of the earlier design ("a second, more powerful noise effect") and Remmy's dearer Silence of 2026-12-21.

**Known costs**
- **Silence breaks the gate for strong effects** (at least 25 magicka, DESIGN §15.4): it is an accepted exception now.
- **Spellmaking doesn't change,** so a homemade Silence or Sound costs much more than these.
- **Enemies get the cheaper Silence too.** By calculation, of the 114 kinds of enemies in the main game who know Sound or Silence, 32 silence a player who has a spell ready within 30 s (18 before). They cast damage spells as often as before.
- **Melar Baram still prefers Earwig to Firefist** when you have a spell ready, and it works 31% of the time (was 25%): his Illusion is 10. Asked, not decided: should enemies forget spells that they fail more than half the time?

**Tested** in OpenMW 0.51: every spell and scroll can be cast, and the spells that people know didn't change. **Not tested:** real play, and enemies who cast these spells in a fight.

## 32. Illusion at vanilla's costs, and wards for one moment (2026-12-26)

For ESC 0.19.0. It began with a list of people who can't cast the spells that Bethesda gave them. Remmy: "I feel it's only a problem if it was intentional for those NPCs to cast those spells and they can no longer do so because of ESC." By that rule almost all of it was Bethesda's own doing. What ESC had caused was mostly dear Illusion spells: "which didn't actually need a nerf; I just freaked out".

| Spell | Until 0.18.0 | Now | Cost in vanilla |
| --- | --- | --- | --- |
| Brevusa's Averted Eyes | 20 | 10 | 10 |
| Invisibility | 60 | 30 | 30 |
| Concealment | 120 | 80 | 90 |
| Hide | 80 | 40 | 30 |
| Sotha's Grace | Sanctuary 1-20, cost 10 | 10, cost 3 | 3 |
| Sanctuary | 20, cost 25 | 25, cost 15 | 15 |
| Father's Hand | 5-40 for 30 s, cost 20 | 5-25 for 60 s, cost 5 | 5 |
| Crying Eye | Blind 20 at range, cost 5 | 25 by touch, cost 2 | 2 |
| Alad's Caliginy | 50, cost 25 | 50, cost 30 | 30 |
| Erelvam's Wild Sty | 20-60, cost 15 | 5-75, cost 10 | 10 |
| Paralysis | 5 s, cost 25 | 3 s, cost 10 | 10, for 5 s |
| Medusa's Gaze | 15 s, cost 75 | 8 s, cost 40 | 45, for 15 s |
| Flameguard, Frostguard, Shockguard | 95% for 30 s, cost 75 | 95% for 5 s, cost 7 | 90 |
| Poisonguard | 95% for 600 s, cost 25 | 95% for 5 s, cost 3 | 90 |
| Magickguard | 50% for 300 s, cost 45 | 95% for 5 s, cost 4 | 30 |

- **Who chose what:** the rule for the costs, Sanctuary, the sold Blind spells and the wards are Remmy's. Hide at 40, and the 3 and 8 s of the paralysis, are Claude's, approved by Remmy.
- **Not changed:** Silence (the rule gives the same cost), Sound ("i made a mini rework of the families"), Demoralize and Frenzy (the rule would sell them for 3 or 4), the enemies' own Blind, the curses, and the base costs for spellmaking.
- *Why the wards changed:* "nobody use them". "now the funtion of the spell is or stop a especific spell or pass a especific obsta like a lava river o a trap". It can't help with lava: that is a script that takes 20 health per second (seen in OpenMW's code). An idea of 200% for Poisonguard was replaced by 95%, so §4.6 holds.
- **Scrolls:** Flameguard, Frostguard and Shockguard keep 30 s, because a nerfed spell isn't a nerfed scroll. Elevram's Sty follows its spell (5-75), and Baleful Suffering's Blind goes from 20 to 25, the strength that the spells have now (Claude).

**Dropped on the way**
- *The cost rule for all spells* that aren't for creatures. Remmy: "ignore that".
- *Cheaper Barriers and Absorb Attribute spells.* The people who fail these failed them even more in vanilla.
- *200% resistance, or 75% for 20 s,* for the wards.

**Known costs**
- **Strong effects are cheap to buy now.** The gate of 25 magicka (DESIGN §15.4) has more exceptions.
- **Homemade copies stay dear:** a homemade 30 s of Invisibility costs about twice the sold one.
- **Enemies profit too.** By calculation, nobody in the main game fails Medusa's Gaze or Sanctuary more than half the time (seven people did).

## 33. The Denizens keep their author's design (2026-12-26)

For patch 0.14.0. It replaces the rule of decision 27 that ESC's design comes first in the patch for More Deadly Morrowind Denizens.

Claude had given the paralysis spells a small drain of 30 s, so that an enemy waits before repeating them. Two things were wrong with that. A drain belongs to Destruction, and a spell counts as the school its caster is worst at, so Paralysis failed far more often than in the mod (Bodean: 94%, then 49%). And it went against the mod. Remmy: "That goes directly against the principle of "respecting the original mod's design" [...] If an NPC has a paralysis effect, it's because the mod author intended for it to paralyze the player every 5 seconds, and that's perfectly fine."

Remmy's order of steps, "a complex, intellectual, and creative design process", is now DESIGN §17.9. What it gave for the 147 spells:

| Group | Spells |
| --- | --- |
| Remmy's own reworks, no change | 4 |
| The poison treatment: Corruption, Brainrot | 2 |
| The mod's effects with a small repair: Regency (ranged), Storm Armor, Repast | 3 |
| The mod's effects again, cost by the rule | 63 |
| Buffs and summons: the mod's effects again, cheaper where the patch was | 36 |
| Had the mod's effects already; one is cheaper | 39 |

- **Corruption** is Weakness to Poison 100 and Poison 1 for 150 s, 300 damage in all. **Brainrot** is Poison 1 and Damage Magicka 1 for 75 s. Remmy let Claude judge which spells feel "poisonous, acidic, or putrid".
- **Slough** sounds like rotting skin, but has no poison, so it stays.
- **"Every spell has a purpose" doesn't mean "every spell is unique"** (Remmy). So Witch's Hex and Malacath's Condemnation are the same spell again, as in the mod.

**Known costs**
- **Fights are more dangerous.** Paralysis lasts up to 10 s and can come again at once, and many damage spells do about twice as much per cast as in patch 0.13.0. Most of those cost more, so they come fewer times.
- **Enemies never cast Buoyant Curse** in OpenMW with the mod's effects.

**Tested** in OpenMW 0.51 for both decisions: every spell and scroll works, the spells that people know didn't change, and all patches load and match their tables. By calculation, no Denizen fails a spell of the mod more often than without the patch. **Not tested:** real play, and any fight.

## 34. No useless spells for enemies, and less poison (2026-12-27)

*Since 0.25.0 ESC's own table replaces the list `USELESS`. Viperbolt is back, because an enemy knows only one poison (decision 39).*

For ESC 0.20.0. In a test, 65 people of the main game fought the player until their magicka ran out. Three things stood out, and Remmy decided about each:

1. **Two Blinds that add up to 90%** (Blind and Alad's Caliginy). Remmy: "Intentional—this is great". No change.
2. **Magicka spent on lowering Willpower or Personality.** Remmy: "it would be a good idea to remove those spells that are useless in combat from the pool", and then: "remove all absorve skill or atribute". The pool has no spell that absorbs a skill.
3. **Two or three long poisons in a row.** Remmy: "it would be good to remove one of the poison spells from the pool". Claude chose **Viperbolt**: Poisonbloom does nearly the same, and Deadly Poison differs because it is by touch.

**The rule:** auto-stat people who don't sell spells never get the spells in the list `USELESS` in `npc_spells.lua`: all Absorb Attribute, whatever lowers Willpower or Personality, five drains of skills that no fight needs, and Viperbolt. Sellers and hand-written lists keep them.

**How the places are filled:** the script picks twice, with and without these spells, and gives both results minus the list. *Why twice:* vanilla's rules drop the cheapest spell of all schools when a school is full, so picking only without them took Daedric Bite or Vivec's Wrath from 32 people each.

**In the main game** 207 kinds of people change. They lose 3.0 spells each on average and get 3.3 others, most often Detect Creature, Lightning Bolt, Daedric Bite, Vivec's Feast and Summon Scamp. Nobody loses a spell that isn't on the list, and nobody ends up without spells.

**Fire and resistances.** Remmy asked whether enemies choose fire by your resistances, and wanted a small buff for fire if they don't. They do. In 80 fights in OpenMW 0.51, eight people fought a player of each race. All of them know fire spells:

| The player's race | Resistance to fire | Fire spells cast | Frost |
| --- | --- | --- | --- |
| Dark Elf | 75 | 0 | 9 |
| High Elf | -50 (also frost and shock -25) | 9 | 7 |
| Nord | 0 (frost 100, shock 50) | 11 | 0 |
| the seven others | 0 | 7 or 8 | 2 to 8 |

Fire also hurts as it should: people of eight races took what the spells promise, Dark Elves about a quarter of it, and High Elves about one and a half times as much. **So fire got no buff.**

**Known costs**
- **Poison stays common:** whoever knew all three poisons still knows two.
- **Enemies are a bit stronger,** because they waste less magicka. *Seen in the engine:* the same 65 people fought once with 0.19.0 and once with the new pool. Damage spells got 26% of the magicka instead of 23%, poison 22% instead of 29%. Useless spells were cast only by the two people with a hand-written list. Nine kinds of people still cast two poisons in a row, before it was 13.
- Absorbing Strength, Speed or Agility did have some use. Enemies can still lower these with spells such as Strength Leech and Torpor.

**Tested** in OpenMW 0.51: all 3,040 people of the main game against 0.19.0, the engine tests, and the fights above. In the fights the test itself rolled the hits of thrown spells, because the game's models are missing there. **Not tested:** real play, a real old save, and Tamriel Rebuilt's people.

## Parked

- **Random strengths that hardly vary** (DESIGN §2.15): about 98 effects have a range and vanilla's 1 s. Writing 0 s would make them real gambles, for you and for enemies. Found while testing the curses; not decided.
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
| 2026-12-24 | For 0.12.0: decision 20 (new name tags, replaces the letters of 13), 21 (a shorter spell list for enemies, narrows 4 and 8), 22 (curses and the dead), 23 (Ash Vampires and other big enemies), 24 (quirky spells, knockouts, Levitate; changes parts of 18). |
| 2026-12-25 | Decision 25 added: Wrath on target, Hand on touch; replaces "Hands are thrown" of 23. Decision 26 added: ESC's design comes first in the Sixth House; replaces 16 for that mod. |
| 2026-12-26 | Decision 27 added: Remmy's damage and cost rules, spells for the dead, ESC's design first in the Denizens patch; replaces the rest of 16, the frost spells of 22 and the burns of 15. |
| 2026-12-26 | Decision 28 added: antidotes, file names (replaces the name in 6) and merged patches. |
| 2026-12-26 | Decision 29 added: curses for the undead and the Daedra, not for people (replaces part of 22), and one page in the installer (replaces parts of 17 and 28). |
| 2026-12-26 | Decision 30 added: enemies lose the odd spells that the game adds (replaces part of 8), and Blind is a threat. |
| 2026-12-26 | Decision 31 added: Sound and Silence at vanilla's costs, one Sound effect per spell. |
| 2026-12-26 | Decision 32 added: Invisibility, Sanctuary, Blind and Paralyze at vanilla's costs, and wards for 5 s. Replaces the dearer costs of decision 9 for them. |
| 2026-12-26 | Decision 33 added: the Denizens keep their author's design (replaces part of 27). |
| 2026-12-27 | Decision 34 added: enemies lose spells that are useless in a fight, and Viperbolt. |
| 2026-12-27 | Decision 35 added: all curses are ranged, and ESC, the installer and the patches share one version number. |
| 2026-12-27 | Decision 36 added: fire spells for the Dremora, and the Creatures Add-On in the Denizens patch (replaces "left out" in 16). |
| 2026-12-27 | Decision 37 added: harmful spells that nobody sells, shields, resistances and cheaper hindering spells. Narrows decision 8, replaces the costs of 31 and part of 32, and Resist Poison of 18. |
| 2026-12-27 | Decision 38 added: weaker and cheaper Reflect and Spell Absorption (replaces those numbers of 37), and enemies lose protection spells they never cast. |
| 2026-12-27 | Decision 39 added: ESC's own table decides which spells enemies know, and one poison cloud. |
| 2026-12-29 | Decision 40 added: six tiers of damage and who sells them, drains, Restore Fatigue, and spell sets for 42 creatures. Replaces the numbers of 37 for weaknesses, drains and fatigue, the names, areas and storms of the damage spells for sale in 27, and Sleep and the storms in 39. |
| 2026-12-29 | Decision 41 added: a weakness for each element (corrects 40), first resistances and shields at more merchants, cheap Detect spells. |
| 2026-12-29 | Decision 42 added: checks for the script's tables, all enemy rules in one file, and a seller for five spells that nobody sold. |
| 2026-12-29 | Decision 43 added: one version number, one build command. Replaces "Every part has its own version" of 17. |
| 2026-12-30 | Decision 44 added: a letter for the family in every tag. Replaces the letters of 20 and its limit of 4 characters. |

## 35. All curses are ranged, and one version for everything (2026-12-27)

For ESC and all patches 0.21.0. Remmy met Ancestor Ghosts that used only one of their two spells, with the merged patch for the Denizens and the Sixth House.

**What was wrong:** no patch changes a ghost or a curse. It was ESC itself. Ghost Curse was by touch, and the AI rates a curse of 300 s far above Ghostly Chill. So the ghost ran after the player until the curse landed, and only then threw Chill. This follows from the code of OpenMW 0.51; it wasn't seen in a test fight.

**Curses** (Remmy: "Make sure all curses are ranged (as they should be)"): 24 were by touch and are ranged now: Ghost Curse, ten Curses, ten Dread Curses and the three Ash Curses. Their effects and magicka stay. The tags lose the T.

- *Known cost:* you can't avoid a curse any more by keeping your distance, only by dodging, resisting or dispelling it. Undead and Daedra with touch curses open their fights from afar.

**The patches against ESC 0.20.0:**

- **Tamriel Rebuilt** was behind. Nine of its Illusion spells still followed the dear costs that Remmy took back in decision 32, and Thunderclap's Sound followed a step that ESC no longer has. The costs now follow the formula of decision 32, with TR's cost as C. Their strength and duration stay. Thunderclap has TR's own Sound 60 again.
- **Beware the Sixth House** and **More Deadly Morrowind Denizens** needed no change of a spell or a creature.
- **All parts share one version number now,** so that you see at once whether they fit together.

**Not covered:** the mod's own touch curses in Tamriel Rebuilt keep their reach (DESIGN §17). *MDMD - Creatures Add-On* gives ghosts, bonewalkers, bonelords, Dremora and Hungers its own spells instead of ESC's when it loads below ESC.

## 36. Fire for the Dremora, and the Creatures Add-On in the patch (2026-12-27)

For ESC and all patches 0.22.0.

**Two new spells in ESC** (Remmy's design; the numbers are in DESIGN §9.11): Deadlands Brand for the Dremora and Deadlands Pyre for the Dremora Lord, "replaces Firestorm". Remmy asked for better names than Scorching and Incinerating Oblivion. Claude chose the Deadlands, the realm of Mehrunes Dagon, and Pyre's 20 magicka, which is what Fire Storm costs. Remmy said go to both.

- **Who gets them:** Brand goes to the Dremora, Gothren's two guards and the summoned Dremora. Pyre goes to the three with Fire Storm: the Dremora Lord, Khash-Ti Dhrur and Lord Dregas Volar.
- *Known costs:* the player's own Summon Dremora gets stronger too. The Lords lose Fire Storm's area of 35 ft. A Pyre can empty most of a player's fatigue. Dremora of Tamriel Rebuilt have records of their own and don't change.

**The Creatures Add-On** of More Deadly Morrowind Denizens is part of the patch. This replaces "left out" in decision 16. The old reason was that a patch can't need the add-on without locking out everyone who doesn't use it. Now the patch holds the records itself, so it doesn't need the add-on.

- **Undead** (10 records): ESC's version, so the add-on can't replace it. *Why (Remmy):* "my mechanics are more dangerous for the player".
- **Dremora and Dremora Lord:** ESC's spells and the add-on's Allies, which summons a Clannfear or a Dremora.
- **Hungers** (6 records): ESC's spells and the add-on's Hunger's Feast, for 55 magicka instead of 66 by the formula. "Combine" is read as: they know all of them. One Hunger that the game left unfinished gets the add-on's stats.
- *Known costs:* everyone with the patch gets these creatures, also people who left the add-on out on purpose. A Hunger can paralyze you from a distance for 5 s, several times. If the add-on is used, it has to load above the patch.

## 37. Harmful spells that nobody sells, and protection worth casting (2026-12-27)

*Since 0.26.0 weaknesses, drains, and the spells that take fatigue or magicka have new numbers (decision 40).*

For ESC and all patches 0.23.0. Remmy designed this in a shared document, corrected Claude's numbers there and then said: "I approve all the changes that I haven't rejected. Include the 60% damage return. Apply everything". The numbers are in the tables and in DESIGN §7. Changed: 132 spells of ESC, 48 vanilla spells that it didn't touch before, one scroll and one game setting.

**48 harmful spells that were still vanilla** (DESIGN §9.2): traps on about 150 locks, weak drains and absorbs of named people, four elemental shields, Shard, Frenzy Humanoid and Command Beast. *Why (Remmy):* "this mod [ESC] should address all harmful spells". Most get the numbers of their twin for sale.

- Five of them worked on the wrong target by Bethesda's mistake. They now do what their name says. Remmy approved this for Absorb Intelligence, Luck and Willpower at range; Claude did the same for Drain Acrobatics (lowered Sneak) and TouchDrain Alteration (lowered Destruction).
- About 45 harmful spells that nobody knows stay vanilla. So do a few that are odd on purpose, and the Lifeforce, Paralysis and Silence traps, which are dangerous enough.
- **Shard:** the game gave this cheap attack to 86 kinds of enemies (decision 30), and stops once ESC changes it. The NPC script gives it to the same 86.

**Protection has two jobs.** Resistances prepare you for a dungeon and last 5 or 10 minutes. Elemental shields hurt whoever hits you, for 60 s. *Why (Remmy):* the shields were "just a worse version of the elemental resistance spells".

- **Elemental shields** are weaker and much cheaper, and `fElementalShieldMult` goes from 0.1 to 0.6. Claude suggested 0.5; Remmy chose 60% (0.5 since decision 45).
- **Resistances** add up to 90% for an element, 45% for magicka and 125% for poison. Two steps were enough to be immune before.
- **Barriers** keep their armor for about half the magicka, except Shield (5) and the First Barrier (10).

**Harm that doesn't kill** costs what it is worth, measured in health saved: Weakness, Blind, Sound, Burden, fatigue and magicka spells. Attribute and skill drains cost 5 less.

**Reflect and Spell Absorption** are a weak chance for 300 s instead of a strong one for 30 s. *Why (Remmy):* they were "broken", and should be a gamble that "will constantly cost you all your mana".

**Rejected:**
- *Reflect for 120 s* (Claude, so that a player can't have it up all the time): Remmy said "keep 300sg".
- *Reflect at 25% per step:* Remmy lowered the chances twice.
- *Resist Poison at 50, 70 and 90%:* the sum had to be 100 or 125%.
- *A script against full immunity:* it was possible before too, for more magicka.

*Known costs:*
- The setting counts for every elemental shield in the game, also on enchanted items, homemade spells and enemies.
- One Resist Poison protects less than before (30 to 55%, was 50 to 90%).
- No spell gives a high chance to reflect any more. The scrolls still do.
- Wild Reflect and Wild Spelldrinker are worse than the 8% spells for the same magicka. They only make sense as one more roll.
- Cheap hindering spells stack: three Blinds or two Sounds can nearly stop one enemy. Enemies pay less for them too.
- Three spells of the Tamriel Rebuilt patch (Force Wall, Weight of Guilt, Mephala's Web Bloom) follow that mod's costs and now look dear.

**Not part of this:** new spells for creatures. Those ideas wait for Remmy's choice.

## 38. Reflect and Spell Absorption are smaller, and enemies don't get protection they never cast (2026-12-27)

*Since 0.25.0 the second half is replaced by ESC's own table, which has no such spells (decision 39).*

For ESC and all patches 0.24.0. Both are Remmy's edits, a few hours after decision 37.

**Reflect and Spell Absorption:** 3, 5, 8, 10 and 13% for 2, 5, 10, 20 and 50 magicka (were 5, 8, 12, 16 and 18% for 2, 5, 25, 45 and 100). They still last 300 s, and the Wild ones stay 1-8% for 5.

- All five of a kind stop 34% of the spells for 87 magicka, all ten 56% for 174 (were 47% for 177 and 72% for 354).
- This also ends the two exceptions of decision 37: the Wild spells are no longer worse than the 5 magicka step.
- *Known cost:* a mage can keep more of them up, because the last steps cost less than half.

**Out of the enemies' pool:** Reflect, Spell Absorption, Strong and Great Resist Fire, Frost and Shock, and the five wards. *Why (Remmy):* they should "not [be] included in the pool of magic spells to be distributed". Enemies never cast them in a fight (DESIGN §2.16), so they only took places. 284 kinds of people change: 104 know more attack spells, and nobody knows fewer. The other places go to spells such as Mark, Recall and Detect Creature, which enemies don't cast either.

- "High elemental resistance" is read as the Strong and Great ones. The weak and Variable ones and those against magicka and poison stay (Remmy chose this over taking all of them out, which changes little).
- Sellers and people with a hand-written spell list keep theirs, as in decision 34.

## 39. ESC decides which spells enemies know, and one poison cloud (2026-12-27)

*Since 0.26.0 the table has other fire, frost and shock spells, enemies get Wearying Touch instead of Sleep, and two of the three new spells are for sale (decision 40).*

For ESC and all patches 0.25.0. Remmy wanted "more control over which spells NPCs possess", with three goals (INTENT §8). Claude reviewed the 260 spells that enemies could get, and Remmy approved the plan: "Address that first, then implement the changes we discussed."

**What was wrong** (calculated for the 334 enemy mages of the main game):

| Goal | 0.24.0 | 0.25.0 |
| --- | --- | --- |
| No spell eats all their magicka | Rapid Regenerate cost up to 75% | at most a third |
| Every spell is a problem for the player | half of the pool is never cast in a fight; 41 mages had no spell that threatens you | every spell has a use; every mage has a threat |
| The specialty shows | Nightblades spent 44% of their magicka on their own schools, Healers 31% | 92% and 92% |
| Different spells for similar mages | 200 different lists | 288 |

**The rule** is in DESIGN §9.8, and the table in `enemy_spells.lua`. It replaces vanilla's way of picking, the list of useless spells, the list of odd spells, and the special cases for Shard and Blind (decisions 21, 30, 34 and 38). Spell sellers still get their vanilla spells, by vanilla's rules.

- **Why an own table:** every earlier rule took spells away from vanilla's picking, and something else then filled the places. Now the table says what an enemy knows, and Remmy can edit it by hand.
- **Old restrictions lifted** (Remmy): the elemental shields and Viperbolt are back. *Why:* "It now makes sense to have several of them, since they would no longer be casting five at once." Each enemy knows at most one elemental shield and one poison.
- **Not lifted:** curses, which stay with the undead and the Daedra (Remmy). Also the smaller Burden, Weary and Dire Weakness spells and the strong fatigue drains (Claude): the AI would cast them before any poison.
- **Poison for every mage with Destruction** (Remmy: "always"). This is Claude's reading. 234 of the 334 mages have it as a class skill. A Healer, Wise Woman, Witch or Witchhunter doesn't, and gets no poison, because of the third goal.
- **The steps of the minimum skill, the jobs and which spells are equals** are Claude's choices, from a draft that Remmy saw.
- **One poison cloud** (Remmy): Poison, Poisonbloom and Viperbolt hit one target (they had 5, 20 and 5 ft), and so does Corruption in the Denizens patch (10 ft). *Why:* they "end up poisoning fellow bandits". Toxic Cloud keeps its 35 ft, and enemies no longer get it for the same reason. Power, time and magicka don't change.
- **Rapid Regenerate** goes from the 11 hand-written lists of enemies who have it. ESC had raised it from 38 to 85 magicka, and three of them couldn't cast it at all.

**Three new spells for the gaps** (same day). In the first version of the table, 62 of the 234 mages with Destruction only had the weak Poison or Poisonous Touch, because Poisonbloom needs skill 50 and 40 magicka. Remmy asked for two poisons, "slightly weaker and cheaper", and suggested the same for other spells that are too weak, too rare or too strong for their mage. The numbers are in DESIGN §9.8.

- **Netch Sting and Scathebloom** (Remmy's idea; numbers and names are Claude's): 50 of the 62 get one. It takes a quarter of their magicka on average, at most 30%. The poison is now one of the first three spells of 220 mages instead of 179.
- **Blood Tithe** (Claude): 103 of the 334 mages had Righteousness as their health drain, the weakest one, and 41 of them repeated it four times or more in a fight. 82 now get Blood Tithe, half as strong again per cast and equally good for its magicka. They still repeat it, because they have little else.
- **Looked at and left alone:** no spell costs more than a third, so none is too strong in that sense. The dearest are Viperbolt, Poisonbloom and Summon Clannfear, around 30%. The other jobs have a fitting spell at each step.
- **Not filled:** a specialist in Alteration below 65 has no spell that hinders you, only shields. A weaker Burden would fit, but Remmy only wants the strongest one, for experts, and the AI would cast it before any poison.
- *Rejected: letting poison cost up to half of the magicka.* That was Claude's first offer. Remmy preferred cheaper spells.

**Rejected:**
- *Only taking out the spells that are never cast:* nearly every mage would have a threat, but Nightblades would still fight like Destruction mages.
- *A maximum skill:* not needed, because an enemy only gets the best spell for each job.

*Known costs:*
- A poison is the first spell of 123 of 201 mages who specialize in Destruction. It was 128 of 187 of those who had one. The rest start with a shield, a summon, a Blind or Crushing Burden, which the AI rates higher.
- 12 of the 234 mages with Destruction only get the weak Poison or Poisonous Touch, because their skill is below 40. The AI rates these two low, so they come late in a fight.
- Netch Sting and Scathebloom do 90 and 112 damage over their time. A few enemies of level 4 to 6 know them, so a new character without a cure can die of them.
- Weak mages know fewer and weaker spells than before.
- Nine people who aren't mages, such as three Knights with a small heal, lose the few weak spells they had, because their class has no school of magic or their skill is too low.
- Poisonbloom costs as much as before and hits only one target, so for a player it lost something. Claude left the price alone, because Remmy only asked for the area.
- Toxic Cloud stays in the hand-written lists of about 17 enemies, such as Edd Theman, and 14 Dagoths. They can still hit their friends with it.
- It also changes everyone in Tamriel Rebuilt whose spells the game picks, and people met in an older save.

## 40. Missing tiers, fair drains, and spells for creatures (2026-12-29)

*Since 0.26.1 fire, frost and shock have weaknesses of their own (decision 41).*

For ESC and all patches 0.26.0. Remmy designed this in three shared documents over two days, and then said: "compile all the changes, and apply them. You have my approval, and I approve all the changes. Be careful with the touch and ranged effects." The numbers are in the tables, in SPELLS.md and in DESIGN §6.3, §7 and §9.12.

**1. Drains, Damage Fatigue and Sanctuary.** *Why (Remmy):* they "should be worth casting in a fight, providing an effect that is fair in relation to their Magicka cost". Stronger or cheaper, or both.

- Tested first in the engine: Damage Fatigue never knocks anyone out, Drain Fatigue does; an attribute drain can cost a strong creature most of its fatigue or magicka (DESIGN §2.17 and §2.22).
- Drain Health has four steps with fixed numbers instead of ranges (Remmy: 6, 10, 15 and 20 for 60 s).
- Enemies get Wearying Touch, not the stronger Sleep.

**2. The missing tiers.** *Why (Remmy):* "I've noticed that tiers 4, 5, and 6 are missing for several spells". A mage had nothing to buy after tier 3 except a few storms.

- **97 damage spells in five ladders** (29 of these kinds were for sale), 9 weaknesses instead of 10, eight Restore Fatigue spells instead of two, and four more heals. SPELLS.md has 443 spells, was 359.
- **Existing spells first:** 37 damage spells took over the ID of an old one. *Why:* so whoever sold or knew the old spell has the new one, and nothing has to change on people.
- **Names:** Bite, Bolt, Ball, Blast with Minor to Daedric are Claude's; Pyrolysis, Cryolysis, Electrolysis, Enemies Explode and the names of the fatigue spells are Remmy's.
- **No storms** (Remmy: they have "no actual storm animation"). Vanilla's Fire Storm and Frost Storm became Fireball and Frostball, because an Ascended Sleeper and 14 Dagoths cast them, and Remmy wanted those two for them. Lightning Storm became Greater Shockblast, God's Fire and God's Frost the Daedric Blasts (Claude's choice).
- **Firebloom and Frostbloom** stay as they were. Nobody sells them; a few enemies know them.
- Vanilla's unsold Dire Shockball, which the Lich casts, is called Deathly Shock now, because the name was needed (Claude).

**3. Who sells them.** A fixed list in the small file `merchant_spells.lua`: 23 people who sell spells already, by their own rank in the guild or the Temple (DESIGN §9.13).

- *Rejected by Remmy:* spells that appear with the **player's** rank ("I don't like that at all"), and teachers who aren't merchants, such as the leaders of the guild.
- *Rejected: changing the merchants' records in the plugin.* Every other mod that touches one of them would conflict. The list costs one table lookup per person.
- *Claude's choices, approved with the list or named in the pull request:* which merchant gets which tier; Aunius Autrus and Felara Andrethi for the two Absorb Health spells.

**4. What enemies cast.** Remmy approved Claude's advice: no Blasts, because they'd hit their friends and half of the damage ignores your resistance. So the table in `enemy_spells.lua` stops at the bolts and balls of tier 3, and about 50 people with a hand-written list lose the Blasts, Dire Toxic Cloud and Sleep for a weaker spell of the same kind (DESIGN §9.8).

**5. Creatures.** Sets for the Atronachs, Golden Saints, Winged Twilights, Alits, Kwama Warriors, the Bull Netch, Centurions and Ogrims, the same for every version of a creature. *Why (Remmy):* "I'm struck by the lack of consistency among these creatures", and Golden Saints have "720 Magicka that I'd like them to actually use".

- Saint's Malison has 10 effects. The game's own spells have at most 8, but OpenMW casts it (tested). The build allows it for this spell only.
- Three Centurion Spiders of a quest, which the document doesn't name, got the same set (Claude, for consistency).
- *Not changed:* the undead, and Remmy saw "no other creatures that need attention". The Centurion Spiders of Tamriel Rebuilt keep their poison, because the sets are for the base game.

*Known costs:*
- Old names mean something new: "Fireball" is now a strong spell with a large area, and vanilla's Fireball is Minor Flamebolt. Guides and wikis will confuse people.
- Spells of tier 1 and 2 have no area any more, so a bolt must hit.
- No fire, frost or shock spell burns a large group for 10 s any more, and the Blasts do less than God's Fire did (about 200 against 355), for less magicka.
- Instant damage is dangerous both ways: an enemy's Flamebolt can do up to 100 at once.
- Tiers 5 and 6 kill nearly anyone in one cast. Magicka, skill and the short reach of a touch hold them back.
- Tiers 1 to 4 are for sale to anyone from the first day. Only gold, magicka and skill stop you.
- Weaknesses add up: about four times the fire damage for 44 magicka in weaknesses.
- Heal True of the Tamriel Rebuilt patch costs 35 (was 45), or Veloth's Mercy would be better in every way.
- Sanctuary costs 10, so a few more new characters start with it.

## 41. A weakness for each element, and first steps you can find (2026-12-29)

For ESC and all patches 0.26.1, after Remmy played 0.26.0.

**1. Nine elemental weaknesses.** *What went wrong:* Remmy asked for three spells per tier, one for each element. Claude read "Elemental" as one spell for all three, asked once, got no answer to that point, and built it from the approved table. Remmy: "There were supposed to be 3 separate spells (9 in total)—one for each element, with three tiers per element".

- The combined spell stays as "an additional spell", in three tiers (Remmy's idea).
- Prices (Claude): 2, 5 and 10 for one element, so the combined one costs twice as much and does three.
- The old IDs hold the weakness of their name again. *Why:* the vanilla spell of that name does the same, for guides and other mods. *Cost:* whoever bought one in 0.26.0 now has another weakness.

**2. First resistances and shields.** *Why (Remmy):* the first Resist Fire, Frost and Shock are "ridiculously hard to find". Two people sold the ones for fire and frost, one the one for shock. That comes from vanilla. Now a healer in six more places sells all three, Sharn gra-Muzgob first. Marayn Dren sells the three Barriers, who "should be the one to offer them" (Remmy), and so do two more guild mages.

- Remmy offered two ways: swap them with the wards, or add them. They are added, through `merchant_spells.lua`. *Why:* a swap changes the merchants' records, and other mods change those too. *Cost:* the wards stay as common as they were, 8 or 9 merchants each.
- The people besides Sharn and Marayn are Claude's choice. All have a rank below 5, so they sell to everyone.

**3. Detect** costs 2 for keys, 3 for creatures and 4 for enchantments (Remmy: "an excessively high Magicka cost"). Tevral's Hawkshaw goes to 1 (Claude), or it would cost more than the better Detect Key.

*Known costs:*
- More weaknesses add up: all nine that work on fire make it hit about 6.6 times as hard, for 61 magicka and nine casts. It was about four times for 44.
- Detect Creature is a free starting spell in vanilla, for characters good enough at it. At 3 magicka more new characters start with it.

## 42. The script's tables check themselves, and every listed spell has a seller (2026-12-29)

From a technical audit that Remmy asked for. No new version number yet, so it reaches players with the next release.

**1. A check for the tables that people edit.** `tools/check_script_tables.py` runs on GitHub for `enemy_spells.lua` and `merchant_spells.lua`. *Why:* nothing checked them, and a mistake there is silent. In a test copy, one capital letter in an ID made an enemy gain and lose a spell every other time it loaded. The script now turns IDs into small letters and names unknown spells, merchants and schools in the log. *Limit:* GitHub can't check whether a merchant exists, because that needs the game's master files. The log and the engine test do.

**2. All rules for enemies are in one file.** The spells that enemies with a hand-written list lose moved from `npc_spells.lua` to `enemy_spells.lua`, under `handWritten`. *Why:* half of what enemies know was hidden in the program, and the engine test searched the program's text for it. *Cost:* somebody's own copy of `enemy_spells.lua` from 0.26.1 or older lacks this part. Then those enemies keep all their spells, and the log says so.

**3. Merchants sell the five spells that nobody sold.** `docs/SPELLS.md` said that you can buy Noise, Cruel Earwig, the first Fortify Alchemy, Assured Unseen Wisdom and Great Resist Shock. Without Tamriel Rebuilt nobody sold them. Remmy chose to sell all five, instead of three or none. This replaces "NPC only, not sold" for Noise and Cruel Earwig. Each merchant already sells other steps of the same ladder. The engine test now fails if a listed spell has no seller.

- *Known cost:* Nerile Andaren has rank 5 in the Temple, and so only serves members of rank 2 or more. In practice the first Fortify Alchemy and Assured Unseen Wisdom are for Temple members who reach Mournhold.

**Looked at and turned down:** rewriting the script for speed. The first meeting with an enemy costs 0.1 to 0.25 ms, and later ones almost nothing. **Dropping the copy of OpenMW's picking rules:** it serves only three sellers of the main game, but sellers of this kind in other mods would lose their spells.

## 43. One version number and one build command (2026-12-29)

From the same audit as decision 42.

**`VERSION` is the only place where the version is written by hand.** Before, a new number meant 15 edits: `VERSION`, six `about.json` files, seven rows of the README and the changelog. `ESC.json` holds the number too, so even a release that only changed the script needed the private tables and the master files. Now `tools/build.py` writes it into `ESC.json`, the README and the plugins. The README has one line for it instead of seven rows, because everything shares one number since decision 35.

**`tools/build.py` runs every step in the right order.** *Why:* six commands by hand, and two of them can only be checked with the master files. `--check` changes nothing, and GitHub runs the same command, so it can't differ from what we run here.

*Known costs:* a patch can't have its own number any more without undoing this. Six files fewer to edit, but one more tool.

## 44. A letter for the family, so the menu sorts by job (2026-12-30)

For ESC and all patches 0.27.0. `[DF1] Minor Flamebolt` is now `[DHF1] Minor Flamebolt`: Destruction, take Health, Fire, tier 1. The rules are in DESIGN §8, all families in [SPELLS.md](SPELLS.md#how-to-read-a-name), and Remmy's words in INTENT §7. This replaces the letters of decision 20. School, reach, tier, symbols and the names after the tags stay.

*Why (Remmy):* to "organize spells logically and consistently within the game's alphabetical spell menu". Since decision 20 the letter of an effect also decided its place in the list, so spells with the same job were scattered: in the list of spells for sale, attacks on Health stood in 5 places, resistances to damage in 5, elemental shields in 3.

- **99 effects became 52 families.** Remmy named the first ones: Restore Health with Fatigue but apart from attributes and skills, the three elemental shields, the resistances without disease, poison with the damage. Claude proposed the rest by the same rule, and Remmy approved the whole list with a preview of all 1,007 names.
- **Close calls, decided for now** (Claude): Shield apart from the elemental shields; Cure Poison with the disease cures, because all three remove what you already have; Resist Paralysis alone; heights and water as two families; Drain and Damage Attribute as neighbours instead of one family, because one wears off and the other doesn't.
- **Weakness to Elements has an X** instead of the letter for fire. It weakens three elements equally, so it stands after the single weaknesses.
- **`[RRH]` and `[RRF]` are back,** Remmy's own example of a good tag from 2026-12-22.

**Checked:** in all six plugins only the names changed since 0.26.1. Every family and every effect stays together, for spells and for scrolls, with each patch and all of them. No name is over 31 characters or used twice. The build checks this from now on.

*Known costs:*
- Letters and number take up to 5 characters. Remmy's limit was 4. 78 names need the fifth.
- 719 of the 1,007 names change, so the letters must be learned again. Twelve pairs of letters mean something else now: `DF` was fire and is Fatigue.
- An I next to a 1, as in `[DHI1]`, may be hard to read in the game's font. If it is, frost can become G without changing the order.
- An old patch with the new ESC, or the other way round, shows both kinds of tags.

**Rejected:** *one letter per effect, handed out in family order* (the same list and at most 4 characters, but most letters would mean nothing, nobody could see the family, and Destruction would use 23 of the 26); *Demoralize Humanoid under Illusion* (its tag would name the wrong skill).

## 45. Spellmaking is vanilla again, prices do the work, first spells are cheaper (2026-12-31)

For ESC and all patches 0.28.0. The numbers are in DESIGN §15 and the tables, Remmy's words in INTENT §12.

**1. ESC changes no magic effect records any more.** The base costs of Paralyze (80), Absorb Health (24) and Invisibility (40) are vanilla's again: 40, 8 and 20. *Why (Remmy):* "changing this record makes the mod incompatible with mods that change the visual effects of spells. It's unnecessary; let's not mess with spellmaking balance." The gold price of spellmaking is vanilla's too (× 7, was × 30). The build refuses magic effect records from now on.

**2. Spells cost magicka × 40 in shops** (was × 20). *Why (Remmy):* they "are underpriced, especially considering that they're actually useful now", and "you often don't know what to do with all that gold". Remmy's first idea was × 50, which then looked "a bit expensive".

**3. The four Absorb Health spells for sale cost 125 magicka, 5,000 gold.** You need to know an effect to use it in your own spells, so the price is for that. Remmy first said 250 magicka, at × 40 that is 10,000 gold, and then called 5,000 gold reasonable. Claude took 125 for that reason. Their effects didn't change.

**4. Enemies get versions they can cast.** Leeching Touch (5-40, 30 magicka), Leeching Bite (5-25, 15) and Leeching Bolt (5-15 at range, 20) do what the old four did, and nobody sells them. The script swaps them for whoever doesn't sell spells, creatures included. Vampire Touch is 20-40 for 8 magicka and never fails, "cheap and effective". Names and numbers are Claude's, shown to Remmy before the go.

**5. Elemental shields give back half of their strength** (was 60%), an easier number to remember.

**6. Cheap first spells.** Remmy's: First Barrier 3; Fire, Frost and Shock Barrier 2; every first resistance 3, Free Action and Vivec's Mercy included; Feather 4; Light 2; Night-Eye 4; Minor Fire Bite and Minor Frostbite 4 like Minor Shockbite, but no poisons. Claude's, included with Remmy's "Apply everything": Cure Poison, Vivec's Kiss, Fenrick's Doorjam, Poet's Whim and three Variable resistances 3; Telekinesis, Soul Trap by touch, Turn Undead, Seryn's Blessing, Strong Resist Poison and the eleven single bound items 4.

*Known costs:*
- A homemade spell costs about a sixth of the gold of a bought one, and some need less magicka too: 28 instead of 40 for a copy of Medusa's Gaze. Remmy knew about the gold before the go.
- Cheaper spells also make it cheaper to train their skills.
- Enemies use Absorb Health and Paralyze later in a fight, because the AI multiplies by the base cost (DESIGN §2.16).
- Items with these effects recharge as fast as in vanilla again, two to three times faster than before.
- A vampire has Vampire Touch, and with it the effect for free. Claude suggested keeping that as a perk; Remmy knew it before the go.
- Tamriel Rebuilt's Lifesteal (60 magicka, 2,400 gold) and Amatarya's Repurposing (80) are cheaper ways to unlock the effect. Claude suggested 125 for Lifesteal as well; Remmy said no (2026-12-31).
- Enemies who only knew Righteousness (10 health) now have Leeching Bite (5-25), a little stronger.
- Someone who has bought one of the four before still has it, but needs 125 magicka to cast it.

**Left out:** the second rework of the scrolls. Remmy parked it for now. **Idea for later (Remmy):** people give you spells when you finish quests of the Mages Guild.

## 46. Scrolls follow the spells of 0.27, 10 to 25% stronger (2026-12-31)

For ESC and all patches 0.29.0. The rules are in DESIGN §16, every value in [SCROLLS.md](SCROLLS.md), Remmy's words in INTENT §15. Remmy edited the proposal and typed many of the numbers. It changes 59 effects, 43 prices and 53 tags of the 125 scrolls.

*Why (Remmy):* the scrolls were made for older versions of the spells and no longer fitted. A scroll is used up and lets people without magic cast, so it should be a little stronger than its spell, but it must not become a mere commodity.

- **Strength:** 10 to 25% above the spell it follows. Before, a scroll had to have the strength of a spell or a VARI potion. Potions don't count any more, because ESC is the new core.
- **No longer durations:** Claude had proposed 12 s instead of 10 and 75 s instead of 60 for effects that are simply on or off. Remmy: "buff the gold cost or just do nothing".
- **Tiers:** the number on a scroll is the tier of its spell. Before, it only compared scrolls with each other, so a scroll with a 1 could follow a spell with a 2.
- **Prices:** about a fifth of the spell's price at magicka × 20, or what Remmy typed: Barriers 6 to 41, Healing 25, the touch scrolls 25, Dispel 10, Night-Eye 12, Light 8, Ondusi's Unhinging 18, Galmes' Seal 8.
- **Remmy's other numbers:** Healing 21-36 per second for 3 s, First Barrier 11, the three guards 25 s, Hellfire 20 ft, the three weaknesses 200% for 30 s, Ondusi's Unhinging 25, Galmes' Seal 5.
- **Hellfire's tag** is `[DHF3&+]`, not `[DHF3&]` as in the proposal, because 20 ft counts as a large area.

*Known costs:*
- Spells cost twice as much since 0.28.0 and these prices were set before. A scroll is now nearer a tenth of its spell than a fifth.
- 19 scrolls are weaker than before, among them the elemental shields, the touch scrolls, the Red family, Night-Eye and Light.
- Real rolls can disappoint: Hellfire does 10 to 100, not always about 55.
- A weakness of 200% triples the damage of that element for 30 s, for 50 gold.
- Healing takes 3 s now, and 63 to 108 health instead of a sure 75.
- Until VARI gets its nerf, some potions are as good as a scroll or better: Night-Eye, Light, Resist Magicka and others.
- Tamriel Rebuilt's own scrolls (182) don't follow these rules.

## 47. Jump, Levitate, Paralyze and two scrolls (2026-12-31)

For ESC and all patches 0.29.1. The numbers in 1 to 4 are Remmy's, and the magicka in 5.

1. **Scroll of Celerity:** Speed 40 for 300 s, 25 gold (was 100 for 60 s, 80 gold). *Why (Remmy):* "I don't know what your obsession is with making this scroll 100 speed, but no." Claude had put it 25% above Feet of Notorgo (80). It now matches Quicksilver.
2. **Soul Trap** costs 2 magicka (was 4) and lasts 30 s (was 60). *Why (Remmy):* 60 "is overkill and feels (but is not) overpower". Its scroll, Fphyggi's Gem-Feeder, costs 5 gold (was 40) and keeps vanilla's 60 s.
3. **Jump: the spell is short and strong, the scrolls are long and weak.** *Why (Remmy):* 20 for 5 minutes was "a bit broken". Tinur's Hoptoad is 20 for 5 s, 5 magicka: vanilla's strength for half the time. Remmy first said 40, and chose 20 after the test of the landing (below). Its scroll is 10 for 300 s (was 25), Scroll of Ulm Juiceda's Feather 10 (was 12). The spell Ulms' Juicedaw's Feather keeps its 10 for 300 s.
4. **Levitate:** 50, 100 and 220 for 5 s, for 20, 40 and 75 magicka (was 25, 50 and 100 for 10, 20 and 40). Wild Levitate stays 50 for 60 s and costs 80 (was 100). Claude had suggested 20, 40 and 60.
5. **Paralyze is for the player who saves up, and enemies have their own.** Remmy first asked for "the same treatment" as Absorb Health (decision 45): 125 magicka for the old effects. Later that morning Remmy gave both spells a job instead: "a solid Paralysis effect for 50 Magicka", and for Medusa's Gaze 150 magicka with "a strong area-of-effect", "a true "fight-ender" spell". The effects follow vanilla's formula (2 magicka per second by touch, half as much again at range, 1.5 per foot):
   - Paralysis: 25 s by touch, exactly 50. 2,000 gold.
   - Medusa's Gaze: 30 s in 50 ft. That would be 165, and Remmy wanted it rounded up in the player's favor. 6,000 gold. The split between seconds and feet is Claude's.
   - The script gives enemies, creatures included, the short ones: Spider Touch for Paralysis (3 s by touch, 10 magicka) and the new Petrifying Gaze for Medusa's Gaze (8 s at range, 40). The name is Claude's.
6. **Tamriel Rebuilt's two Jump spells** have their own numbers again, 10 to 30 for 3 s. *Why (Remmy):* "leave this vanilla". Only the tag is ESC's.

*Known costs:*
- **The landing after Hoptoad hurts.** Measured in OpenMW 0.51 with eight people who carried little: Jump 20 went 10 to 14 m up and cost 16 to 29 health. Jump 40 went 31 to 42 m up, and six of the eight died. A heavier load means a lower jump.
- Celerity and the two Jump scrolls are an exception to "10 to 25% stronger than the spell" (decision 46).
- **Paralyze is unlocked for 2,000 gold,** not 5,000, because Paralysis costs 50 magicka. In Tamriel Rebuilt it is cheaper still: Poison Sting 600 gold, Living Statue and Mountain Wind 1,200. Claude left those alone, because Remmy had said no to the same change for Lifesteal.
- Someone who has bought Paralysis or Medusa's Gaze before still has it, but needs 50 or 150 magicka to cast it.
- Merchants keep the spells they sell. One who sells Paralysis, has 50 magicka and gets into a fight with you can hold you for 25 s.
- Medusa's Gaze hits everyone in its 50 ft but the caster, so also friends and people in the street.
- The scrolls of Paralyze are shorter than the spells now (15 and 30 s on one target). They stay as they are.
- There is no cheap first Levitate any more: the first one costs 20 magicka and 800 gold.
- Great Levitate goes about 55 m in 5 s. If the time ends high up, you fall.

## 48. Prepare for paralysis, and cures that are worth it (2027-01-01)

For ESC and all patches 0.29.2.

1. **Paralysis is a preparation check.** *Why (Remmy):* "much like poison—it's very powerful, but only if you haven't prepared to face it." Remmy wanted two spells: a cheap one, 50% for 300 s at 2 to 5 magicka, and one of 95 or 100% at 40 to 60.
   - Free Action: 50% for 300 s, 3 magicka (was 60 s).
   - Resist Paralysis: 100% for 300 s, 40 magicka, 1,600 gold (was 95% for 60 s, 15 magicka). The 300 s, the 40 and the choice of 100% are Claude's. At 95% OpenMW already stops practically every paralysis, because Willpower adds to it, and at 100% an enemy gives Paralyze no value and picks another spell (read in the code of OpenMW 0.51, not seen in play).
   - Scroll of Salen's Vivication: 100% for 60 s, still 25 gold. *Why (Remmy):* "scrolls should be a real help in avoiding paralysis".
2. **Enemies paralyze a bit longer.** *Why (Remmy):* 3 and 8 s "sound a bit weak; give it a slightly improved version of the vanilla calculation". By the formula 10 magicka is 5 s by touch, 15 is 7.5 s, and 40 is 13 s at range. They get 6, 9 and 15 s: Spider Touch, the new Mephala's Touch (Illusion 60) and Petrifying Gaze. Scribs keep their own 6 s. The name Mephala's Touch is Claude's.
3. **Three cures were worse than casting their parts one by one.** Claude found them, and Remmy said "Let's do this".
   - Panacea 60 magicka (was 70; its three cures cost 63).
   - Balyna's Antidote 5 magicka, Resist Poison 50% for 300 s (was 7, for 60 s).
   - Vivec's Tears: Resist Blight 70% (was 50), like Vivec's Mercy. Its scroll, Daerir's Miracle, 80% (was 60).
4. **The second Resist Fire, Frost and Shock** cost 20 magicka (were 21). *Why (Remmy):* "it bothers me that it's an odd number."
5. **Tier 1 is strong on purpose.** Claude had suggested cheaper second and third steps of Resist Fire, Frost, Shock and Magicka, because the first step costs 3 for 20% and the second 21 for 30%. Remmy said no: "It's not that Tiers 2 and 3 are weak; it's just that I tend to make Tier 1 stronger than it logically "should" be." The full reason is in INTENT. Don't bring it up as a mistake again.

*Known costs:*
- Paralysis isn't very rare. In the main game and its two expansions 59 people who attack on sight know a Paralyze spell, 14 enemies always carry an item that paralyzes, and about 100 more may get one from random loot. Most of those weapons hold you for 10 s, and ESC doesn't change them.
- 15 s without moving will often kill a weak character. The Hungers, Ascended Sleepers and Dagoths who know Paralysis use Spider Touch, so they hold you for 6 s now.
- A mage who can't paralyze you spends the magicka on damage.
- Free Action and the scroll are so cheap that whoever remembers them is fairly safe. That is the idea.
- Balyna's Antidote gives 50% for 5 magicka, near Greater Resist Poison (55% for 10), but for half as long.

**Talked about, not decided:** a middle step of Feather; the missing Fortify Destruction and Conjuration steps.
