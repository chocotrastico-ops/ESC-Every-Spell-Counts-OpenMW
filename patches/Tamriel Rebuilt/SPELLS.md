# Tamriel Rebuilt's spells with ESC's numbers

The 72 spells that Tamriel Rebuilt's vendors sell, as they are in **ESC - Tamriel Rebuilt patch.ESP**. This list is made by `tools/build_patches.py`, so don't edit it by hand. The letters in front of each name are explained in [ESC's spell list](../../docs/SPELLS.md#how-to-read-a-name). **Gold** is the base price, before haggling.

## Alteration

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [AJ~] Waft of Lightness | Jump 10 for 300 s | Self | 5 | 100 | Adventure length. A gentler Tinur's Hoptoad (20 for 10 magicka). |
| [AJ~] Jumping | Jump 50 for 5 s | Self | 5 | 100 | TR gave it the same numbers as Waft of Lightness. Now it is the one very high jump. |
| [AG~] Slowfalling | Slow Fall 10 for 30 s | Self | 5 | 100 | A fast, safe fall: about 85 m in 30 s. Low numbers fall faster, and any number stops the damage. |
| [AG~] Fuchon's Gentle Descent | Slow Fall 20 for 300 s | Self | 10 | 200 | The gentle one: half as fast as Slowfalling, and it lasts an adventure. Name shortened to fit. |
| [AS~] Falling First Barrier | Shield 15 for 60 s + Shield 45 for 20 s | Self | 40 | 800 | The gimmick: it starts at 60 (Sixth Barrier) and falls to 15 (First Barrier). TR's cost. |
| [AS~] Force Wall | Shield 80 for 10 s | Self | 25 | 500 | A short, very strong shield. It was 50 for 5 s. |
| [AB4] Weight of Guilt | Burden 1000 for 15 s | Target | 75 | 1500 | A guilt nobody can carry: it pins even the strongest. TR charged 100. |
| [AB&] Mephala's Web Bloom | Burden 300 for 10 s, area 10 + Drain Agility 30 for 60 s, area 10 | Target | 70 | 1400 | The web now holds people: the old 30-65 did almost nothing. TR's cost. |
| [AM~] Savi's Swift-Stroke | Swift Swim 300 for 60 s | Self | 30 | 600 | The fastest swim for sale, for one minute. Swimmer's Blessing is 80. TR charged 50. |

## Conjuration

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [CCT~] Call of the Beasts | Command Creature 20 for 60 s | Touch | 60 | 1200 | Commands beasts up to level 20. ESC's Command Creature stops at 10. Near TR's cost. |
| [CT1+] Scatter the Dead | Turn Undead 85 for 20 s, area 25 | Target | 25 | 500 | 85 like the other Turn spells, because less turns nothing. Shorter than Saintly Word, much wider. |

## Destruction

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [DF3!] Ignite Foe | Fire Damage 0-4 for 60 s, area 1 + Fire Damage 1 for 65 s, area 1 | Target | 70 | 1400 | Remmy's idea: a long fire that ends with a 5 s burn. 185 damage in all (TR: 180), tested in OpenMW. |
| [DF3+] Flameblast | Fire Damage 54-134, area 25 + Fire Damage 6-13 for 5 s, area 25 | Target | 55 | 1100 | The burn lasts 5 s like ESC's, with the same total. |
| [DF&] Renesa's Binding Flames | Fire Damage 21-39 for 3 s, area 15 + Fire Damage 10-18 for 5 s, area 15 + Burden 300 for 5 s, area 15 | Target | 75 | 1500 | TR's own burn, in 5 s like ESC's, with the same total. Burden 300 holds people while they burn (150 didn't). Name shortened to fit. |
| [DF&] Power of Oblivion | Weakness To Fire 50% for 5 s, area 5 + Fire Damage 40-60 for 5 s, area 5 + Fire Damage 8-12 for 5 s, area 5 | Target | 120 | 2400 | ESC's burn. The weakness is TR's 5 s: a longer one stopped the next cast. |
| [DF&] Light that Engulfs | Weakness To Fire 25% for 20 s, area 15 + Fire Damage 7 for 20 s, area 15 + Fire Damage 6 for 5 s, area 15 + Light 50 for 20 s, area 15 | Target | 85 | 1700 | ESC's burn. The fire goes from 5 to 7 to be worth near TR's cost. The weakness is TR's: a longer one stopped the next cast. |
| [DF&] Judgement Ordained | Fire Damage 2 for 15 s + Fire Damage 1 for 5 s + Shock Damage 2 for 15 s + Drain Agility 15 for 10 s + Drain Speed 15 for 10 s | Target | 45 | 900 | ESC's burn. The drains are TR's: longer ones stopped the next cast. |
| [DF&] Mother's Ire | Damage Health 30 + Fire Damage 2 for 15 s + Fire Damage 1 for 5 s + Damage Fatigue 20 + Drain Strength 15 for 10 s | Target | 45 | 900 | Health damage at once, with the same total. ESC's burn. The drain is TR's: a longer one stopped the next cast. |
| [DC3+] Freezing Gale | Frost Damage 18-46 for 4 s, area 25 + Frost Damage 2-6 for 3 s, area 25 | Target | 45 | 900 | ESC's chill. |
| [DC&] Mountain Wind | Frost Damage 5-10 for 5 s, area 5 + Frost Damage 1-2 for 3 s, area 5 + Paralyze for 5 s, area 5 | Target | 40 | 800 | ESC's chill. Near TR's cost. |
| [DS4] Lightning | Shock Damage 1-25 for 5 s | Target | 25 | 500 | Same damage, cheaper: Shockbloom does it in an area for 35. |
| [DST6+] Conduction | Shock Damage 47-102, area 10 + Shock Damage 23-48, area 20 + Shock Damage 12-25, area 30 | Touch | 45 | 900 | Same damage, cost rounded down like all shock. |
| [DST&] Light that Burns | Shock Damage 1-10 for 10 s + Light 20 for 10 s | Touch | 20 | 400 | Same, cost rounded down. |
| [DST&] Thunderclap | Shock Damage 35-45 for 2 s, area 10 + Sound 80% for 5 s, area 10 | Touch | 60 | 1200 | Same damage. Sound 80, the top step in ESC. |
| [DS&] Sigillah's Mind Blast | Shock Damage 68-124, area 15 + Absorb Health 10-27, area 15 + Absorb Intelligence 40 for 3 s, area 15 | Target | 80 | 1600 | TR's numbers: a longer absorb stopped the next cast. |
| [DPT&] Poison Sting | Poison 6 for 4 s + Paralyze for 2 s | Touch | 15 | 300 | TR's numbers: a slow poison stopped the skyrender's next sting. |
| [DPT&] Poison of Mephala | Poison 4 for 10 s + Blind 50% for 5 s | Touch | 35 | 700 | TR's numbers: a longer poison and Blind stopped the next cast. Near TR's cost. |
| [DAS] Sphere of Weakness | Damage Strength 1-20, area 15 | Target | 10 | 200 | Unchanged, cost rounded. |
| [DAS] Felms' Punishment | Damage Strength 10, area 15 | Target | 10 | 200 | TR gave it the same numbers as Sphere of Weakness. Now this is the sure one, with the same average, and Sphere of Weakness the gamble. |
| [DAX!] Cause Disease | Weakness To Common Disease 90% for 300 s + Damage Strength 10 + Damage Agility 10 + Damage Speed 10 + Damage Endurance 10 | Target | 70 | 1400 | A real illness: 10 of each until cured, twice ESC's single Damage spells. TR's cost. |

