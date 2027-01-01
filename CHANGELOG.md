# Changelog

Notable project and release changes are recorded here.

## 0.29.2 — Prepare for paralysis, and better cures (2027-01-01)

Decision 48. ESC, the installer and all patches are 0.29.2. **Update ESC and its patches together.** Spells and scrolls you already own change too.

- **Free Action** lasts 5 minutes (was 1). Still 50% for 3 magicka.
- **Resist Paralysis** makes you immune for 5 minutes, for 40 magicka and 1,600 gold (was 95% for 1 minute, 15 magicka and 600 gold). Enemies then stop trying to paralyze you.
- **Scroll of Salen's Vivication** makes you immune to paralysis for 1 minute (was 50%). Still 25 gold.
- **Enemies hold you longer:** Spider Touch 6 s (was 3) and Petrifying Gaze 15 s (was 8), for the same magicka. Better Illusion mages get the new Mephala's Touch, 9 s for 15 magicka.
- **Strong Resist Fire, Frost and Shock** cost 20 magicka (were 21).
- **Panacea** costs 60 magicka (was 70).
- **Balyna's Antidote** costs 5 magicka (was 7), and its Resist Poison lasts 5 minutes (was 1).
- **Vivec's Tears** resists 70% of blight (was 50%). **Scroll of Daerir's Miracle** resists 80% (was 60%).

## 0.29.1 — Jump, Levitate and an expensive Paralyze (2026-12-31)

Decision 47. ESC, the installer and all patches are 0.29.1. **Update ESC and its patches together.** Spells and scrolls you already own change too.

- **Paralysis** holds an enemy for 25 s and costs 50 magicka, 2,000 gold (was 3 s for 10 magicka, 400 gold).
- **Medusa's Gaze** ends a fight: 30 s for everyone within 50 ft, for 150 magicka, 6,000 gold (was 8 s on one target for 40 magicka, 1,600 gold). It hits friends too, but never you. Its tag is now `[IP2+]`.
- **If you already know them, you need that much magicka to cast them now.**
- **Enemies paralyze you as before,** with Spider Touch and the new Petrifying Gaze. Nobody sells them.
- **Tinur's Hoptoad** is short: Jump 20 for 5 s, 5 magicka (was 20 for 300 s, 10 magicka). The landing hurts.
- **Levitate** 50, 100 and 220 for 5 s, for 20, 40 and 75 magicka (was 25, 50 and 100 for 10, 20 and 40). **Wild Levitate** costs 80 (was 100).
- **The Jump scrolls** are long and weak: Tinur's Hoptoad 10 (was 25), Ulm Juiceda's Feather 10 (was 12), both for 5 minutes.
- **Scroll of Celerity:** Speed 40 for 5 minutes (was 100 for 1 minute), and 25 gold (was 80). Its tag is now `[RFD1]`.
- **Soul Trap** costs 2 magicka (was 4) and lasts 30 s (was 60). **Scroll of Fphyggi's Gem-Feeder** costs 5 gold (was 40).
- **Tamriel Rebuilt patch:** Jumping and Waft of Lightness have Tamriel Rebuilt's own numbers again.

## 0.29.0 — Scrolls a little stronger than the spells (2026-12-31)

Decision 46. ESC, the installer and all patches are 0.29.0. Only scrolls change. Scrolls you already own change too.

- **A scroll is now 10 to 25% stronger than the spell it follows,** with a few exceptions. 59 of the 125 scrolls get a new effect. All values: [SCROLLS.md](docs/SCROLLS.md).
- **The number in a scroll's tag is the tier of its spell:** `[DHF3+] Elemental Burst: Fire` follows `[DHF3+] Fireball`. 53 tags change.
- **43 prices change, most of them down:** Healing 25 gold (was 50), the six Barriers 6 to 41 (were 40 to 150), touch damage 25 (was 50), Radrene's Spellbreaker 10 (was 40), Mark, Leaguestep and both Interventions 50. Lesser Domination 200, Black Storm and Ulm Juiceda's Feather 150 cost more.
- **Healing** heals 21-36 per second for 3 s, about 85 on average (was 75 at once).
- **Damage:** the elemental bursts and Hellfire hit 20 ft, like the balls. Most damage is a real roll now. Black Death does 85-170.
- **Flamebane, Frostbane and Shockbane:** 200% weakness for 30 s (was 50% for 60 s).
- **Weaker and cheap:** Ondusi's Unhinging opens locks up to 25 for 18 gold (was 40-60 for 150). Galmes' Seal locks at 5 for 8 gold (was 100 for 40). Night-Eye and Light 25 for 12 and 8 gold.
- **Weaker at the same price:** the elemental shield scrolls 35 (were 40), and the six Red scrolls absorb 25 of an attribute (was 30).

## 0.28.0 — Vanilla spellmaking, and something to spend gold on (2026-12-31)

Decision 45. ESC, the installer and all patches are 0.28.0. **Update ESC and its patches together.**

- **ESC works with mods that change how spells look.** It no longer changes the magic effects Paralyze, Absorb Health and Invisibility.
- **Spellmaking is vanilla again,** in magicka and in gold.
- **Spells cost twice as much gold in shops:** magicka × 40 (was × 20, vanilla × 10).
- **Absorb Health is expensive to unlock:** Absorb Health, its ranged version, Blood Tithe and Righteousness cost 125 magicka and 5,000 gold each. Buy one, then make your own. **If you already know one, you need 125 magicka to cast it now.**
- **Enemies have their own Absorb Health spells:** Leeching Bite, Leeching Touch and Leeching Bolt. Creatures of other mods get them too.
- **Vampire Touch is stronger:** 20-40 health (was 10-30) for 8 magicka, and it never fails.
- **Elemental shields give back 50% of their strength as damage** (was 60%).
- **Many first spells are cheaper to cast:**
  - 2 magicka: Light (was 5), Fire, Frost and Shock Barrier (were 3).
  - 3 magicka: First Barrier (was 5), Resist Fire, Frost and Shock (were 4), Free Action (was 5), Vivec's Mercy (was 10), Cure Poison, Vivec's Kiss, Fenrick's Doorjam, Poet's Whim, Variable Resist Fire, Frost and Shock (were 5).
  - 4 magicka: Feather, Night-Eye (was 10), Minor Fire Bite, Minor Frostbite, Telekinesis, Soul Trap by touch, Turn Undead, Seryn's Blessing, Strong Resist Poison and all single bound items (were 5).

## 0.27.0 — Spells sorted by what they do (2026-12-30)

Decisions 42, 43 and 44. ESC, the installer and all patches are 0.27.0. **Update ESC and its patches together,** or your list shows two kinds of tags.

