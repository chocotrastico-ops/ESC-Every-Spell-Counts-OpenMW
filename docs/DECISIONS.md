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

**Chosen fix:** an OpenMW Lua global script (`scripts/ESC/npc_spells.lua`) gives auto-stat NPCs their spells, using vanilla's own picking rules with vanilla's baked costs and record order, so the distribution stays exactly vanilla's.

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

*Why (Remmy):* "create the .esp file—naming it in full as "ESC - Every Spell Counts"—and I will merge it and download it directly from there." He downloads it from GitHub, so the built ESP is committed at the repository root instead of a build folder. CI rebuilds it from `ESC.json` and fails if the committed file is out of date. One ESP rather than one per school (an open question until then): Remmy asked for "the .esp file".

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

## 14. Patches for other mods live in `patches/`, starting with Devilish Elemental Spells (2026-12-23)

Remmy asked for "a folder for main versions and a folder dedicated to patches", and chose this mod as the first try: "this is a recent popular mod, try creating a patch for it."

**The clash.** Devilish only turns a spell into its own version if the spell has a single effect. ESC's fire burns on and its frost lingers, so they have two, and Devilish skips them: eleven spells look vanilla. Every spell it does turn gets its own name, without a tag, and some get its own damage and magicka.

**The plan (Remmy, 2026-12-23).** "Create an additional ESP (a plugin) that requires both mods to function." "Ensure that all spells from the other mod work seamlessly within our mod." "Infuse the spells from that mod with the 'ESC' style/personality." "We'll add tags to the other mod [...] and perhaps introduce a new identifier for this specific type of spell."

**What is in it.**

- **A plugin** gives Devilish the spells with the hit alone, so that it turns them, with ESC's magicka.
- **Ten of Devilish's files with small changes**, which replace the originals. Four hold names and numbers, and six add the burn and chill (the lines marked "ESC"). *Why:* Devilish's scripts run after every plugin and write their own names, so a plugin alone can't tag these spells or make them burn. *Why not a script of our own:* Remmy wants no "intrusive changes to the script (since I want to be able to maintain it)". Devilish's page allows modified copies: "Feel free to modify, re-upload, redistribute or merge this mod into your own projects."
- **ESC's balance.** Remmy first chose Devilish's, then: "we'll use our own balancing, as the current buff is so minor that it wouldn't really be effective". "+20% fire damage (spread over 5 seconds) and +10% ice damage (spread over 3 seconds)", at least 1 per second, as in ESC. Shock gets no extra: "No changes to Electric damage, as we will not be reducing Magicka costs". It has the damage and magicka it has in ESC.
- **Spells that last four seconds** (streams, winds, lightning channels) do ESC's total damage in four seconds instead of 2 to 10.
- **Names:** Devilish's name behind ESC's tag. Three letters are new, only in this patch: C (channel), V (volley of three splinters) and J (jumps). The tier numbers are ESC's.
- **Flamebolt and Almalexia's Wrath stay as in ESC.** Devilish makes a stream of any spell with four seconds of one element, so the 5 s burn alone would have done that. Now only the first effect counts.

**Left as Devilish has it:** its reactions (knockdown, stun, freezing, burning ground), the damage of the jumps from the lightning channels, and the touch spells Fire Bite, Frostbite and Freezing Touch, which keep ESC's names and effects.

**Known drawbacks:**

- Devilish's fire balls, splinters, streams, winds and channels never fail. That goes against ESC's rule that spells must be able to fail (cost is the skill gate).
- On OpenMW 0.51 the balls and splinters don't hurt people beside the target, because Devilish asks for that with an engine function this version doesn't have.
- Frozen people take double damage (a Devilish setting).
- The edited files belong to version 3.6.8. A new version of Devilish needs a new patch.
- 63 auto-stat NPCs lose Shard, because Devilish turns auto-calc off on it. This is so without ESC too.

**Rejected:** *leaving the burn out* (loses the personality of fire and frost); *reading Devilish's files from the installed mod with our own scripts* (about 150 lines that only we would understand).

## Parked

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
| 2026-12-23 | Decision 14 added: patches, starting with Devilish Elemental Spells. |