## Illusion

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [IL~] Azura's Light | Light 50 for 300 s | Self | 10 | 200 | Adventure length, and brighter than ESC's Light (20 for 5 magicka). |
| [IN~] Orc's Eye | Night Eye 50 for 300 s | Self | 15 | 300 | Stronger than Night-Eye (20), and 300 s like it. |
| [IBT3] Blindfold | Blind 100% for 30 s | Touch | 60 | 1200 | The gimmick is total blindness, so it stays 100. 30 s like ESC's Blind. TR's cost. |
| [IBT&] Arvs' Confounding | Sound 40% for 30 s + Blind 50% for 30 s + Damage Agility 10 | Touch | 60 | 1200 | TR's numbers, but as long as ESC's Sound and Blind. TR's cost. |
| [IB&] Light that Blinds | Blind 80% for 30 s, area 15 + Light 50 for 30 s, area 15 | Target | 90 | 1800 | 30 s like ESC's Blind. |
| [IPT2] Living Statue | Paralyze for 15 s | Touch | 45 | 900 | Slightly shorter (was 20 s) and dearer (was 30). ESC's price for 20 s would be 85. |
| [IP1] Halt | Paralyze for 12 s, area 15 | Target | 75 | 1500 | Slightly shorter (was 15 s) and dearer (was 60). |
| [IP&] Light that Holds | Paralyze for 15 s, area 10 + Light 50 for 15 s, area 10 | Target | 75 | 1500 | Slightly shorter (was 20 s) and dearer (was 60). |
| [IP&+] Dazzling Flourish | Paralyze for 5 s, area 10 + Light 50 for 10 s, area 25 + Sound 40% for 5 s, area 25 | Target | 65 | 1300 | Almost the same, with ESC's Sound step. |
| [IMT3] Alluring Speech | Charm 60 for 5 s | Touch | 80 | 1600 | The strongest Charm for sale, three times Charming Touch (20 for 30 magicka). 5 s is one talk. TR's cost. |
| [IET] Serene Nature | Calm Creature 30 for 10 s | Touch | 15 | 300 | The same as Calming Touch, for creatures. 10 calmed almost nothing. |
| [IRT~+] Steadfast | Rally Humanoid 85 for 30 s, area 20 | Touch | 10 | 200 | ESC's Rally strength, for a whole group. |
| [IDT] Monstrous Vision | Demoralize Creature 85 for 10 s | Touch | 15 | 300 | 85, because less scares almost nothing. ESC had no touch version for creatures. |
| [IDT~] Fear | Demoralize Creature 70 for 20 s | Touch | 15 | 300 | As in TR, weaker but longer than Monstrous Vision: it scares fewer creatures, for twice as long. |
| [IDT&] Skein of Convulsion | Demoralize Creature 85 for 30 s + Demoralize Humanoid 85 for 30 s | Touch | 75 | 1500 | A long panic: 30 s as in TR, where ESC's fear lasts 10. TR's cost. |
| [ID&] Light that Scatters | Demoralize Creature 85 for 10 s, area 15 + Demoralize Humanoid 85 for 10 s, area 15 + Turn Undead 85 for 10 s, area 15 + Light 50 for 10 s, area 15 | Target | 45 | 900 | 85, for creatures, people and undead. Near TR's cost. |
| [IDT&] Confusion | Rally Creature 10-100 for 20 s + Demoralize Creature 10-100 for 20 s + Rally Humanoid 10-100 for 20 s + Demoralize Humanoid 10-100 for 20 s + Frenzy Creature 10-100 for 20 s + Frenzy Humanoid 10-100 for 20 s | Touch | 25 | 500 | The gamble: fear, rage or nothing. At 1-10 it did almost nothing. TR's length and cost. |
| [IA3^] Etherealness | Sanctuary 100 for 10 s | Self | 50 | 1000 | Unchanged: the gimmick is being perfect. |
| [IC^] Dravayn's Obscure Visage | Chameleon 100% for 20 s | Self | 80 | 1600 | Unchanged: the gimmick is being perfect. One letter shorter to fit. |
| [II&] Spider's Crawl | Invisibility for 150 s + Drain Speed 40 for 150 s | Self | 65 | 1300 | Slightly shorter (was 180 s) and dearer (was 50), but you really crawl. |

