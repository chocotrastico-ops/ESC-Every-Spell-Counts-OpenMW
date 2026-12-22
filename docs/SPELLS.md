# The spells for sale

All 359 spells you can buy, with ESC's values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md).

- **Skill** is the skill at which the spell works 80% of the time, with Willpower 40, Luck 40 and full fatigue.
- **Gold** is the base price. Haggling changes it.

## How to read a name

`[DFiA1] Fireball` is **D**estruction, **Fi**re, **A**rea, tier **1**. Scrolls use the same letters.

1. **School:** **A** Alteration, **C** Conjuration, **D** Destruction, **I** Illusion, **M** Mysticism, **R** Restoration.
2. **What it does:** one or two letters, see the table.
3. **How it reaches:** **T** is touch and **A** is an area. No T means ranged, or on yourself for a spell that helps you. **R** is only there when you would expect yourself: a cure or a Dispel for someone else.
4. **Tier:** higher is stronger. **~** is a creative variant, and no number means there is only one. **!** is a curse that only enemies cast.

| School | Letters |
| --- | --- |
| A Alteration | **B** Burden; **F** Feather; **J** Jump; **Le** Levitate; **Lo** Lock; **O** Open; **Sh** Shield, plain or of an element; **Sl** Slowfall; **Sw** Swift Swim; **Wb** Water Breathing; **Ww** Water Walking |
| C Conjuration | **B** Bound gear; **C** Command; **S** Summon; **Tu** Turn Undead |
| D Destruction | **Da** Damage: gone until restored; **Di** Disintegrate; **Dr** Drain: comes back by itself; **Fi** Fire; **Fr** Frost; **P** Poison; **S** Shock; **W** Weakness |
| I Illusion | **B** Blind; **Ca** Calm; **Ch** Chameleon; **Cm** Charm; **D** Demoralize a creature; **F** Frenzy; **I** Invisibility; **L** Light; **N** Night-Eye; **P** Paralyze; **R** Rally; **Sa** Sanctuary; **Si** Silence; **So** Sound |
| M Mysticism | **A** Absorb; **De** Detect; **Di** Dispel; **Dm** Demoralize a person; **I** Intervention; **M** Mark; **Rf** Reflect; **Rc** Recall; **So** Soul Trap; **Sa** Spell Absorption; **Te** Telekinesis |
| R Restoration | **C** Cure; **F** Fortify; **H** Heal: restore health; **Re** Restore fatigue or an attribute; **Rs** Resist |

## Alteration (47)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [AB1] Burden | Burden 200 for 10 s | Target | 10 | 31 | 200 |
| [AB1] Weary | Burden 200 for 10 s + Damage Fatigue 5 for 30 s | Target | 25 | 39 | 500 |
| [AB2] Cruel Weary | Burden 300 for 10 s + Damage Fatigue 10 for 30 s | Target | 45 | 49 | 900 |
| [AB2] Heavy Burden | Burden 300 for 10 s | Target | 25 | 39 | 500 |
| [AB3] Crushing Burden | Burden 400 for 15 s | Target | 45 | 49 | 900 |
| [AB3] Dire Weary | Burden 400 for 10 s + Damage Fatigue 15 for 30 s | Target | 65 | 59 | 1,300 |
| [ABA2] Great Burden of Sin | Burden 400 for 10 s, area 10 | Target | 70 | 61 | 1,400 |
| [ABA3] Crushing Burden of Sin | Burden 500 for 15 s, area 15 | Target | 100 | 76 | 2,000 |
| [ABT2] Heavy Burden Touch | Burden 400 for 10 s | Touch | 25 | 39 | 500 |
| [ABT3] Crushing Burden Touch | Burden 600 for 15 s | Touch | 45 | 49 | 900 |
| [ABTA1] Burden of Sin | Burden 300 for 10 s, area 10 | Touch | 40 | 46 | 800 |
| [AF1] Feather | Feather 50 for 300 s | Self | 5 | 29 | 100 |
| [AF2] Strong Feather | Feather 200 for 300 s | Self | 35 | 44 | 700 |
| [AF3] Great Feather | Feather 300 for 300 s | Self | 50 | 51 | 1,000 |
| [AF~] Ulms's Juicedaw's Feather | Feather 150 for 300 s + Jump 10 for 300 s | Self | 35 | 44 | 700 |
| [AJ] Tinur's Hoptoad | Jump 20 for 300 s | Self | 10 | 31 | 200 |
| [ALe1] Levitate | Levitate 10 for 10 s | Self | 10 | 31 | 200 |
| [ALe2] Strong Levitate | Levitate 20 for 10 s | Self | 25 | 39 | 500 |
| [ALe3] Great Levitate | Levitate 30 for 30 s | Self | 60 | 56 | 1,200 |
| [ALe~] Wild Levitate | Levitate 50 for 60 s | Self | 100 | 76 | 2,000 |
| [ALoT] Fenrick's Doorjam | Lock 20 | Touch | 5 | 29 | 100 |
| [AO2] Strong Open | Open 75 | Target | 45 | 49 | 900 |
| [AOT1] Ondusi's Open Door | Open 50 | Touch | 25 | 39 | 500 |
| [AOT~] Wild Open | Open 35-100 | Touch | 30 | 41 | 600 |
| [ASh1] Fire Barrier | Fire Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [ASh1] Frost Barrier | Frost Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [ASh1] Shield | Shield 10 for 60 s | Self | 10 | 31 | 200 |
| [ASh1] Shock Barrier | Lightning Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [ASh2] Fire Shield | Fire Shield 40 for 60 s | Self | 30 | 41 | 600 |
| [ASh2] First Barrier | Shield 15 for 60 s | Self | 15 | 34 | 300 |
| [ASh2] Frost Shield | Frost Shield 40 for 60 s | Self | 30 | 41 | 600 |
| [ASh2] Lightning Shield | Lightning Shield 40 for 60 s | Self | 30 | 41 | 600 |
| [ASh3] Second Barrier | Shield 20 for 60 s | Self | 20 | 36 | 400 |
| [ASh3] Strong Fire Shield | Fire Shield 80 for 60 s | Self | 85 | 69 | 1,700 |
| [ASh3] Strong Frost Shield | Frost Shield 80 for 60 s | Self | 85 | 69 | 1,700 |
| [ASh3] Strong Shock Shield | Lightning Shield 80 for 60 s | Self | 85 | 69 | 1,700 |
| [ASh4] Third Barrier | Shield 30 for 60 s | Self | 35 | 44 | 700 |
| [ASh5] Fourth Barrier | Shield 40 for 60 s | Self | 50 | 51 | 1,000 |
| [ASh6] Fifth Barrier | Shield 50 for 60 s | Self | 70 | 61 | 1,400 |
| [ASh7] Sixth Barrier | Shield 60 for 60 s | Self | 100 | 76 | 2,000 |
| [ASh~] Cold Aura | Frost Shield 5 for 180 s | Self | 10 | 31 | 200 |
| [ASl] Slowfall | Slow Fall 100 for 300 s | Self | 10 | 31 | 200 |
| [ASw1] Buoyancy | Swift Swim 40 for 300 s | Self | 10 | 31 | 200 |
| [ASw2] Swimmer's Blessing | Swift Swim 80 for 300 s + Water Breathing for 300 s | Self | 15 | 34 | 300 |
| [AWb1] Vivec's Kiss | Water Breathing for 60 s | Self | 5 | 29 | 100 |
| [AWb2] Water Breathing | Water Breathing for 300 s | Self | 10 | 31 | 200 |
| [AWw] Water Walking | Water Walking for 300 s | Self | 10 | 31 | 200 |

