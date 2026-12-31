# Tamriel Rebuilt's spells with ESC's numbers

The 72 spells that Tamriel Rebuilt's vendors sell, as they are in **[ESC] - [Tamriel Rebuilt].ESP**. This list is made by `tools/build_patches.py`, so don't edit it by hand. The letters in front of each name are explained in [ESC's spell list](../../docs/SPELLS.md#how-to-read-a-name). **Gold** is the base price, before haggling.

## Alteration

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [AVJ~] Waft of Lightness | Jump 5 for 300 s | Self | 5 | 200 | Adventure length. A gentler Tinur's Hoptoad (10 for 10 magicka). 10 until 0.29.1. |
| [AVJ~] Jumping | Jump 10 for 60 s | Self | 5 | 200 | TR gave it the same numbers as Waft of Lightness. As high as Tinur's Hoptoad for half the magicka, but only for a minute. 50 for 5 s until 0.29.1 (Remmy: 10 is more than enough). |
| [AVS~] Slowfalling | Slow Fall 10 for 30 s | Self | 5 | 200 | A fast, safe fall: about 85 m in 30 s. Low numbers fall faster, and any number stops the damage. |
| [AVS~] Fuchon's Gentle Descent | Slow Fall 20 for 300 s | Self | 10 | 400 | The gentle one: half as fast as Slowfalling, and it lasts an adventure. Name shortened to fit. |
| [AS~] Falling First Barrier | Shield 10 for 60 s + Shield 50 for 20 s | Self | 15 | 600 | The gimmick: it starts at 60 (Sixth Barrier) and falls to 10 (First Barrier). 15 magicka, because the Sixth Barrier now gives 60 for the whole minute for 30. |
| [AS~] Force Wall | Shield 80 for 10 s | Self | 25 | 1000 | A short, very strong shield. It was 50 for 5 s. |
| [AB4] Weight of Guilt | Burden 1000 for 15 s | Target | 75 | 3000 | A guilt nobody can carry: it pins even the strongest. TR charged 100. |
| [AB&] Mephala's Web Bloom | Burden 300 for 10 s, area 10 + Drain Agility 30 for 60 s, area 10 | Target | 70 | 2800 | The web now holds people: the old 30-65 did almost nothing. TR's cost. |
| [AWS~] Savi's Swift-Stroke | Swift Swim 300 for 60 s | Self | 30 | 1200 | The fastest swim for sale, for one minute. Swimmer's Blessing is 80. TR charged 50. |

## Conjuration

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [CCCT~] Call of the Beasts | Command Creature 20 for 60 s | Touch | 60 | 2400 | Commands beasts up to level 20. ESC's Command Creature stops at 10. Near TR's cost. |
| [CT1+] Scatter the Dead | Turn Undead 85 for 20 s, area 25 | Target | 25 | 1000 | 85 like the other Turn spells, because less turns nothing. Shorter than Saintly Word, much wider. |

## Destruction

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [DHF4] Ignite Foe | Fire Damage 1-5 for 60 s, area 1 | Target | 55 | 2200 | TR's own damage: Remmy wants this one left alone. Only the cost follows ESC. |
| [DHF4+] Flameblast | Fire Damage 54-134, area 25 + Fire Damage 4-8 for 8 s, area 25 | Target | 45 | 1800 | TR's damage. 0s: the hit rolls once, as in TR. Only the cost follows ESC. |
| [DHF&] Renesa's Binding Flames | Fire Damage 21-39 for 3 s, area 15 + Fire Damage 5-9 for 10 s, area 15 + Burden 300 for 5 s, area 15 | Target | 60 | 2400 | TR's own fire. Burden 300 for 5 s holds people while they burn (150 didn't). Name shortened to fit. |
| [DHF&] Power of Oblivion | Weakness To Fire 50% for 5 s, area 5 + Fire Damage 40-60 for 5 s, area 5 | Target | 105 | 4200 | TR's damage: the fire already lasts, so nothing comes on top. |
| [DHF&] Light that Engulfs | Weakness To Fire 25% for 20 s, area 15 + Fire Damage 5 for 20 s, area 15 + Light 50 for 20 s, area 15 | Target | 85 | 3400 | TR's damage: the fire already lasts, so nothing comes on top. |
| [DHF&] Judgement Ordained | Fire Damage 2 for 15 s + Shock Damage 2 for 15 s + Drain Agility 15 for 10 s + Drain Speed 15 for 10 s | Target | 40 | 1600 | TR's damage: two kinds of damage, so no burn. Only the cost follows ESC. |
| [DHF&] Mother's Ire | Damage Health 2 for 15 s + Fire Damage 2 for 15 s + Damage Fatigue 20 + Drain Strength 15 for 10 s | Target | 40 | 1600 | TR's damage: two kinds of damage, so no burn. Only the cost follows ESC. |
| [DHI4+] Freezing Gale | Frost Damage 18-46 for 4 s, area 25 | Target | 40 | 1600 | TR's damage. Only the cost follows ESC. |
| [DHI&] Mountain Wind | Frost Damage 5-10 for 5 s, area 5 + Paralyze for 5 s, area 5 | Target | 30 | 1200 | TR's damage: the frost already lasts, so nothing comes on top. Only the cost follows ESC. |
| [DHS3] Lightning | Shock Damage 1-25 for 5 s | Target | 25 | 1000 | TR's damage. 25, like the shock spells for sale. |
| [DHST4+] Conduction | Shock Damage 47-102, area 10 + Shock Damage 23-48, area 20 + Shock Damage 12-25, area 30 | Touch | 40 | 1600 | TR's damage. 0s: it rolls once, as in TR. Only the cost follows ESC. |
| [DHST&] Light that Burns | Shock Damage 1-10 for 10 s + Light 20 for 10 s | Touch | 20 | 800 | TR's damage. Only the cost follows ESC. |
| [DHST&] Thunderclap | Shock Damage 35-45 for 2 s, area 10 + Sound 60% for 5 s, area 10 | Touch | 50 | 2000 | TR's damage and TR's Sound 60. It was 80 while that was ESC's top step. |
| [DHS&] Sigillah's Mind Blast | Shock Damage 68-124, area 15 + Absorb Health 10-27, area 15 + Absorb Intelligence 40 for 3 s, area 15 | Target | 60 | 2400 | TR's damage. 0s: it rolls once, as in TR. The absorb is TR's 3 s: a longer one stopped the next cast. |
| [DHPT&] Poison Sting | Poison 6 for 4 s + Paralyze for 2 s | Touch | 15 | 600 | TR's numbers: a slow poison stopped the skyrender's next sting. |
| [DHPT!] Poison of Mephala | Poison 1 for 120 s + Blind 25% for 120 s | Touch | 25 | 1000 | Remmy: a potent poison. Poison 1 and Blind 25, both for 120 s (Remmy's numbers). |
| [DAS] Sphere of Weakness | Damage Strength 1-20, area 15 | Target | 10 | 400 | Unchanged, cost rounded. |
| [DAS] Felms' Punishment | Damage Strength 10, area 15 | Target | 10 | 400 | TR gave it the same numbers as Sphere of Weakness. Now this is the sure one, with the same average, and Sphere of Weakness the gamble. |
| [DAX!] Cause Disease | Weakness To Common Disease 90% for 300 s + Damage Strength 10 + Damage Agility 10 + Damage Speed 10 + Damage Endurance 10 | Target | 70 | 2800 | A real illness: 10 of each until cured, twice ESC's single Damage spells. TR's cost. |

## Illusion

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [ILL~] Azura's Light | Light 50 for 300 s | Self | 10 | 400 | Adventure length, and brighter than ESC's Light (20 for 5 magicka). |
| [ILN~] Orc's Eye | Night Eye 50 for 300 s | Self | 15 | 600 | Stronger than Night-Eye (20), and 300 s like it. |
| [IBT3] Blindfold | Blind 100% for 30 s | Touch | 50 | 2000 | The gimmick is total blindness, so it stays 100. 30 s like ESC's Blind. ESC's Illusion formula of 0.19.0 on TR's cost (60). |
| [IBT&] Arvs' Confounding | Sound 40% for 30 s + Blind 50% for 30 s + Damage Agility 10 | Touch | 50 | 2000 | TR's numbers, but as long as ESC's Sound and Blind. ESC's Illusion formula of 0.19.0 on TR's cost (60). |
| [IB&] Light that Blinds | Blind 80% for 30 s, area 15 + Light 50 for 30 s, area 15 | Target | 80 | 3200 | 30 s like ESC's Blind. ESC's Illusion formula of 0.19.0 on TR's cost (90). |
| [IPT2] Living Statue | Paralyze for 15 s | Touch | 30 | 1200 | Slightly shorter (was 20 s). ESC's Illusion formula of 0.19.0 on TR's cost (30). |
| [IP1] Halt | Paralyze for 12 s, area 15 | Target | 50 | 2000 | Slightly shorter (was 15 s). ESC's Illusion formula of 0.19.0 on TR's cost (60). |
| [IP&] Light that Holds | Paralyze for 15 s, area 10 + Light 50 for 15 s, area 10 | Target | 50 | 2000 | Slightly shorter (was 20 s). ESC's Illusion formula of 0.19.0 on TR's cost (60). |
| [IP&+] Dazzling Flourish | Paralyze for 5 s, area 10 + Light 50 for 10 s, area 25 + Sound 40% for 5 s, area 25 | Target | 50 | 2000 | Almost the same, with ESC's Sound step. ESC's Illusion formula of 0.19.0 on TR's cost (62). |
| [IMT3] Alluring Speech | Charm 60 for 5 s | Touch | 80 | 3200 | The strongest Charm for sale, three times Charming Touch (20 for 30 magicka). 5 s is one talk. TR's cost. |
| [ICCT] Serene Nature | Calm Creature 30 for 10 s | Touch | 15 | 600 | The same as Calming Touch, for creatures. 10 calmed almost nothing. |
| [IRHT~+] Steadfast | Rally Humanoid 85 for 30 s, area 20 | Touch | 10 | 400 | ESC's Rally strength, for a whole group. |
| [IDT] Monstrous Vision | Demoralize Creature 85 for 10 s | Touch | 15 | 600 | 85, because less scares almost nothing. ESC had no touch version for creatures. |
| [IDT~] Fear | Demoralize Creature 70 for 20 s | Touch | 15 | 600 | As in TR, weaker but longer than Monstrous Vision: it scares fewer creatures, for twice as long. |
| [IDT&] Skein of Convulsion | Demoralize Creature 85 for 30 s + Demoralize Humanoid 85 for 30 s | Touch | 75 | 3000 | A long panic: 30 s as in TR, where ESC's fear lasts 10. TR's cost. |
| [ID&] Light that Scatters | Demoralize Creature 85 for 10 s, area 15 + Demoralize Humanoid 85 for 10 s, area 15 + Turn Undead 85 for 10 s, area 15 + Light 50 for 10 s, area 15 | Target | 45 | 1800 | 85, for creatures, people and undead. Near TR's cost. |
| [IDT&] Confusion | Rally Creature 10-100 for 20 s + Demoralize Creature 10-100 for 20 s + Rally Humanoid 10-100 for 20 s + Demoralize Humanoid 10-100 for 20 s + Frenzy Creature 10-100 for 20 s + Frenzy Humanoid 10-100 for 20 s | Touch | 25 | 1000 | The gamble: fear, rage or nothing. At 1-10 it did almost nothing. TR's length and cost. |
| [IA3^] Etherealness | Sanctuary 100 for 10 s | Self | 40 | 1600 | The gimmick is being perfect. ESC's Illusion formula of 0.19.0 on TR's cost (50). |
| [IHC^] Dravayn's Obscure Visage | Chameleon 100% for 20 s | Self | 80 | 3200 | Unchanged: the gimmick is being perfect. One letter shorter to fit. |
| [IHI&] Spider's Crawl | Invisibility for 150 s + Drain Speed 40 for 150 s | Self | 40 | 1600 | Slightly shorter (was 180 s), but you really crawl. ESC's Illusion formula of 0.19.0 on TR's cost (50). |

## Mysticism

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [MPT~] On the Move | Demoralize Humanoid 85 for 20 s | Touch | 20 | 800 | ESC's fear, twice as long as Demoralizing Touch (15 magicka). |
| [MNT+] Dispel Magic | Dispel 50%, area 20 | Touch | 10 | 400 | ESC's first step, on a group. |
| [MNR2] Dispel Other | Dispel 100% | Target | 10 | 400 | The step above Purge Magic (50). |
| [MN2] Remove Enchantment | Dispel 100% | Self | 10 | 400 | The same as ESC's Dispel, now at the same price. With numbers alone it can't be anything else. |
| [MBH2] Lifesteal | Absorb Health 30 | Target | 60 | 2400 | Slightly weaker (was 40), and dear (was 24), because Absorb Health is free health. 60, twice the price of ESC's own by touch. |
| [MBFT~] Tag | Absorb Fatigue 300 | Touch | 60 | 2400 | One touch and they're out: near TR's total (360), all at once. Near TR's cost. |
| [MBH&] Amatarya's Repurposing | Absorb Health 10-15 for 5 s, area 10 + Absorb Fatigue 20-30 for 5 s, area 10 | Target | 80 | 3200 | TR's 5 s again. Slightly less health (was 15-20), slightly dearer (was 66). |
| [MSA~] Spell Absorption | Spell Absorption 50% for 5 s | Self | 25 | 1000 | Strong and very short. ESC's own [MSA1] Spell Absorption is 3 for 300 s. |
| [MT~] Jogvir's Extended Arm | Telekinesis 50 for 30 s | Self | 20 | 800 | A longer arm: twice ESC's reach, six times as long. TR's cost. |

## Restoration

| Spell | Effect | Range | Magicka | Gold | Why |
| --- | --- | --- | --- | --- | --- |
| [RRH1] Heal Wound | Restore Health 18 | Self | 4 | 160 | Raised by 50%, like ESC's heals. At 12 it was weaker than Veloth's Benison. |
| [RRH3] Heal True | Restore Health 150-200 | Self | 35 | 1400 | At once, and near TR's total (125-250). 35 since 0.26.0 (was 45, TR has 47): ESC's new Veloth's Mercy heals 150-250 for 40, so at 45 nobody would buy this one. |
| [RRH&] Purify | Restore Health 100 + Cure Poison + Sanctuary 10-30 for 20 s | Self | 45 | 1800 | TR's Sanctuary. ESC's 20 for 60 s made it the hardest part of the spell, so it used Illusion instead of Restoration. |
| [RRH&] Jucilian's Rejuvenator | Restore Health 15-70 + Cure Common Disease | Self | 20 | 800 | The lowest heal raised by 50%, like all ESC's heals. |
| [RRH&] Light that Purifies | Cure Common Disease + Cure Poison + Restore Health 200 + Restore Fatigue 250 + Light 50 for 5 s | Self | 75 | 3000 | TR's totals, at once. TR's cost. |
| [RBX] Restore Constitution | Restore Athletics 25 + Restore Unarmored 25 + Restore Hand To Hand 25 + Restore Acrobatics 25 | Self | 5 | 200 | Same total, at once. |
| [RBX] Restore Finesse | Restore Security 25 + Restore Sneak 25 + Restore Acrobatics 25 + Restore Light Armor 25 + Restore Short Blade 25 + Restore Marksman 25 + Restore Mercantile 25 + Restore Speechcraft 25 | Self | 10 | 400 | Same total, at once. |
| [RBX] Restore Fortitude | Restore Block 25 + Restore Armorer 25 + Restore Medium Armor 25 + Restore Heavy Armor 25 + Restore Blunt Weapon 25 + Restore Long Blade 25 + Restore Axe 25 + Restore Spear 25 | Self | 10 | 400 | Same total, at once. |
| [RBX] Restore Sorcery | Restore Destruction 25 + Restore Alteration 25 + Restore Illusion 25 + Restore Conjuration 25 + Restore Mysticism 25 + Restore Restoration 25 + Restore Enchant 25 + Restore Alchemy 25 | Self | 10 | 400 | Same total, at once. |
| [RFDR] Haste | Fortify Speed 60 for 60 s | Target | 30 | 1200 | A burst of speed for a companion in a fight. TR's cost. |
| [RFX&] Prestidigitation | Fortify Speed 20 for 60 s + Fortify Agility 20 for 60 s + Fortify Sneak 20 for 60 s + Fortify Security 20 for 60 s | Self | 45 | 1800 | A fixed 20 for 60 s, as ESC's fight spells. |
| [RP^] Freedom of Movement | Resist Paralysis 100% for 20 s | Self | 20 | 800 | Unchanged: the gimmick is being perfect. |
| [RMM^] Intercession | Resist Magicka 100% for 10 s | Self | 100 | 4000 | Unchanged: the gimmick is being perfect. |

## Creatures

Only what is listed here changes.

| Creature | ID | Change | Why |
| --- | --- | --- | --- |
| Centurion Spider | `T_Dwe_Cre_Spider_01_s` | knows poison instead of poisonbloom | 20 magicka: 4 casts of 25 damage. ESC's own spiders have Stun Attack and Slug Bomb since 0.26.0; these stay as they were. |
| Centurion Spider | `TR_m4_cr_AndoDwemer_02` | knows poison instead of poisonbloom | 20 magicka: 4 casts of 25 damage. ESC's own spiders have Stun Attack and Slug Bomb since 0.26.0; these stay as they were. |
| Centurion Spider | `TR_m4_cr_AndoDwemer_03` | knows poison instead of poisonbloom | 20 magicka: 4 casts of 25 damage. ESC's own spiders have Stun Attack and Slug Bomb since 0.26.0; these stay as they were. |
| Vermai | `TR_m1_Vermai_PT` | knows veloth's grace instead of regenerate | ESC's Regenerate costs 40 and it has 20 magicka. Now it heals 20, up to 4 times. |
| Plaguebearer Ghost | `T_Dwe_Und_GhstPl_01` | Intelligence 50 to 100 | Its own diseases drain its Intelligence, so its magicka. |
| Plaguebearer Bonewalker | `T_Mw_Und_BoneWkPl_01` | Intelligence 50 to 80 | The same. |
| Greater Plaguebearer Bonewalker | `T_Mw_Und_BoneWkGrPl_01` | Intelligence 50 to 80 | The same. |
| Plaguebearer Bonewalker | `TR_m1_Aran_BoneW_Plague` | Intelligence 50 to 110 | The same, with one disease more. |
| Greater Plaguebearer Bonewalker | `TR_m1_Aran_BoneW_G_Pla` | Intelligence 50 to 110 | The same, with one disease more. |
| Plaguebearer Lich | `TR_m3_zan_lich` | Intelligence 100 to 110 | Its diseases drain a random amount of magicka, and some copies could not pay for its spells. The smallest value that is always enough. |