## Mysticism

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [MPT~] On the Move | Demoralize Humanoid 85 for 20 s | Touch | 20 | 400 | ESC's fear, twice as long as Demoralizing Touch (15 magicka). |
| [MDT+] Dispel Magic | Dispel 50%, area 20 | Touch | 10 | 200 | ESC's first step, on a group. |
| [MDR2] Dispel Other | Dispel 100% | Target | 10 | 200 | The step above Purge Magic (50). |
| [MD2] Remove Enchantment | Dispel 100% | Self | 10 | 200 | The same as ESC's Dispel, now at the same price. With numbers alone it can't be anything else. |
| [MH2] Lifesteal | Absorb Health 30 | Target | 35 | 700 | Slightly weaker (was 40) and dearer (was 24), because Absorb Health is free health. |
| [MFT~] Tag | Absorb Fatigue 300 | Touch | 60 | 1200 | One touch and they're out: near TR's total (360), all at once. Near TR's cost. |
| [MH&] Amatarya's Repurposing | Absorb Health 65, area 10 + Absorb Fatigue 125, area 10 | Target | 80 | 1600 | All at once. TR's fatigue, slightly less health (was about 88), slightly dearer (was 66). |
| [MS~] Spell Absorption | Spell Absorption 50% for 5 s | Self | 25 | 500 | Strong and very short. ESC's own [MS1] Spell Absorption is 10 for 30 s. |
| [MT~] Jogvir's Extended Arm | Telekinesis 50 for 30 s | Self | 20 | 400 | A longer arm: twice ESC's reach, six times as long. TR's cost. |