## Conjuration (35)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [CB] Bound Battle-Axe | Bound Battle Axe for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Boots | Bound Boots for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Cuirass | Bound Cuirass for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Dagger | Bound Dagger for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Gauntlets | Bound Gloves for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Helm | Bound Helm for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Longbow | Bound Longbow for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Longsword | Bound Longsword for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Mace | Bound Mace for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Shield | Bound Shield for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Spear | Bound Spear for 60 s | Self | 6 | 29 | 120 |
| [CC] Command Creature | Command Creature 10 for 60 s | Target | 40 | 46 | 800 |
| [CC] Command Humanoid | Command Humanoid 10 for 60 s | Target | 120 | 86 | 2,400 |
| [CCT] Commanding Touch | Command Humanoid 10 for 30 s | Touch | 60 | 56 | 1,200 |
| [CS] Summon Ancestral Ghost | Summon Ghost for 60 s | Self | 20 | 36 | 400 |
| [CS] Summon Bonelord | Summon Bonelord for 60 s | Self | 75 | 64 | 1,500 |
| [CS] Summon Clannfear | Summon Clannfear for 60 s | Self | 65 | 59 | 1,300 |
| [CS] Summon Daedroth | Summon Daedroth for 60 s | Self | 95 | 74 | 1,900 |
| [CS] Summon Dremora | Summon Dremora for 60 s | Self | 85 | 69 | 1,700 |
| [CS] Summon Flame Atronach | Summon Flame Atronach for 60 s | Self | 70 | 61 | 1,400 |
| [CS] Summon Frost Atronach | Summon Frost Atronach for 60 s | Self | 80 | 66 | 1,600 |
| [CS] Summon Golden Saint | Summon Golden Saint for 60 s | Self | 165 | 109 | 3,300 |
| [CS] Summon Greater Bonewalker | Summon Greater Bonewalker for 60 s | Self | 45 | 49 | 900 |
| [CS] Summon Hunger | Summon Hunger for 60 s | Self | 85 | 69 | 1,700 |
| [CS] Summon Least Bonewalker | Summon Least Bonewalker for 60 s | Self | 40 | 46 | 800 |
| [CS] Summon Scamp | Summon Scamp for 60 s | Self | 35 | 44 | 700 |
| [CS] Summon Skeletal Minion | Summon Skeleton for 60 s | Self | 40 | 46 | 800 |
| [CS] Summon Storm Atronach | Summon Storm Atronach for 60 s | Self | 115 | 84 | 2,300 |
| [CS] Summon Winged Twilight | Summon Twilight for 60 s | Self | 155 | 104 | 3,100 |
| [CTu1] Holy Word | Turn Undead 85 for 10 s | Target | 10 | 31 | 200 |
| [CTuA2] Saintly Word | Turn Undead 85 for 60 s, area 10 | Target | 35 | 44 | 700 |
| [CTuT1] Blessed Touch | Turn Undead 85 for 30 s | Touch | 10 | 31 | 200 |
| [CTuT1] Holy Touch | Turn Undead 85 for 60 s | Touch | 15 | 34 | 300 |
| [CTuT1] Turn Undead | Turn Undead 85 for 10 s | Touch | 5 | 29 | 100 |
| [CTuTA2] Saintly Touch | Turn Undead 85 for 60 s, area 10 | Touch | 25 | 39 | 500 |