- **New tags, one more letter for the family:** `[DF1] Minor Flamebolt` is now `[DHF1] Minor Flamebolt`. Spells that do the same job stand together in your list: all attacks, poison included, all resistances to damage, the elemental shields, the heals, hiding, detecting, teleporting. 719 of 1,007 names change, patches included. Only the tags: no spell gets another effect, cost or price. [How to read a name](docs/SPELLS.md#how-to-read-a-name).
- **Merchants sell five spells that nobody sold:** Great Resist Shock (Fanildil, Ebonheart), Fortify Alchemy and Assured Unseen Wisdom (Nerile Andaren, Mournhold), Noise and Cruel Earwig (Estirdalin, Balmora). Now all 452 spells in the list can be bought.
- **All rules for enemies are in `enemy_spells.lua`,** also the spells that enemies with their own list lose. If you edited this file, make your changes again in the new one.
- **Mistakes in `enemy_spells.lua` and `merchant_spells.lua` are easier to find:** capital letters no longer matter, and `openmw.log` names unknown spells, merchants and schools.
- **For whoever builds ESC:** `VERSION` holds the only version number, and `tools/build.py` builds everything with one command.

## 0.26.1 — Weaknesses for each element, and easier shopping (2026-12-29)

Decision 41. ESC, the installer and all patches are 0.26.1.

- **Weakness to Fire, Frost and Shock are separate spells,** three tiers each: 25, 50 and 100% for 30 s, for 2, 5 and 10 magicka. Weakness to Elements, all three in one, stays as an extra for 5, 10 and 20. 452 spells are for sale (were 443).
- **The first Resist Fire, Frost and Shock are easier to find:** Sharn gra-Muzgob (Balmora), Lloros Sarano (Ald-ruhn), Ygfa (Pelagiad), Elynu Saren (Suran), Idonea Munia (Vivec) and Eldrilu Dalen (Vos) sell them. Scelian Plebo (Wolverine Hall) also sells the one for shock.
- **So are Fire, Frost and Shock Barrier:** Marayn Dren (Balmora), Orrent Geontene (Ald-ruhn) and Medila Indaren (Caldera). Malven Romori (Vivec) also sells the one for shock.
- **Detect** costs 2 magicka for keys (was 10), 3 for creatures (was 20) and 4 for enchantments (was 5). Tevral's Hawkshaw, the weaker one for keys, costs 1 (was 5).
- **Weakness spells you bought in 0.26.0 change:** Weakness to Elements becomes the strongest one for fire, frost or shock, and the second tier for Magicka and Poison becomes the first for frost and fire.

## 0.26.0 — The missing tiers, fair drains, and spells for creatures (2026-12-29)

Decision 40. ESC, the installer and all patches are 0.26.0.

**For sale: 443 spells (were 359)**

- **Damage has six full tiers:** Minor, Lesser, no word, Greater, Dire, Daedric. Fire, frost, shock, poison and Damage Health each have a **Bite** (touch) and a **Bolt** (one target) in every tier. Fire, frost and shock have a **Ball** (area) from tier 3 on, poison has two clouds.
- **Gimmicks** in tiers 2, 3 and 5, such as Firefist, Scorch, Flash Freeze and Overload. **Blasts**, half element and half true damage, in tiers 4 and 6 instead of the storms. **Pyrolysis, Cryolysis and Electrolysis** mix an element with poison. **Enemies Explode** is the big fire spell of tier 6.
- **Many old spells have new names.** Vanilla's Fireball is now Minor Flamebolt, and Fire Storm is Fireball. Damage lands at once, and only the balls, blasts and clouds have a large area.
- **Restore Fatigue has eight spells** (had two), three of them for 300 s. **Four more heals:** Greater Hearth Heal and Veloth's Mercy for you, Great Heal Companion and Healing Word for others.
- **Nine weaknesses in three tiers,** for 1 to 20 magicka. Weakness to Elements is fire, frost and shock in one.
- Also for sale: Vivec's Wrath, Blood Tithe and Absorb Health from a distance.
- **23 spell merchants sell the new spells,** by their own rank in the guild or the Temple. You can edit the list: `scripts/ESC/merchant_spells.lua`.

**Drains and Sanctuary**

- **Damage Fatigue and all Drain spells** are stronger, cheaper, or both. Drain Fatigue is 100 to 400 for 10 s, attributes mostly 40 for 60 s for 10 magicka, skills 25 for 2 to 10.
- **Sanctuary** costs 10 (was 15) and **Shadow Weave** 20 (was 35).

**Enemies**

- **Creatures have their own sets,** the same for every version: Flame, Frost and Storm Atronachs, Golden Saints, Winged Twilights, Alits, Kwama Warriors, the Bull Netch, Centurion Spiders, Spheres and Steam Centurions, Ogrims. 42 creatures. These spells never fail.
- **Mages** use the new bolts and balls up to tier 3. They never cast Blasts or clouds, which would hit their friends, and they knock you out with Wearying Touch instead of Sleep. Ascended Sleepers and 14 Dagoths throw Fireball and Frostball instead of the storms.

**Patches:** Heal True (Tamriel Rebuilt) costs 35 instead of 45, and six tags of that patch have new numbers.

## 0.25.0 — Mages that fight like their class (2026-12-27)

Decision 39. ESC, the installer and all patches are 0.25.0.

- **Enemies get their spells from ESC's own table** instead of vanilla's rules. A mage knows the best spell for each job of the schools of their class, about 9 instead of 24, and every one has a use in a fight. No spell costs more than a third of their magicka.
- **Similar mages differ:** up to four equal spells share a job, and each person always gets the same one.
- **Every enemy with Destruction as a class skill knows a poison.**
- **Three new spells that only enemies know,** for mages who are too weak for the better ones: the poisons Netch Sting (1-2 for 60 s, 25 magicka) and Scathebloom (1-2 for 75 s, 30), and Blood Tithe (Absorb Health 5-25 by touch, 15).
- **Elemental shields are back for enemies,** one for each mage of Alteration. So is Viperbolt.
- **Only Toxic Cloud poisons an area.** Poison, Poisonbloom, Viperbolt and Corruption (Denizens patch) hit one target. Enemies whose spells the game picks no longer get Toxic Cloud, because it hit their friends.
- **No enemy knows Rapid Regenerate** any more, not even the 11 whose spells Bethesda chose by hand. Those people keep the rest of their list as in 0.24.0.
- Nothing changes for spell sellers and what they sell.
- You can edit the table: `scripts/ESC/enemy_spells.lua`.

## 0.24.0 — A smaller gamble, and enemies with more attacks (2026-12-27)

Decision 38. ESC, the installer and all patches are 0.24.0.

- **Reflect and Spell Absorption** are 3, 5, 8, 10 and 13% for 2, 5, 10, 20 and 50 magicka (were 5, 8, 12, 16 and 18% for 2, 5, 25, 45 and 100). They still last 300 s, and the Wild ones don't change.
- **Enemies no longer get protection spells that they never cast:** Reflect, Spell Absorption, Strong and Great Resist Fire, Frost and Shock, and the wards. 104 kinds of people in the main game know more attack spells instead. Sellers and people whose spells Bethesda chose by hand keep theirs.
- The patches only have the new number.

## 0.23.0 — Shields that hurt, and resistances worth casting (2026-12-27)

Decision 37. ESC, the installer and all patches are 0.23.0. All numbers are in [docs/SPELLS.md](docs/SPELLS.md).

- **Elemental shields** hurt whoever hits you: 60% of their strength instead of 10%. They are 10, 20 and 30 for 60 s, for 3, 10 and 20 magicka (were 10, 40 and 80 for 5, 30 and 85). This counts for enchanted items and enemies too. Cold Aura is 10 (was 5).
- **Shield and the Barriers** cost 2, 5, 10, 15, 20, 25 and 30 magicka (were 10 to 100). Shield gives 5 armor (was 10) and the First Barrier 10 (was 15); the scroll of The First Barrier follows.
- **Resist Fire, Frost and Shock** are 20, 30 and 40% for 4, 21 and 30 magicka (were 20, 50 and 75% for 20, 60 and 110). All three together give 90%.
- **Resist Poison** is 30, 40 and 55% for 3, 5 and 10 magicka (was 50, 70 and 90% for 5, 10 and 20). **Resist Magicka** is 10, 15 and 20% for 3, 15 and 25 (was 10, 20 and 30% for 5, 15 and 25).
- **Resistances to diseases and paralysis,** and the Variable resistances, are cheaper.
- **Reflect and Spell Absorption** last 300 s (were 30 s) and are a small chance: 5, 8, 12, 16 and 18% for 2, 5, 25, 45 and 100 magicka (were 10 to 40%). The Wild ones are 1-8% for 5.
- **Cheaper:** Weakness to Fire 2 magicka and the Dire Weaknesses 10; Blind 2, 10 and 5; Sound 2, 5 and 10; Burden 2 to 45 (was 10 to 100); spells that take fatigue or magicka 5 to 35; spells that drain an attribute or skill 5 less.
- **48 harmful spells that nobody sells** no longer keep vanilla's weak version: elemental shields of some creatures, weak drains and absorbs, Shard, Frenzy Humanoid, Command Beast, and the traps on about 150 locks. Most traps change little; the Master Poison Trap is slow and long now.
- **Five spells do what their name says:** Absorb Intelligence, Luck and Willpower at range (all took Agility), Drain Acrobatics (took Sneak) and TouchDrain Alteration (took Destruction).
- **Patches:** the spells that copy one of these follow it. Falling First Barrier of Tamriel Rebuilt is 10 for 60 s and 50 for 20 s, for 15 magicka (was 15 and 45, for 40).

## 0.22.0 — Dremora fire, and more dangerous Hungers (2026-12-27)

Decision 36. ESC, the installer and all patches are 0.22.0.

- **Dremora** cast **Deadlands Brand** (10 magicka): 20 fire and 40 fatigue damage at once, then 1-3 fire and 1-5 fatigue per second for 10 s. Summoned Dremora know it too.
- **Dremora Lords,** Khash-Ti Dhrur and Lord Dregas Volar cast **Deadlands Pyre** (20 magicka) instead of Fire Storm: 40 fire and 100 fatigue damage at once, then 1-5 fire and 1-10 fatigue per second for 10 s.
- **The patch for More Deadly Morrowind Denizens** and the two merged patches include *MDMD - Creatures Add-On*, whether you use it or not. If you use it, load it above the patch.
  - Dremora also summon a Clannfear, and Dremora Lords a Dremora.
  - Hungers also know Hunger's Feast (55 magicka): it breaks your armor and weapon, tires you and paralyzes you for 5 s, from a distance.
  - Ghosts, bonewalkers and bonelords keep ESC's spells.
- The other two patches only have the new number.

## 0.21.0 — Ranged curses, and patches up to date (2026-12-27)

Decision 35. ESC, the installer and all patches are 0.21.0: they share one number from now on.

- **All curses are ranged.** 24 were by touch, such as Ghost Curse. Ghosts no longer have to chase you before they can use their second spell. Effects and magicka stay the same.
- **Tamriel Rebuilt patch:** its Illusion spells follow the cheaper costs of 0.19.0: Living Statue 30 (was 45), Halt and Light that Holds 50 (were 75), Dazzling Flourish 50 (was 65), Spider's Crawl 40 (was 65), Blindfold and Arvs' Confounding 50 (were 60), Light that Blinds 80 (was 90), Etherealness 40 (was 50). Thunderclap has Sound 60 (was 80), as in Tamriel Rebuilt.
- **The other patches** were checked against ESC and needed no new values. The merged patch All Patches follows the one for Tamriel Rebuilt.
- **Known:** *MDMD - Creatures Add-On* replaces ESC's spells of ghosts, bonewalkers, bonelords, Dremora and Hungers when it loads below ESC. Put it above ESC to keep ESC's.

## 0.20.0 — Enemies waste less magicka (2026-12-27)

Decision 34. ESC and the installer are 0.20.0. The patches don't change.

- **Enemies no longer get spells that hardly matter in a fight:** everything that absorbs an attribute, whatever lowers Willpower or Personality, and Drain Enchant, Alchemy, Athletics, Acrobatics and Sneak. Other spells take the places. 207 kinds of people in the main game change.
- **Less poison:** they don't get Viperbolt either. Deadly Poison and Poisonbloom stay.
- You can still buy all of these, and people whose spells Bethesda chose by hand keep theirs.

## 0.19.0 — Fair Illusion costs, quick wards, and the Denizens' own design (2026-12-26)

Decisions 32 and 33. ESC and the installer are 0.19.0. The patch for More Deadly Morrowind Denizens and the two merged patches are 0.14.0; the other two don't change.

- **Invisibility** costs about what it did in vanilla: Brevusa's Averted Eyes 10 (was 20), Invisibility 30 (was 60), Concealment 80 (was 120), Hide 40 (was 80).
- **Sanctuary** is stronger and cheaper, for 60 s: Sotha's Grace 10 for 3 magicka (was 1-20 for 10), Sanctuary 25 for 15 (was 20 for 25), Father's Hand 5-25 for 5 (was 5-40 for 30 s, 20 magicka).
- **Blind** spells that are for sale are all by touch: Crying Eye 25 for 2 magicka (was 20 at range for 5), Alad's Caliginy 50 for 30 (was 25), Erelvam's Wild Sty 5-75 for 10 (was 20-60 for 15). Elevram's Sty and Baleful Suffering, two scrolls, follow them.
- **Paralysis** lasts 3 s for 10 magicka (was 5 s for 25) and **Medusa's Gaze** 8 s for 40 (was 15 s for 75).
- **Wards** block 95% for 5 seconds, to stop one spell or pass one trap: Flameguard, Frostguard and Shockguard for 7 magicka (were 30 s for 75), Poisonguard for 3 (was 600 s for 25), Magickguard for 4 (was 50% for 300 s, 45 magicka).
- **More Deadly Morrowind Denizens:** the enemies' spells have the mod's own effects again, except for four that Remmy redesigned and two poisonous ones. Fights are more dangerous: paralysis lasts up to 10 s and can come again at once. Paralysis spells no longer fail because of a drain that the patch had added.

## 0.18.0 — Fair Sound and cheaper Silence (2026-12-26)

Decision 31. ESC and the installer are 0.18.0. The patches don't change.

- **Sound** spells have one effect for 30 s instead of a weak and a strong one, and cost about what they did in vanilla: 5, 10 and 15 magicka (were 5 to 40).
  - Noise, Cruel Noise and Dire Noise hit one target: 15-20, 25-30 and 35-40%.
  - Earwig, Cruel Earwig and Dire Earwig hit an area of 25, 30 and 35 ft: 10-15, 20-25 and 30-35%.
  - Wild Earwig is the gamble: 5-50% in 27 ft for 15 magicka.
- **Silence** costs 15 (was 25) and **Far Silence** 30 (was 50), as in vanilla. They keep their 10 and 20 s.

## 0.17.0 — Fewer odd spells, and a Blind that hurts (2026-12-26)

Decision 30. ESC and the installer are 0.17.0. The patches don't change.

- **Enemies lose the odd spells that the game itself adds** to the script's picks: Great Open, 5% Dispels, tiny elemental shields, weaknesses to diseases, weak drains and more. About 510 kinds of people in the main game lose about 10 each, also in an older save. They keep what vanilla's rules pick, plus four useful extras: Troll's Blood, Strong Heal Companion, Shard and Ghost Guard.
- **Thirteen odd spells go even if vanilla's rules pick them,** such as Test Spell. Spell sellers and people with a hand-written spell list keep theirs.
- **Cures by touch:** only sellers know Seryn's Gift and Cure Poison on Touch now. A poisoned enemy without another cure wasted its magicka on them, and they can't cure itself.
- **Blind** is a real threat: 40% for 30 s, 15 magicka. The one that blinded its own caster (10% for 10 s) is now thrown at you, and enemies with Illusion 40 or more know it, 149 kinds of people in the main game. The one by touch (was 20% for 10 s, 10 magicka) is as strong. Arara Uvulas teaches you that one.

## 0.16.0 — Curses (2026-12-26)

Decision 29. ESC and the installer are 0.16.0. The patches don't change.

- **People no longer get curses** from the script. 99 kinds of people in the main game lose theirs, also in an older save. 14 have one in the game's own files and keep it, such as the Ordinators.
- **The undead and the Daedra get them:** 40 creatures know one more curse. Grave Curses go to the common dead, Dread Curses to the strong dead, plain Curses to the Daedra, and Blood Curse to the Dremora. ESC changes 71 creatures now (was 38).
- **Curses follow one ladder:**
  - Blood Curse: Fatigue costs 5 magicka (was 20) and takes 1 fatigue per second (was 1-2).
  - Grave Curse Agility, Speed, Intellect and Health take 1 fatigue per second (was 2). Grave Curse: Fatigue takes 1 (was 3) and drains 50.
  - Grave Curse: Magicka takes 1 magicka per second (was 2 fatigue, and a drain of 30 magicka).
  - Curse Fatigue and Curse Endurance take 1-2 fatigue per second (was 1 health). Dread Curse: Fatigue takes 2-4 (was 1 health).
  - Dread Curse Intellect and Magicka are stronger: 3-5 at once, then 2 frost damage or 2 magicka per second, for 30 magicka (was 25).
- **Installer:** one page with all patches, separate and merged. The last page is gone.

## 0.15.0 — Antidotes, new file names and merged patches (2026-12-26)

Decision 28. ESC and the installer are 0.15.0, all patches 0.13.0. No spell, scroll or creature changes.

- **Antidotes:** Potion of Cure Poison costs 3 gold (was 20) and weighs 0.1 (was 1). The two Spoiled Cure Poison Potions cost 1 (were 10) and weigh 0.1 too. VARI changes the same potions, so load ESC after VARI.
- **New file names:** `[ESC] - [Every Spell Counts].ESP` and `.omwscripts`, and `[ESC] - [Tamriel Rebuilt].ESP` and so on for the patches. **Remove the old files** and enable the new ones.
- **Two merged patches:** More Deadly Morrowind Denizens + Beware the Sixth House, and All Patches. They play the same as the separate ones. Each needs all of its mods.
- **Installer:** a first page asks whether you want a merged patch or separate ones.

## 0.14.0 — Damage, costs and the dead (2026-12-26)

Decision 27. ESC and the installer are 0.14.0, the patches for Tamriel Rebuilt and More Deadly Morrowind Denizens 0.12.0. The patch for Beware the Sixth House doesn't change.

**Spells you can buy**
- **Cheaper from 31 magicka on,** and so are their prices: Summon Golden Saint 145 (was 165), Winged Twilight 135, Storm Atronach 95, Daedroth 85, Hunger 75, Dremora and Frost Atronach 70, Bonelord 65, Clannfear and Flame Atronach 55, Greater Bonewalker 40, Least Bonewalker, Skeletal Minion and Scamp 30. Bound items cost 5 (were 6).
- **Shock** hits a bit harder: Shock 1-20, Spark 2-25, Shockball 2-45 (15 magicka), Lightning Bolt 10-60 (25). Greater Shockball costs 20, Lightning Storm 25, Shockbloom 30.
- **Fire Storm, Frost Storm, God's Fire and God's Frost** have no burn or chill any more, because they already last. The Storms cost 20, the God spells 120. **Cruel Firebloom** is vanilla's 10-16 again, for 5.
- **Poison:** Poison 1 for 25 s and Poisonous Touch 1 for 45 s, both 5 magicka. Poisonbloom 1-2 for 90 s (40), Viperbolt 1-2 for 120 s (45), Deadly Poison 1-2 for 300 s (45), Toxic Cloud 1-3 for 150 s (60), Potent Poison 2-4 for 300 s (70). Black Hand costs 5.
- **Absorb Health** is 5-40 for 30 magicka (was 5-52 for 35).

**Enemies**
- **No more hidden damage bonus:** 18 spells that only enemies cast were stronger than Remmy's rules allow. They follow the same rules as the others now. Hand of Vivec is vanilla's 50 of each for 3 s, for 90 magicka.
- **Vivec's Wrath:** 10-20 fire, frost, shock and health, 20% more over 2 s, area 25, 30 magicka.
- **New spells for the dead,** ranged, with an element, health and fatigue: Ghostly Chill, Ancestral Chill, Dwemer Chill, Greater Dwemer Chill, Grave Fire (bonewalkers), Greater Grave Fire and Grave Lightning (bonelords). Deathly Chill is 40-70 frost now. Grave Chill is gone. Their magicka lasts for 2 to 4 casts, by calculation.
- **One real roll again** for Dire Shockball, Wild Shockbloom, Gedna's Damage and the attributes in Wrath of Dagoth.

**Patch for Tamriel Rebuilt**
- **TR's own damage:** no burn, no chill, and lower costs for most damage spells. Ignite Foe is TR's 1-5 for 60 s again. Lifesteal costs 60 (was 35).
- **Poison of Mephala** is Poison 1 and Blind 25, both for 120 s, for 25 magicka.
- **Flameblast, Conduction and Sigillah's Mind Blast** roll their damage once, as in TR. The patch had lost that by mistake.

**Patch for More Deadly Morrowind Denizens**
- **ESC's design comes first now:** 124 of the 147 spells change. Costs follow strength (5 to 40 magicka), fire and frost are a hit with a burn or chill, shock is one cheap hit, poison is slow, curses last 300 s, most summons 60 s. Paralysis is shorter and has a side effect of about 30 s that keeps the enemy from repeating it at once.
- **28 spells** roll their damage once, as in the mod. The patch had lost that by mistake.

## 0.13.0 — The Sixth House (2026-12-25)

Decision 26. ESC and the installer are 0.13.0, the patch for Beware the Sixth House is 0.12.0. The other two patches don't change.

**ESC and the patch: the seven Ash Vampires**
- **Speed 50** (was 4, and 15 with Beware the Sixth House), so that their Hands reach you when you walk. You can still run away.
- **Uthol:** his Wrath absorbs 1-100 Luck (was 40) and 1-3 fatigue per second (was 3). His Hand is a Weakness to Magicka of 1-100% for 2 s, Damage Health 1-50, and Absorb Health, Absorb Magicka and Damage Fatigue 1-20 (was Damage Health 10-110).
- **Vemyn:** Wrath and Hand also paralyze for 2 s. His Hand takes 80-120 fatigue (was 40-60).
- **Tureynul:** his Wrath gives Weakness to Shock 100% (was 50%). His Hand also damages Strength by 1-5.
- **Odros:** his Wrath also takes 1-3 fatigue per second, his Hand 40-60 fatigue.
- **Araynys:** his Hand has a Dispel of 50% on himself. **Gilvoth:** his Hand also silences for 5 s.

**Patch for Beware the Sixth House**
- **ESC's design comes first now.** The Ash Vampires have the same 14 spells as in ESC, instead of the mod's.
- **Wrath of Dagoth** hits at once: 40-80 health, 30-60 fatigue, 30-90 magicka, and 1-5 of five attributes.
- **Dagoth's Desire** drains 40 health and 40 Willpower for 60 s (was 15 health for 30 s). **Dagoth's Fury** burdens with 200 for 5 s (was 100 for 15 s), with 10-40 fire. Both cost 20 magicka (were 40 and 50).
- **Eleven ash ghouls** throw Flamebolt, Greater Frostball or Lightning Bolt. Before, they knew only Ash Feast, or nothing.

## 0.12.1 — Hands on touch (2026-12-25)

Decision 25. ESC and the installer are 0.12.1; the patches don't change.

- **The Hands of the seven Ash Vampires are touch spells again,** as in vanilla. Their damage and costs stay. Every Wrath was already ranged and stays so.
- **Known problem:** the brothers are very slow (Speed 4), so whoever keeps away from them only meets their Wrath.

## 0.12.0 — Curses, mini-bosses and new name tags (2026-12-24)

Decisions 20 to 24. ESC and the installer are 0.12.0, the three patches 0.11.0. (0.11.1 was never released; its one change is in here.)

**Names**
- **New tags:** one letter per effect, at most four letters and numbers, and symbols: `[DFiA3] Fire Storm` is `[DF3+] Fire Storm`. All spells and scrolls, patches included. [How to read a name](docs/SPELLS.md#how-to-read-a-name).
- **Tier numbers** follow strength: Regenerate 3, Rapid Regenerate 4, Blessed Touch 2, Holy Touch 3, Saintly Touch and Saintly Word 4.

**Spells you can buy**
- **Levitate** spells last 5 s: 25, 50 and 100 for 10, 20 and 40 magicka. Wild Levitate still lasts 60 s. Scrolls don't change.
- **Slowfall** is 5 instead of 100, so you fall quickly and land safely.
- **Poison** lasts 30 s and **Poisonous Touch** 60 s again.
- **Drain Fatigue** spells cost 10 to 30 magicka (were 25 to 75). The strong ones last 10 s, Wearying Touch drains 50 for 30 s. The six Grey scrolls drain 50 instead of 100. New characters can't start with Exhausting Touch.
- **Weakness to Common Disease** costs 2 and does only that.

**Enemies**
- **A shorter spell list:** people who don't sell spells no longer know the Burden and Weary spells, the strong Drain Fatigue spells, the five Dire Weaknesses, and Fire, Frost and Lightning Shield with their Strong versions. Sleep and Crushing Burden need 65 in their school. So they use poison and other attacks more often. Applies to a running game too.
- **Curses:** 35 curses damage an attribute once and then last 300 s, or until the caster dies. The three Ash Curses don't change. People can still know Blood Curse and Ghost Curse.
- **The dead throw frost:** Ghostly Chill, Grave Chill and Deathly Chill are new. 24 creatures get them or another spell, also some that had magicka but no spell.
- **The seven Ash Vampires** have new spells: Wrath is a debuff for the whole fight, Hand is immediate damage from a distance.
- **Life Force** absorbs 1-2 health, fatigue and magicka for 300 s, for 5 magicka. **Ash Feast** drains 10-50 health, for 5. **Dagoth's Bosom** drains 100 fatigue for 60 s, for 20.
- **Kwama Poison** is 1-2 for 60 s (was 2 for 30 s). **Shalk's Fire Bite** has vanilla's damage again, plus the burn.
- **The Blighted Shalk** has enough Intelligence for its spell.

**Patches**
- **Beware the Sixth House:** the new Ash Feast; Dagoth Ralas has enough Intelligence for his spells; three of its ash ghouls are in the patch, so that ESC doesn't undo them.
- **Tamriel Rebuilt:** the Plaguebearer Lich has enough Intelligence; its Centurion Spiders' Poison does 30 damage.
- **More Deadly Morrowind Denizens:** only the new names.

**Tests:** the engine test `npcs` knows the shorter list.

## 0.11.0 — Every enemy can cast (2026-12-24)

Some enemies could never cast their spells, and others stopped after the first cast (decision 19). ESC and the installer are 0.11.0, the three patches 0.10.0.

- **Weak creatures get a spell they can pay for:** five Centurion Spiders know Poison instead of Poisonbloom, and the Goblin Grunt knows Veloth's Grace instead of Rapid Regenerate.
- **These enemy spells always succeed now:** Life Force (also 5 s instead of 30), Wrath and Hand of Odros, Wrath and Hand of Endus, Eddard's Wrath, Absorb Magicka [Ranged]. Nobody sells them.
- **Gedna's Damage:** its poison is 30 per second for 5 s again (was 3 for 60 s), so it can be cast again soon.
- **Gothren's Gout:** its poison is 2 per second for 5 s again (was 1 for 30 s), so Gothren can repeat it.
- **Rapid Regenerate** costs 85 (was 90).
- **Patch for Tamriel Rebuilt:** three Centurion Spiders and a Vermai get a spell they can pay for, and five plaguebearers enough Intelligence for theirs. Seven spells go back to TR's own durations for their side effects: Poison of Mephala, Poison Sting, Judgement Ordained, Mother's Ire, Power of Oblivion, Light that Engulfs, Sigillah's Mind Blast. Purify has its random Sanctuary back.
- **Patch for Beware the Sixth House:** shorter side effects for the Wrath of Gilvoth and the Wrath and Hand of Endus.
- **Patch for More Deadly Morrowind Denizens:** 12 spells go back to the mod's own durations for their poison or drain.
- **The plugins now also hold creatures:** six in ESC, nine in the Tamriel Rebuilt patch.
- **Engine tests `spells` and `patches`** also check which spells always succeed, and that the changed creatures have the magicka for their spells.

## 0.10.0 — Poison (2026-12-24)

Poison should be a threat that you prepare for, not something to abuse (decision 18). ESC and the installer are 0.10.0; the patches don't change.

- **Weaker cheap poisons:** Poison lasts 15 s (was 30), Poisonous Touch 30 s (was 60).
- **Dearer strong poisons:** Poisonbloom 45, Viperbolt 50, Deadly Poison 50, Toxic Cloud 65, Potent Poison 75, each 5 more. Poisonbloom is tier 3 now: `[DPoA3] Poisonbloom`.
- **Dire Weakness to Poison:** 200% (was 50%) for 20 magicka (was 35). Poison then does three times its damage, even through some resistance.
- **Bandit's Cure:** a new spell that cures the caster's own poison for 3 magicka. Nobody sells it. ESC's script gives it to people with Restoration 20 or more who aren't vendors.
- **Preparing for poison is cheaper:** Strong Resist Poison 10 (was 15), Greater Resist Poison 20 (was 25), Poisonguard 25 (was 40). Cure Poison costs 5 (was 3).
- **Bigger areas:** Fire Storm, Frost Storm, Lightning Storm and Toxic Cloud 35, God's Fire and God's Frost 40, Dire Earwig 30, Crushing Burden of Sin 25, Poisonbloom and Shockbloom 20, Shockball, Greater Shockball, Lightning Bolt and Dire Noise 15. Viperbolt is smaller: 5.
- **Engine test `npcs`** also checks who knows Bandit's Cure.

## 0.9.0 — First test version (2026-12-23)

The first version with a number: ESC itself, three patches (all 0.9.0) and an installer. Nobody has played it yet. It becomes 1.0.0 after Remmy has. The sections below are the steps that led to it, newest first.

### Installer (2026-12-23)

- **One download:** a FOMOD installer with ESC and the three patches, for mod managers. It also works by hand (decision 17).
- **GitHub builds it.** Every merge to `main` renews the download "Latest test build", and every new version number gets a release of its own.
- **The files moved:** ESC is in `main/ESC - Every Spell Counts/` now. If you use this repository as a data directory, change the path to that folder.

### Patches for two enemy mods (2026-12-23)

Two new patches (decision 16): **Beware the Sixth House** (18 spells) and **More Deadly Morrowind Denizens** (147 spells). ESC itself doesn't change.

- Their spells get ESC's name tags, and ESC's durations where they fit. Effects, reach, area and strengths stay, with two repairs in Beware the Sixth House.
- With a patch, the load order of ESC and the other mod no longer matters. The patch loads after both.
- **Every patch has a version now,** starting at 0.9.0. It is in the plugin's description and in the patch's `about.json`.
- **One tool for all patches:** `tools/build_patches.py` replaces `build_tr_patch.py`. It also stops if a patch would take an auto-calculated spell away from NPCs.
- **Engine test `patches`** replaces `tr`: every patch alone, all together, and with each parent missing.
- **Tag letters:** `Pro` also for spells that absorb skills: `[MAProT] De-Fend`.
- The README lists two mods that need no patch: Bloodmoon Rebalance and Tribunal Rebalance.

### Patch for Tamriel Rebuilt (2026-12-23)

A new `patches/` folder with a first patch (decision 15). ESC itself doesn't change. The 72 spells that Tamriel Rebuilt's vendors sell get ESC's name tags, durations, strengths and magicka. They keep TR's effects. Seven fire and frost spells burn on or linger like ESC's. Every value is in `patches/Tamriel Rebuilt/SPELLS.md`.

- **New tag letters:** `Pro` (proficiency) for spells that restore skills: `[RRPro] Restore Finesse`. ESC itself has none.
- **Build:** `tools/build_tr_patch.py` (now `build_patches.py`) stops if a patch adds, removes or moves one of the other mod's effects.
- **New engine test:** `tr` (now `patches`) loads the patch with Tamriel Rebuilt's real files.

### Name tags (2026-12-22)

All 456 spells and 125 scrolls in the plugin start with a tag: `[DFiA1] Fireball` is Destruction, Fire, Area, tier 1, and `[RRF2] Stamina` is Restoration, Restore, Fatigue, tier 2 (decision 13). `docs/SPELLS.md` explains the letters. No effect, cost or price changes.

- **The vanilla names are back** after the tag. A few are shorter to fit 31 characters.
- **Creature spells** have a tag too.
- **Scrolls** drop "Scroll of". Prince Ov's Brightball and Radrene's Spellbreaker are spelled right now. Nine special scrolls (quest items and unique finds) keep their vanilla name.
- **Build:** `spell_tags.py` stops the build if a tag doesn't fit the spell's effects, and no two spells may share a name.

### Scrolls (2026-12-22)

113 of the 134 vanilla scrolls changed: 102 prices and 99 effects (decision 12). Every value is in `docs/SCROLLS.md`.

- **Prices:** most ordinary scrolls cost 40-120 gold. The cheapest are the Detect scrolls (10), Inasi's Mystic Finger (20), Summon Skeleton (25) and the water scrolls (30-40). The two scrolls that open locks cost 150 (Ondusi's Unhinging) and 300 (Ekash's Lock Splitter). Windwalker, Golden Saint, the Ninth Barrier and the two big Dominations keep theirs.
- **Durations:** the same as the spells and VARI's potions. Adventure scrolls (water, light, Feather, Hoptoad) last 300 s, regeneration 100 s, fights 60 s, and Detect, Telekinesis, Charm and Heartwise 5 s. The exceptions are in DESIGN §16.5.
- **Strengths and personalities:** also the same as the spells and potions. Celerity is Speed 50, elemental shields 40, Weakness 50, Demoralize 85, Frenzy 55, Detect 150. Fire burns on, frost lingers, poison is slow and long, and Damage Health and Absorb Health are instant. Scrolls named after a spell do what that spell does (Flameguard 95% for 30 s, Hoptoad Jump 20 for 300 s, Feather with Jump). The exceptions are in DESIGN §16.6.
- **Restoring is instant**, also for three spells: Veloth's Grace (20 health), Rest of St. Merris (100 fatigue) and Stamina (400 fatigue). Same totals and magicka as before.
- **Healing:** 75 health at once for 50 gold (was 50 in 5 s for 107). Purity of Body heals 50 and cures poison too (was 200).
- **Vigor:** 2 fatigue per second for 300 s (was 5 for 120 s), now 50 gold.
- **Invisibility:** still 60 s, now 100 gold.
- **Useless scrolls now work:** calm, fear, frenzy, Burden, Blind, Charm, Weakness, Resist, elemental shields, Detect, Telekinesis, Feather and more.
- **Barriers:** as strong as the ESC spells of the same name (Shield 15-60), for 60 s. Ninth Barrier: Shield 90 and Resist Fire, Frost and Shock 75% for 60 s.
- **Twins split:** Breva's Averted Eyes, Spelltwist and Windform are no longer copies of Invisibility, Spelltrap and Windwalker.
- **Attribute scrolls:** Grey drains 30 from a distance, Red absorbs 30 by touch, Black damages 50 by touch. Each has a second effect.
- **Weaker:** Manarape gives 100 magicka (was 225), the Black family takes 50 of an attribute (was about 100).
- **Domination:** level 10 / 20 / 50 for 60 s (was 6 / 10 / 20 for 20-30 s).
- 21 scrolls keep their vanilla effect and price (12 of them get a tag, see above), and all shops and loot lists stay vanilla.

#### Tools
- The scroll table is part of the build. `sync_spells.py` checks it against the master files and stops if a scroll is a worse copy of another or breaks a convention of the spells.
- `make_spell_list.py` also writes `docs/SCROLLS.md`. New engine test: `scrolls`.
- The engine test `effects` waits longer before it counts who came back; it sometimes failed for no good reason.

### Leaner NPC script (2026-12-22)

No gameplay change: all 1,939 auto-stat NPCs get the same spells as before.

- `npc_spells.lua` works out an NPC's spells about 3.5 times faster (100 instead of 358 microseconds per NPC type, measured in OpenMW). It keeps each race and class in memory instead of reading it again for every NPC, and rules out spells an NPC can't cast before looking at the details.
- `npc_spell_data.lua` takes less than half the memory (147 KB instead of 342).
- Removed the script's check mode and `DEBUG` switch. `dev/engine_tests` does that job better. The script now looks at the spells, not at the plugin's file name, to see if ESC is loaded, so it also works from a renamed or merged plugin.

### Public spell list (2026-12-22)

- Added `docs/SPELLS.md`: every spell for sale with its effect, magicka, skill and gold, made from the plugin by `tools/make_spell_list.py`. CI checks that it is up to date.
- `docs/DESIGN.md` is shorter: it keeps the rules and reasons and no longer copies the values.

### Every spell works (2026-12-22)

84 spells for sale changed (decision 11). (T) is Touch, (R) is Ranged; the last number is magicka.

#### Fear, anger and courage
- Demoralize Humanoid (T) / (R): 85 for 10 s, 15 / 20. Demoralize Creature 20, Beast (area) 30. They were 5 for 10 s, which did nothing.
- Frenzy: 55 for 10 s, 15 for people and 5 / 10 for creatures.
- Rally: 85 for 30 s, and it restores 5 Fatigue per second. 5-15.
- Turn Undead: every spell is 85; they differ in duration (10, 30, 60 s), range and area. 5-35. Blessed Touch can fail now.

#### Burden
- Burden lasts 10 s (15 s for the Crushing ones) instead of 30, because an overloaded foe can't move at all. Weary's weight drops by 100 for 10 s; its Fatigue damage stays.

#### Drain and Absorb
- Drain attributes: 20 for 60 s, 20 / 25 (was 10 for 40 magicka). Strength Leech and Blood Despair: 30. Wild Distraction: 5-40.
- Absorb attributes: 20 for 60 s, 35 / 45. Crimson Despair: 30, 65.
- Cheaper with the same effect: Drain Blood 25, Absorb Fatigue 45 / 65, Energy Leech 45.

#### Protection and loans
- Fortify Health: 25 / 50 / 100 for 300 s, 15 / 40 / 90. Vitality could kill you when it ended.
- Powerwell: 50 magicka for 300 s, 25 (was 60, more than it gave).
- Resist Fire, Frost, Shock: 20 / 60 / 110. Variable 20, the wards 75. Same effects. Cold Aura 10.

#### Small fixes
- Far Silence 20 s. Cruel Firebloom 14-20 for 10. Lightning Storm area 20. Levitate I 10 s. Charm I 10. Vivec's Feast 35, Weak Spelldrinker a fixed 20 for 45. Wild Reflect and Wild Spelldrinker 75. Weakness to Common Disease adds Weakness to Poison 25% for 60 s, 15.

#### Economy
- Spellmaking gold: `fSpellMakingValueMult` 10 → 30.

#### Tools
- `sync_spells.py` stops if a spell for sale is a worse copy of another, or costs over 1 magicka more than its homemade version (`tools/balance_checks.py`).
- `dev/engine_tests/` has a new test, `effects`.

### Vampire fix and engine tests (2026-12-22)

#### Fixed
- 17 vampires were missing 163 vanilla spells between them, because the NPC spell script read stats their own scripts had already raised. It now works the stats out from race, class and level. All 1,939 auto-stat NPCs keep every vanilla spell (tested in OpenMW 0.51).

#### Tools
- Added `dev/engine_tests/`: runs ESC in the real OpenMW and checks the spells of every auto-stat NPC, and that every ESC spell can be applied without an error. It replaces `dev/check_npc_spells.py`, which could not see the vampire bug.

### Economy, Sound and NPC spells (2026-12-21)

#### Economy
- Spells cost twice as much gold (`fSpellValueMult` 10 → 20). Spellmaking gold: `fSpellMakingValueMult` 7 → 10.
- Effect base costs, which drive spellmaking and enchanting: Paralyze 40 → 80, Absorb Health 8 → 24, Invisibility 20 → 40.

#### Spells for sale
- Sound rebuilt: all Ranged with an area, a strong burst for 5 s plus a weaker, random noise for 30 s.
- Silence 15/40 → 25/50 magicka. Paralysis 10 → 25, Medusa's Gaze 45 → 75.
- Invisibility 10/30 → 20/60, Concealment 90 → 120, Hide 40 → 80. Effects unchanged.
- Sanctuary 15 → 25, Sotha's Grace 5 → 10, Father's Hand 15 → 20, Shadow Weave 25 → 35. Effects unchanged.

#### NPC spells
- 77 combat spells that only NPCs cast now have tiers, new names and rounded costs; curses are marked (!). Noise and Cruel Earwig joined the Sound ladders.

#### Compatibility
- Vanilla spells ESC doesn't change are no longer in the plugin (decision 8). The plugin now has 456 spells, 2 game settings and 3 magic effects (it had 748 spells).
- About 500 auto-stat NPCs know some extra vanilla spells as a result.

#### Fixed
- The NPC spell script stopped if an NPC already knew the first spell on its list. With unchanged spells back in the engine's hands, that would have cost 153 NPCs part of their spells. It now checks each one.

#### Tools
- `sync_spells.py` reads game settings and base costs from `economy.md`; `check_rules.py` and `build_esc.py` accept game settings and magic effects; `dev/check_npc_spells.py` also simulates the engine's own picks.

Not tested in game yet.

### First plugin build (2026-12-19)

#### Project
- Renamed from VSRI (Vanilla Spells Re-Implemented) to **ESC - Every Spell Counts** (decision 1). Files renamed: `ESC.json`, `tools/build_esc.py`, `scripts/ESC/`, `ESC - Every Spell Counts.omwscripts`.
- Git-only workflow (decision 7).

#### Plugin
- First full plugin, `ESC - Every Spell Counts.ESP` (748 spell records; masters Morrowind, Tribunal, Bloodmoon), committed at the repository root:
  - 423 spells from the design tables (357 sold spells, named by the new scheme, plus NPC-only and creature spells with new damage), each with its hand-set cost and auto-calc off.
  - The other 325 vanilla spells that had auto-calc on: unchanged, except auto-calc is off and the cost is fixed at the vanilla auto-calc value.
- Not tested in game yet.

#### Tools
- Added `tools/sync_spells.py`: builds `ESC.json` from the spell tables and the three master files, checking every row against the masters.
- `tools/check_rules.py` now checks the masters and spell rules (no auto-calc, 1–8 effects, whole costs, names of at most 31 Windows-1252 characters, valid effect fields).
- `tools/build_esc.py` writes the ESP at the repository root and has a `--check` mode; CI uses it to fail when the committed ESP is out of date.

#### Fixed
- The NPC spell script's data (`scripts/ESC/npc_spell_data.lua`) listed the spells in alphabetical order instead of the engine's load order, so 441 of 1,939 auto-stat NPCs would have got a different spell list from vanilla. `tools/gen_npc_spell_data.py` now reads the order from the master files.
- README: the number of NPCs that depend on the script is 523, not about 1,700.

#### Documentation
- `docs/DESIGN.md` is now the finished design (replacing the pre-design framework) and `docs/INTENT.md` holds Remmy's intent in his own words; the two are siblings, and the intent carries slightly more authority.
- `docs/DECISIONS.md` rewritten: decisions 1–7 with their whys; the old list of open questions was answered by the design.
- README rewritten for players and contributors.

### Initial design phase (2026-12-17)

#### Project
- Established VSRI (Vanilla Spells Re-Implemented) as a companion project to VARI.
- Defined the initial project purpose and design pillars.
- Recorded the intended shared five-tier spell-and-scroll framework referenced by VARI.
- Documented the relationship between VSRI and VARI.

#### Documentation
- Added the initial design framework in `docs/DESIGN.md`.
- Added accepted project facts, provisional design direction, and open questions in `docs/DECISIONS.md`.

#### Source and build tooling
- Added `VSRI.json` as the canonical JSON source scaffold. It currently contains only a Header record and no masters.
- Added `tools/build_vsri.py` to build an ESP through `tes3conv` and verify a JSON → ESP → JSON round trip before writing output.
- Added `tools/check_rules.py` for structural validation; gameplay balance checks remain pending.
- Added GitHub Actions CI with pinned `tes3conv` v0.4.1, Python syntax checks, structural validation, and an ESP round-trip build.
- Added `.gitignore` entries for Python cache files and the generated `dist/` directory.

#### NPC spell script (OpenMW)
- Added `VSRI.omwscripts` and `scripts/VSRI/npc_spells.lua`: gives auto-stat NPCs the spells vanilla would give them, since VSRI turns auto-calc off on every spell (decision 6). Includes a check mode that compares its picks with the engine when `VSRI.ESP` is not loaded.
- Added `tools/gen_npc_spell_data.py`, which generates `scripts/VSRI/npc_spell_data.lua` (715 vanilla auto-calc spells, record order, vanilla costs) from the three master files, and `tools/hardcoded_effect_flags.txt` (effect flags from OpenMW 0.51.0).
- Added `dev/check_npc_spells.py`, an offline comparison of the Lua script with a Python port of OpenMW's C++ rules.

#### Gameplay data
- No spell, enchantment, or scroll records have been added.
- No gameplay values, master requirements, or balance rules have been finalized.
- The current empty ESP build is a pipeline test artifact, not a playable plugin.