## Restoration

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [RR1] Heal Wound | Restore Health 18 | Self | 4 | 80 | Raised by 50%, like ESC's heals. At 12 it was weaker than Veloth's Benison. |
| [RR2] Heal True | Restore Health 150-200 | Self | 45 | 900 | At once, and near TR's total (125-250). TR's cost. The NPCs who know it already healed that much. |
| [RR&] Purify | Restore Health 100 + Cure Poison + Sanctuary 10-30 for 20 s | Self | 45 | 900 | TR's Sanctuary. ESC's 20 for 60 s made it the hardest part of the spell, so it used Illusion instead of Restoration. |
| [RR&] Jucilian's Rejuvenator | Restore Health 15-70 + Cure Common Disease | Self | 20 | 400 | The lowest heal raised by 50%, like all ESC's heals. |
| [RR&] Light that Purifies | Cure Common Disease + Cure Poison + Restore Health 200 + Restore Fatigue 250 + Light 50 for 5 s | Self | 75 | 1500 | TR's totals, at once. TR's cost. |
| [RJX] Restore Constitution | Restore Athletics 25 + Restore Unarmored 25 + Restore Hand To Hand 25 + Restore Acrobatics 25 | Self | 5 | 100 | Same total, at once. |
| [RJX] Restore Finesse | Restore Security 25 + Restore Sneak 25 + Restore Acrobatics 25 + Restore Light Armor 25 + Restore Short Blade 25 + Restore Marksman 25 + Restore Mercantile 25 + Restore Speechcraft 25 | Self | 10 | 200 | Same total, at once. |
| [RJX] Restore Fortitude | Restore Block 25 + Restore Armorer 25 + Restore Medium Armor 25 + Restore Heavy Armor 25 + Restore Blunt Weapon 25 + Restore Long Blade 25 + Restore Axe 25 + Restore Spear 25 | Self | 10 | 200 | Same total, at once. |
| [RJX] Restore Sorcery | Restore Destruction 25 + Restore Alteration 25 + Restore Illusion 25 + Restore Conjuration 25 + Restore Mysticism 25 + Restore Restoration 25 + Restore Enchant 25 + Restore Alchemy 25 | Self | 10 | 200 | Same total, at once. |
| [RFDR] Haste | Fortify Speed 60 for 60 s | Target | 30 | 600 | A burst of speed for a companion in a fight. TR's cost. |
| [RFX&] Prestidigitation | Fortify Speed 20 for 60 s + Fortify Agility 20 for 60 s + Fortify Sneak 20 for 60 s + Fortify Security 20 for 60 s | Self | 45 | 900 | A fixed 20 for 60 s, as ESC's fight spells. |
| [RL^] Freedom of Movement | Resist Paralysis 100% for 20 s | Self | 20 | 400 | Unchanged: the gimmick is being perfect. |
| [RM^] Intercession | Resist Magicka 100% for 10 s | Self | 100 | 2000 | Unchanged: the gimmick is being perfect. |

## Creatures

Only what is listed here changes.

| Creature | ID | Change | Why |
| --- | --- | --- | --- |
| Centurion Spider | `T_Dwe_Cre_Spider_01_s` | knows poison instead of poisonbloom | 20 magicka: 2 casts of 30 damage, as in ESC. |
| Centurion Spider | `TR_m4_cr_AndoDwemer_02` | knows poison instead of poisonbloom | 20 magicka: 2 casts of 30 damage, as in ESC. |
| Centurion Spider | `TR_m4_cr_AndoDwemer_03` | knows poison instead of poisonbloom | 20 magicka: 2 casts of 30 damage, as in ESC. |
| Vermai | `TR_m1_Vermai_PT` | knows veloth's grace instead of regenerate | ESC's Regenerate costs 40 and it has 20 magicka. Now it heals 20, up to 4 times. |
| Plaguebearer Ghost | `T_Dwe_Und_GhstPl_01` | Intelligence 50 to 100 | Its own diseases drain its Intelligence, so its magicka. |
| Plaguebearer Bonewalker | `T_Mw_Und_BoneWkPl_01` | Intelligence 50 to 80 | The same. |
| Greater Plaguebearer Bonewalker | `T_Mw_Und_BoneWkGrPl_01` | Intelligence 50 to 80 | The same. |
| Plaguebearer Bonewalker | `TR_m1_Aran_BoneW_Plague` | Intelligence 50 to 110 | The same, with one disease more. |
| Greater Plaguebearer Bonewalker | `TR_m1_Aran_BoneW_G_Pla` | Intelligence 50 to 110 | The same, with one disease more. |
| Plaguebearer Lich | `TR_m3_zan_lich` | Intelligence 100 to 110 | Its diseases drain a random amount of magicka, and some copies could not pay for its spells. The smallest value that is always enough. |