## Destruction (80)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [DDa3] Health Daedric Bite | Damage Health 50 | Target | 30 | 41 | 600 |
| [DDaT1] Fatigue Fleabite | Damage Fatigue 50 | Touch | 10 | 31 | 200 |
| [DDaT1] Health Spirit Knife | Damage Health 1-20 | Touch | 4 | 28 | 80 |
| [DDaT2] Fatigue Doze | Damage Fatigue 100 | Touch | 20 | 36 | 400 |
| [DDaT2] Health Black Hand | Damage Health 1 for 10 s + Poison 1-2 for 10 s | Touch | 10 | 31 | 200 |
| [DDaT2] Health Heartbite | Damage Health 10-50 | Touch | 10 | 31 | 200 |
| [DDaT3] Fatigue Hornhand | Damage Fatigue 150 | Touch | 30 | 41 | 600 |
| [DDaT] Agility Stumble | Damage Agility 5 | Touch | 5 | 29 | 100 |
| [DDaT] Endurance Emasculate | Damage Endurance 5 | Touch | 5 | 29 | 100 |
| [DDaT] Intelligence Fuddle | Damage Intelligence 5 | Touch | 5 | 29 | 100 |
| [DDaT] Luck Hex | Damage Luck 5 | Touch | 5 | 29 | 100 |
| [DDaT] Magicka Soulpinch | Damage Magicka 20 | Touch | 15 | 34 | 300 |
| [DDaT] Personality Evil Eye | Damage Personality 5 | Touch | 5 | 29 | 100 |
| [DDaT] Speed Clench | Damage Speed 5 | Touch | 5 | 29 | 100 |
| [DDaT] Willpower Woe | Damage Willpower 5 | Touch | 5 | 29 | 100 |
| [DDiT] Armor Eater | Disintegrate Armor 10-30 | Touch | 5 | 29 | 100 |
| [DDiT] Weapon Eater | Disintegrate Weapon 6-25 | Touch | 5 | 29 | 100 |
| [DDr1] Fatigue Sleep | Drain Fatigue 100 for 30 s | Target | 35 | 44 | 700 |
| [DDr1] Magicka Gash Spirit | Drain Magicka 20 for 30 s | Target | 25 | 39 | 500 |
| [DDr1] Willpower Temptation | Drain Willpower 20 for 60 s | Target | 25 | 39 | 500 |
| [DDr2] Willpower Blood Despair | Drain Willpower 30 for 60 s | Target | 40 | 46 | 800 |
| [DDr] Drain Alchemy | Drain Alchemy 25 for 60 s | Target | 20 | 36 | 400 |
| [DDr] Drain Alteration | Drain Alteration 25 for 60 s | Target | 20 | 36 | 400 |
| [DDr] Drain Athletics | Drain Athletics 25 for 60 s | Target | 20 | 36 | 400 |
| [DDr] Drain Block | Drain Block 25 for 60 s | Target | 20 | 36 | 400 |
| [DDr] Drain Conjuration | Drain Conjuration 25 for 60 s | Target | 20 | 36 | 400 |
| [DDr] Drain Destruction | Drain Destruction 25 for 60 s | Target | 20 | 36 | 400 |
| [DDr] Drain Mysticism | Drain Mysticism 25 for 60 s | Target | 20 | 36 | 400 |
| [DDr] Drain Restoration | Drain Restoration 25 for 60 s | Target | 20 | 36 | 400 |
| [DDr] Drain Unarmored | Drain Unarmored 25 for 60 s | Target | 20 | 36 | 400 |
| [DDr] Endurance Enervate | Drain Endurance 20 for 60 s | Target | 25 | 39 | 500 |
| [DDr] Intelligence Distraction | Drain Intelligence 20 for 60 s | Target | 25 | 39 | 500 |
| [DDr] Personality Spite | Drain Personality 20 for 60 s | Target | 25 | 39 | 500 |
| [DDr] Scourge Blade | Drain Long Blade 25 for 60 s + Drain Short Blade 25 for 60 s | Target | 35 | 44 | 700 |
| [DDr] Speed Torpor | Drain Speed 20 for 60 s | Target | 25 | 39 | 500 |
| [DDrT1] Fatigue Wearying Touch | Drain Fatigue 100 for 30 s | Touch | 25 | 39 | 500 |
| [DDrT1] Magicka Gash Spirit | Drain Magicka 20 for 30 s | Touch | 20 | 36 | 400 |
| [DDrT2] Fatigue Exhausting | Drain Fatigue 200 for 60 s | Touch | 50 | 51 | 1,000 |
| [DDrT2] Magicka Flay Spirit | Drain Magicka 40 for 60 s | Touch | 40 | 46 | 800 |
| [DDrT3] Fatigue St. Olms Ordeal | Drain Fatigue 300 for 60 s | Touch | 75 | 64 | 1,500 |
| [DDrT3] Magicka Leech | Drain Magicka 60 for 60 s | Touch | 60 | 56 | 1,200 |
| [DDrT] Agility Clumsy Touch | Drain Agility 20 for 60 s | Touch | 20 | 36 | 400 |
| [DDrT] Drain Blood | Drain Health 10 for 30 s + Drain Magicka 20 for 30 s | Touch | 25 | 39 | 500 |
| [DDrT] Intelligence Distracting | Drain Intelligence 20 for 60 s | Touch | 20 | 36 | 400 |
| [DDrT] Strength Leech | Drain Strength 30 for 60 s | Touch | 30 | 41 | 600 |
| [DDr~] Fatigue Wild Exhaustion | Drain Fatigue 50-300 for 60 s | Target | 60 | 56 | 1,200 |
| [DDr~] Intelligence Wild Daze | Drain Intelligence 5-40 for 60 s | Target | 25 | 39 | 500 |
| [DDr~] Magicka Wild Flay Spirit | Drain Magicka 20-60 for 30 s | Target | 30 | 41 | 600 |
| [DFiA1] Cruel Firebloom | Fire Damage 14-20, area 10 + Fire Damage 1 for 5 s, area 10 | Target | 10 | 31 | 200 |
| [DFiA1] Fireball | Fire Damage 2-20, area 5 + Fire Damage 1 for 5 s, area 5 | Target | 5 | 29 | 100 |
| [DFiA2] Greater Fireball | Fire Damage 2-40, area 10 + Fire Damage 1-2 for 5 s, area 10 | Target | 10 | 31 | 200 |
| [DFiA3] Fire Storm | Fire Damage 1-10 for 10 s, area 10 + Fire Damage 1-4 for 5 s, area 10 | Target | 25 | 39 | 500 |
| [DFiA4] God's Fire | Fire Damage 11-60 for 10 s, area 10 + Fire Damage 4-24 for 5 s, area 10 | Target | 135 | 94 | 2,700 |
| [DFiT1] Fire Bite | Fire Damage 15-30 + Fire Damage 1 for 5 s | Touch | 5 | 29 | 100 |
| [DFrA2] Greater Frostball | Frost Damage 2-40, area 10 + Frost Damage 1 for 3 s, area 10 | Target | 10 | 31 | 200 |
| [DFrA3] Frost Storm | Frost Damage 1-10 for 10 s, area 10 + Frost Damage 1-3 for 3 s, area 10 | Target | 25 | 39 | 500 |
| [DFrA4] God's Frost | Frost Damage 11-60 for 10 s, area 10 + Frost Damage 4-20 for 3 s, area 10 | Target | 135 | 94 | 2,700 |
| [DFrT1] Frostbite | Frost Damage 15-30 + Frost Damage 1 for 3 s | Touch | 5 | 29 | 100 |
| [DPA1] Poison | Poison 1 for 30 s, area 5 | Target | 10 | 31 | 200 |
| [DPA2] Poisonbloom | Poison 1 for 120 s, area 10 | Target | 40 | 46 | 800 |
| [DPA3] Viperbolt | Poison 2 for 60 s, area 10 | Target | 45 | 49 | 900 |
| [DPA4] Toxic Cloud | Poison 2 for 180 s, area 10 | Target | 60 | 56 | 1,200 |
| [DPT1] Poisonous Touch | Poison 1 for 60 s | Touch | 10 | 31 | 200 |
| [DPT3] Deadly Poison | Poison 2 for 120 s | Touch | 45 | 49 | 900 |
| [DPT5] Potent Poison | Poison 3 for 300 s | Touch | 70 | 61 | 1,400 |
| [DSA2] Spark | Shock Damage 2-20, area 5 | Target | 5 | 29 | 100 |
| [DSA3] Shockball | Shock Damage 2-40, area 10 | Target | 10 | 31 | 200 |
| [DSA4] Greater Shockball | Shock Damage 2-60, area 10 | Target | 15 | 34 | 300 |
| [DSA5] Lightning Bolt | Shock Damage 10-50 for 2 s, area 10 | Target | 30 | 41 | 600 |
| [DSA5] Lightning Storm | Shock Damage 2-10 for 10 s, area 20 | Target | 30 | 41 | 600 |
| [DSA6] Shockbloom | Shock Damage 1-25 for 5 s, area 10 | Target | 35 | 44 | 700 |
| [DST1] Shock | Shock Damage 1-15 | Touch | 3 | 28 | 60 |
| [DST2] Stormhand | Damage Health 5-12 + Shock Damage 5-12 | Touch | 5 | 29 | 100 |
| [DW1] Weakness to Fire | Weakness To Fire 25% for 60 s | Target | 25 | 39 | 500 |
| [DW2] Dire Weakness to Fire | Weakness To Fire 50% for 60 s | Target | 35 | 44 | 700 |
| [DW] Dire Weakness to Frost | Weakness To Frost 50% for 60 s | Target | 35 | 44 | 700 |
| [DW] Dire Weakness to Magicka | Weakness To Magicka 50% for 60 s | Target | 35 | 44 | 700 |
| [DW] Dire Weakness to Poison | Weakness To Poison 50% for 60 s | Target | 35 | 44 | 700 |
| [DW] Dire Weakness to Shock | Weakness To Shock 50% for 60 s | Target | 35 | 44 | 700 |
| [DW] Weakness to Common Disease | Weakness To Common Disease 90% for 300 s + Weakness To Poison 25% for 60 s | Target | 15 | 34 | 300 |

## Illusion (42)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [IB1] Crying Eye | Blind 20% for 30 s | Target | 5 | 29 | 100 |
| [IBT2] Alad's Caliginy | Blind 50% for 30 s | Touch | 25 | 39 | 500 |
| [IBT~] Erelvam's Wild Sty | Blind 20-60% for 30 s | Touch | 15 | 34 | 300 |
| [ICa] Calm Creature | Calm Creature 30 for 10 s | Target | 23 | 38 | 460 |
| [ICa] Calm Humanoid | Calm Humanoid 30 for 10 s | Target | 23 | 38 | 460 |
| [ICaT] Calming Touch | Calm Humanoid 30 for 10 s | Touch | 15 | 34 | 300 |
| [ICh1] Chameleon | Chameleon 10% for 30 s | Self | 10 | 31 | 200 |
| [ICh2] Shadow Form | Chameleon 6-15% for 40 s | Self | 15 | 34 | 300 |
| [ICh3] Shadowmask | Chameleon 40-70% for 60 s | Self | 90 | 71 | 1,800 |
| [ICh~] Golanar's Eye-Maze | Chameleon 10-40% for 40 s | Self | 20 | 36 | 400 |
| [ICh~] Shadow Weave | Chameleon 20% for 60 s + Sanctuary 20 for 60 s | Self | 35 | 44 | 700 |
| [ICm1] Charm Mortal | Charm 10 for 5 s | Target | 20 | 36 | 400 |
| [ICmT2] Charming Touch | Charm 20 for 5 s | Touch | 30 | 41 | 600 |
| [ID] Demoralize Creature | Demoralize Creature 85 for 10 s | Target | 20 | 36 | 400 |
| [IDA~] Demoralize Beast | Demoralize Creature 85 for 10 s, area 10 | Target | 30 | 41 | 600 |
| [IF] Frenzy Creature | Frenzy Creature 55 for 10 s | Target | 10 | 31 | 200 |
| [IFT] Frenzy Beast | Frenzy Creature 55 for 10 s | Touch | 5 | 29 | 100 |
| [IFT] Frenzying Touch | Frenzy Humanoid 55 for 10 s | Touch | 15 | 34 | 300 |
| [II1] Brevusa's Averted Eyes | Invisibility for 10 s | Self | 20 | 36 | 400 |
| [II2] Invisibility | Invisibility for 30 s | Self | 60 | 56 | 1,200 |
| [II3] Concealment | Invisibility for 90 s | Self | 120 | 86 | 2,400 |
| [II~] Hide | Invisibility for 30 s + Chameleon 10% for 60 s | Self | 80 | 66 | 1,600 |
| [IL] Light | Light 20 for 300 s | Self | 5 | 29 | 100 |
| [IN] Night-Eye | Night Eye 20 for 300 s | Self | 10 | 31 | 200 |
| [IP2] Medusa's Gaze | Paralyze for 15 s | Target | 75 | 64 | 1,500 |
| [IPT1] Paralysis | Paralyze for 5 s | Touch | 25 | 39 | 500 |
| [IR] Rally Creature | Rally Creature 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 200 |
| [IR] Rally Humanoid | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 200 |
| [IRA~] Rally Beast | Rally Creature 85 for 30 s, area 10 + Restore Fatigue 5 for 30 s, area 10 | Target | 15 | 34 | 300 |
| [IRT] Rallying Touch | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Touch | 5 | 29 | 100 |
| [ISa1] Sotha's Grace | Sanctuary 1-20 for 60 s | Self | 10 | 31 | 200 |
| [ISa2] Sanctuary | Sanctuary 20 for 60 s | Self | 25 | 39 | 500 |
| [ISa~] Father's Hand | Sanctuary 5-40 for 30 s | Self | 20 | 36 | 400 |
| [ISi1] Silence | Silence for 10 s | Target | 25 | 39 | 500 |
| [ISi2] Far Silence | Silence for 20 s | Target | 50 | 51 | 1,000 |
| [ISoA1] Earwig | Sound 5-15% for 30 s, area 20 + Sound 20% for 5 s, area 20 | Target | 10 | 31 | 200 |
| [ISoA1] Noise | Sound 5-15% for 30 s, area 10 + Sound 20% for 5 s, area 10 | Target | 5 | 29 | 100 |
| [ISoA2] Cruel Earwig | Sound 10-30% for 30 s, area 20 + Sound 40% for 5 s, area 20 | Target | 25 | 39 | 500 |
| [ISoA2] Cruel Noise | Sound 10-30% for 30 s, area 10 + Sound 40% for 5 s, area 10 | Target | 20 | 36 | 400 |
| [ISoA3] Dire Earwig | Sound 20-60% for 30 s, area 20 + Sound 80% for 5 s, area 20 | Target | 40 | 46 | 800 |
| [ISoA3] Dire Noise | Sound 20-60% for 30 s, area 10 + Sound 80% for 5 s, area 10 | Target | 30 | 41 | 600 |
| [ISoA~] Wild Earwig | Sound 5-60% for 30 s, area 20 + Sound 20-80% for 5 s, area 20 | Target | 30 | 41 | 600 |

## Mysticism (44)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [MA] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Target | 65 | 59 | 1,300 |
| [MA] Absorb Personality | Absorb Personality 20 for 60 s | Target | 45 | 49 | 900 |
| [MA] Absorb Speed | Absorb Speed 20 for 60 s | Target | 45 | 49 | 900 |
| [MA] Absorb Strength | Absorb Strength 20 for 60 s | Target | 45 | 49 | 900 |
| [MA] Willpower Crimson Despair | Absorb Willpower 30 for 60 s | Target | 65 | 59 | 1,300 |
| [MAT1] Health Righteousness | Absorb Health 10 | Touch | 10 | 31 | 200 |
| [MAT2] Absorb Health | Absorb Health 5-52 | Touch | 35 | 44 | 700 |
| [MAT] Absorb Agility | Absorb Agility 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAT] Absorb Endurance | Absorb Endurance 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAT] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Touch | 45 | 49 | 900 |
| [MAT] Absorb Intelligence | Absorb Intelligence 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAT] Absorb Luck | Absorb Luck 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAT] Absorb Personality | Absorb Personality 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAT] Absorb Speed | Absorb Speed 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAT] Absorb Strength | Absorb Strength 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAT] Absorb Willpower | Absorb Willpower 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAT~] Energy Leech | Absorb Fatigue 5-10 for 30 s + Absorb Magicka 1 for 30 s | Touch | 45 | 49 | 900 |
| [MDe1] Key Tevral's Hawkshaw | Detect Key 50 for 5 s | Self | 5 | 29 | 100 |
| [MDe2] Detect Key | Detect Key 150 for 5 s | Self | 10 | 31 | 200 |
| [MDe] Detect Creature | Detect Animal 150 for 5 s | Self | 20 | 36 | 400 |
| [MDe] Detect Enchantment | Detect Enchantment 150 for 5 s | Self | 5 | 29 | 100 |
| [MDi1] Almalexia's Grace | Dispel 50% | Self | 5 | 29 | 100 |
| [MDi2] Dispel | Dispel 100% | Self | 10 | 31 | 200 |
| [MDiR1] Purge Magic | Dispel 50% | Target | 5 | 29 | 100 |
| [MDm] Demoralize Humanoid | Demoralize Humanoid 85 for 10 s | Target | 20 | 36 | 400 |
| [MDmT] Demoralizing Touch | Demoralize Humanoid 85 for 10 s | Touch | 15 | 34 | 300 |
| [MI] Almsivi Intervention | Almsivi Intervention | Self | 10 | 31 | 200 |
| [MI] Divine Intervention | Divine Intervention | Self | 10 | 31 | 200 |
| [MM] Mark | Mark | Self | 20 | 36 | 400 |
| [MRc] Recall | Recall | Self | 20 | 36 | 400 |
| [MRf1] Sotha's Mirror | Reflect 10% for 30 s | Self | 25 | 39 | 500 |
| [MRf2] Reflect | Reflect 10-20% for 30 s | Self | 40 | 46 | 800 |
| [MRf3] Strong Reflect | Reflect 20-30% for 30 s | Self | 65 | 59 | 1,300 |
| [MRf4] Shalidor's Mirror | Reflect 30% for 30 s | Self | 85 | 69 | 1,700 |
| [MRf5] Llivam's Reversal | Reflect 40% for 30 s | Self | 125 | 89 | 2,500 |
| [MRf~] Wild Reflect | Reflect 10-50% for 30 s | Self | 75 | 64 | 1,500 |
| [MSa1] Spell Absorption | Spell Absorption 10% for 30 s | Self | 25 | 39 | 500 |
| [MSa2] Vivec's Feast | Spell Absorption 15% for 30 s | Self | 35 | 44 | 700 |
| [MSa3] Weak Spelldrinker | Spell Absorption 20% for 30 s | Self | 45 | 49 | 900 |
| [MSa4] Strong Spelldrinker | Spell Absorption 20-30% for 30 s | Self | 65 | 59 | 1,300 |
| [MSa5] Tranasa's Spelltrap | Spell Absorption 40% for 30 s | Self | 125 | 89 | 2,500 |
| [MSa~] Wild Spelldrinker | Spell Absorption 10-50% for 30 s | Self | 75 | 64 | 1,500 |
| [MSoT] Soul Trap | Soul Trap for 60 s | Touch | 5 | 29 | 100 |
| [MTe] Telekinesis | Telekinesis 25 for 5 s | Self | 5 | 29 | 100 |

## Restoration (111)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [RC1] Cure Blight Disease | Cure Blight Disease | Self | 50 | 51 | 1,000 |
| [RC1] Cure Common Disease | Cure Common Disease | Self | 10 | 31 | 200 |
| [RC1] Cure Poison | Cure Poison | Self | 3 | 28 | 60 |
| [RC2] Balyna's Antidote | Cure Poison + Resist Poison 50% for 60 s | Self | 10 | 31 | 200 |
| [RC2] Blight Vivec's Tears | Cure Blight Disease + Resist Blight Disease 50% for 600 s | Self | 60 | 56 | 1,200 |
| [RC2] Disease Rilm's Cure | Cure Common Disease + Resist Common Disease 50% for 600 s | Self | 15 | 34 | 300 |
| [RC3] Panacea | Cure Poison + Cure Common Disease + Cure Blight Disease | Self | 70 | 61 | 1,400 |
| [RCR2] Cure Disease Victim | Cure Common Disease | Target | 15 | 34 | 300 |
| [RCT1] Cure Disease on Other | Cure Common Disease | Touch | 10 | 31 | 200 |
| [RCT1] Poison Seryn's Gift | Cure Poison | Touch | 3 | 28 | 60 |
| [RCT3] Rilm's Gift | Cure Common Disease + Cure Blight Disease | Touch | 60 | 56 | 1,200 |
| [RF1] Divine Aid | Fortify Willpower 5 for 300 s + Fortify Luck 5 for 300 s | Self | 10 | 31 | 200 |
| [RF1] Fatigue Vigor | Fortify Fatigue 200 for 300 s | Self | 10 | 31 | 200 |
| [RF1] Fortify Alchemy Skill | Fortify Alchemy 5 for 300 s | Self | 20 | 36 | 400 |
| [RF1] Fortify Alteration Skill | Fortify Alteration 5 for 300 s | Self | 20 | 36 | 400 |
| [RF1] Fortify Illusion Skill | Fortify Illusion 5 for 300 s | Self | 20 | 36 | 400 |
| [RF1] Fortify Mysticism Skill | Fortify Mysticism 5 for 300 s | Self | 20 | 36 | 400 |
| [RF1] Fortify Restoration Skill | Fortify Restoration 5 for 300 s | Self | 20 | 36 | 400 |
| [RF1] Fortify Unarmored Skill | Fortify Unarmored 5 for 300 s | Self | 20 | 36 | 400 |
| [RF1] Health Vitality | Fortify Health 25 for 300 s | Self | 15 | 34 | 300 |
| [RF1] Luck Turn of the Wheel | Fortify Luck 5-20 for 60 s | Self | 20 | 36 | 400 |
| [RF1] Personality Charisma | Fortify Personality 10 for 300 s | Self | 25 | 39 | 500 |
| [RF1] Speed Quicksilver | Fortify Speed 40 for 300 s | Self | 25 | 39 | 500 |
| [RF1] Troll Strength | Fortify Strength 10 for 300 s | Self | 25 | 39 | 500 |
| [RF2] Alchemy Sublime Wisdom | Fortify Alchemy 10 for 300 s | Self | 40 | 46 | 800 |
| [RF2] Alteration Golden Wisdom | Fortify Alteration 10 for 300 s | Self | 40 | 46 | 800 |
| [RF2] Fatigue Enrichment | Fortify Fatigue 300 for 300 s | Self | 15 | 34 | 300 |
| [RF2] Health Blood Gift | Fortify Health 50 for 300 s | Self | 40 | 46 | 800 |
| [RF2] Illusion Silver Wisdom | Fortify Illusion 10 for 300 s | Self | 40 | 46 | 800 |
| [RF2] Luck Jack of Trades | Fortify Luck 10 for 300 s | Self | 25 | 39 | 500 |
| [RF2] Mysticism Unseen Wisdom | Fortify Mysticism 10 for 300 s | Self | 40 | 46 | 800 |
| [RF2] Orc Strength | Fortify Strength 20 for 300 s | Self | 50 | 51 | 1,000 |
| [RF2] Personality of Zenithar | Fortify Personality 20 for 300 s | Self | 50 | 51 | 1,000 |
| [RF2] Restoration Green Wisdom | Fortify Restoration 10 for 300 s | Self | 40 | 46 | 800 |
| [RF2] Speed Feet of Notorgo | Fortify Speed 80 for 300 s | Self | 50 | 51 | 1,000 |
| [RF2] Unarmored Fluid Evasion | Fortify Unarmored 10 for 300 s | Self | 40 | 46 | 800 |
| [RF2] Willpower Iron Will | Fortify Willpower 10 for 300 s | Self | 25 | 39 | 500 |
| [RF3] Alchemy Sublime Wisdom | Fortify Alchemy 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RF3] Alteration Golden Wisdom | Fortify Alteration 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RF3] Daedric Fatigue | Fortify Fatigue 500 for 300 s | Self | 30 | 41 | 600 |
| [RF3] Daedric Health | Fortify Health 100 for 300 s | Self | 90 | 71 | 1,800 |
| [RF3] Daedric Willpower | Fortify Willpower 20 for 300 s | Self | 50 | 51 | 1,000 |
| [RF3] Illusion Silver Wisdom | Fortify Illusion 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RF3] Mysticism Unseen Wisdom | Fortify Mysticism 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RF3] Restoration Green Wisdom | Fortify Restoration 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RF3] Unarmored Fluid Evasion | Fortify Unarmored 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RF] Agility Nimbleness | Fortify Agility 10 for 300 s | Self | 25 | 39 | 500 |
| [RF] Conjuration Transcendant | Fortify Conjuration 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RF] Destruction Red Wisdom | Fortify Destruction 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RF] Endurance Fortitude | Fortify Endurance 10 for 300 s | Self | 25 | 39 | 500 |
| [RF] Intelligence Wisdom | Fortify Intelligence 10 for 300 s | Self | 25 | 39 | 500 |
| [RF] Magicka Powerwell | Fortify Magicka 50 for 300 s | Self | 25 | 39 | 500 |
| [RF~] Destruction Assured Red | Fortify Destruction 5 for 600 s | Self | 25 | 39 | 500 |
| [RF~] Mysticism Assured Unseen | Fortify Mysticism 5 for 600 s | Self | 25 | 39 | 500 |
| [RH1] Balyna's Efficacious Balm | Restore Health 8-22 | Self | 3 | 28 | 60 |
| [RH1] Balyna's Perfect Balm | Restore Health 5-30 | Self | 4 | 28 | 80 |
| [RH1] Balyna's Soothing Balm | Restore Health 5-12 | Self | 2 | 27 | 40 |
| [RH1] Mother's Kiss | Restore Health 15-20 | Self | 4 | 28 | 80 |
| [RH1] Regenerate | Restore Health 1 for 300 s | Self | 40 | 46 | 800 |
| [RH1] Veloth's Benison | Restore Health 15 | Self | 3 | 28 | 60 |
| [RH1] Veloth's Grace | Restore Health 20 | Self | 5 | 29 | 100 |
| [RH2] Hearth Heal | Restore Health 30-80 | Self | 13 | 33 | 260 |
| [RH2] Rapid Regenerate | Restore Health 3 for 300 s | Self | 90 | 71 | 1,800 |
| [RHT1] Heal Companion | Restore Health 9-15 | Touch | 3 | 28 | 60 |
| [RRe1] Fatigue St. Merris' Rest | Restore Fatigue 100 | Self | 5 | 29 | 100 |
| [RRe2] Fatigue Stamina | Restore Fatigue 400 | Self | 15 | 34 | 300 |
| [RRe] Restore Agility | Restore Agility 50 | Self | 5 | 29 | 100 |
| [RRe] Restore Endurance | Restore Endurance 50 | Self | 5 | 29 | 100 |
| [RRe] Restore Intelligence | Restore Intelligence 50 | Self | 5 | 29 | 100 |
| [RRe] Restore Luck | Restore Luck 50 | Self | 5 | 29 | 100 |
| [RRe] Restore Personality | Restore Personality 50 | Self | 5 | 29 | 100 |
| [RRe] Restore Speed | Restore Speed 50 | Self | 5 | 29 | 100 |
| [RRe] Restore Strength | Restore Strength 50 | Self | 5 | 29 | 100 |
| [RRe] Restore Willpower | Restore Willpower 50 | Self | 5 | 29 | 100 |
| [RRs1] Blight Vivec's Mercy | Resist Blight Disease 70% for 600 s | Self | 25 | 39 | 500 |
| [RRs1] Paralysis Free Action | Resist Paralysis 50% for 60 s | Self | 15 | 34 | 300 |
| [RRs1] Resist Common Disease | Resist Common Disease 50% for 600 s | Self | 5 | 29 | 100 |
| [RRs1] Resist Fire | Resist Fire 20% for 300 s | Self | 20 | 36 | 400 |
| [RRs1] Resist Frost | Resist Frost 20% for 300 s | Self | 20 | 36 | 400 |
| [RRs1] Resist Magicka | Resist Magicka 10% for 300 s | Self | 5 | 29 | 100 |
| [RRs1] Resist Poison | Resist Poison 50% for 600 s | Self | 5 | 29 | 100 |
| [RRs1] Resist Shock | Resist Shock 20% for 300 s | Self | 20 | 36 | 400 |
| [RRs1] Strong Resist Corprus | Resist Corprus 45% for 600 s | Self | 50 | 51 | 1,000 |
| [RRs2] Blight Armiger's Shield | Resist Blight Disease 95% for 600 s | Self | 40 | 46 | 800 |
| [RRs2] Disease Seryn's Blessing | Resist Common Disease 70% for 600 s | Self | 15 | 34 | 300 |
| [RRs2] Great Resist Corprus | Resist Corprus 75% for 600 s | Self | 75 | 64 | 1,500 |
| [RRs2] Resist Paralysis | Resist Paralysis 95% for 60 s | Self | 35 | 44 | 700 |
| [RRs2] Strong Resist Fire | Resist Fire 50% for 300 s | Self | 60 | 56 | 1,200 |
| [RRs2] Strong Resist Frost | Resist Frost 50% for 300 s | Self | 60 | 56 | 1,200 |
| [RRs2] Strong Resist Magicka | Resist Magicka 20% for 300 s | Self | 15 | 34 | 300 |
| [RRs2] Strong Resist Poison | Resist Poison 70% for 600 s | Self | 15 | 34 | 300 |
| [RRs2] Strong Resist Shock | Resist Shock 50% for 300 s | Self | 60 | 56 | 1,200 |
| [RRs3] Great Resist Disease | Resist Common Disease 95% for 600 s | Self | 25 | 39 | 500 |
| [RRs3] Great Resist Fire | Resist Fire 75% for 300 s | Self | 110 | 81 | 2,200 |
| [RRs3] Great Resist Frost | Resist Frost 75% for 300 s | Self | 110 | 81 | 2,200 |
| [RRs3] Great Resist Magicka | Resist Magicka 30% for 300 s | Self | 25 | 39 | 500 |
| [RRs3] Great Resist Shock | Resist Shock 75% for 300 s | Self | 110 | 81 | 2,200 |
| [RRs3] Greater Resist Poison | Resist Poison 90% for 600 s | Self | 25 | 39 | 500 |
| [RRs4] Magickguard | Resist Magicka 50% for 300 s | Self | 45 | 49 | 900 |
| [RRs4] Poisonguard | Resist Poison 95% for 600 s | Self | 40 | 46 | 800 |
| [RRs~] Blight Poet's Whim | Resist Blight Disease 50-85% for 600 s | Self | 15 | 34 | 300 |
| [RRs~] Flameguard | Resist Fire 95% for 30 s | Self | 75 | 64 | 1,500 |
| [RRs~] Frostguard | Resist Frost 95% for 30 s | Self | 75 | 64 | 1,500 |
| [RRs~] Shockguard | Resist Shock 95% for 30 s | Self | 75 | 64 | 1,500 |
| [RRs~] Variable Resist Corprus | Resist Corprus 35-70% for 60 s | Self | 39 | 46 | 780 |
| [RRs~] Variable Resist Disease | Resist Common Disease 50-85% for 600 s | Self | 10 | 31 | 200 |
| [RRs~] Variable Resist Fire | Resist Fire 25-50% for 30 s | Self | 20 | 36 | 400 |
| [RRs~] Variable Resist Frost | Resist Frost 25-50% for 30 s | Self | 20 | 36 | 400 |
| [RRs~] Variable Resist Magicka | Resist Magicka 10-85% for 20 s | Self | 10 | 31 | 200 |
| [RRs~] Variable Resist Poison | Resist Poison 25-95% for 30 s | Self | 10 | 31 | 200 |
| [RRs~] Variable Resist Shock | Resist Shock 25-50% for 30 s | Self | 20 | 36 | 400 |
