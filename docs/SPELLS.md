# The spells for sale

All 359 spells you can buy, with ESC's values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md).

- **Skill** is the skill at which the spell works 80% of the time, with Willpower 40, Luck 40 and full fatigue.
- **Gold** is the base price. Haggling changes it.

## How to read a name

`[DFiA1] Fireball` is **D**estruction, **Fi**re, **A**rea, tier **1**. `[RRF2] Stamina` is **R**estoration, **R**estore, **F**atigue, tier **2**. Every part starts with a capital, and scrolls use the same letters.

1. **School:** **A** Alteration, **C** Conjuration, **D** Destruction, **I** Illusion, **M** Mysticism, **R** Restoration.
2. **What it does:** one or two letters, see the first table.
3. **What it works on**, if there is a choice: see the second table. Several targets stand one after the other: `[RCDBT3] Rilm's Gift` cures **D**isease and **B**light by **T**ouch.
4. **How it reaches:** **T** is touch and **A** is an area. No T means ranged, or on yourself for a spell that helps you. **R** is only there when you would expect yourself: a cure or a Dispel for someone else.
5. **Tier:** higher is stronger. **~** is a creative variant, and no number means there is only one. **!** is a curse that only enemies cast.

| School | Letters |
| --- | --- |
| A Alteration | **B** Burden; **F** Feather; **J** Jump; **Le** Levitate; **Lo** Lock; **O** Open; **Sh** Shield; **Sl** Slowfall; **Sw** Swift Swim; **Wb** Water Breathing; **Ww** Water Walking |
| C Conjuration | **B** Bound gear; **C** Command; **S** Summon; **Tu** Turn Undead |
| D Destruction | **Da** Damage: gone until restored; **Di** Disintegrate; **Dr** Drain: comes back by itself; **Fi** Fire; **Fr** Frost; **Po** Poison; **S** Shock; **W** Weakness |
| I Illusion | **B** Blind; **Ca** Calm; **Ch** Chameleon; **Cm** Charm; **Dm** Demoralize; **F** Frenzy; **I** Invisibility; **L** Light; **N** Night-Eye; **P** Paralyze; **R** Rally; **Sa** Sanctuary; **Si** Silence; **So** Sound |
| M Mysticism | **A** Absorb; **De** Detect; **Di** Dispel; **Dm** Demoralize; **I** Intervention; **M** Mark; **Rf** Reflect; **Rc** Recall; **So** Soul Trap; **Sa** Spell Absorption; **Te** Telekinesis |
| R Restoration | **C** Cure; **F** Fortify; **R** Restore; **Rs** Resist |

| Works on | Letters |
| --- | --- |
| Attributes | **Str** Strength; **Int** Intelligence; **Wil** Willpower; **Agi** Agility; **Spd** Speed; **End** Endurance; **Per** Personality; **Luc** Luck; **Atr** several attributes, or the one that the name says (Restore Agility) |
| Skills | the first three letters, like **Alc** Alchemy |
| The rest | **H** Health; **F** Fatigue; **M** Magicka; **Fi** Fire; **Fr** Frost; **S** Shock; **Po** Poison; **Pa** Paralysis; **D** Common Disease; **B** Blight; **C** Corprus; **Ar** Armor; **We** Weapon; **Hu** Humanoid; **Cr** Creature; **K** Key; **E** Enchantment; **Pro** Proficiency (skills) |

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
| [ABA3] Crushing Burden of Sin | Burden 500 for 15 s, area 25 | Target | 100 | 76 | 2,000 |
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
| [ASh1] Shield | Shield 10 for 60 s | Self | 10 | 31 | 200 |
| [ASh2] First Barrier | Shield 15 for 60 s | Self | 15 | 34 | 300 |
| [ASh3] Second Barrier | Shield 20 for 60 s | Self | 20 | 36 | 400 |
| [ASh4] Third Barrier | Shield 30 for 60 s | Self | 35 | 44 | 700 |
| [ASh5] Fourth Barrier | Shield 40 for 60 s | Self | 50 | 51 | 1,000 |
| [ASh6] Fifth Barrier | Shield 50 for 60 s | Self | 70 | 61 | 1,400 |
| [ASh7] Sixth Barrier | Shield 60 for 60 s | Self | 100 | 76 | 2,000 |
| [AShFi1] Fire Barrier | Fire Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [AShFi2] Fire Shield | Fire Shield 40 for 60 s | Self | 30 | 41 | 600 |
| [AShFi3] Strong Fire Shield | Fire Shield 80 for 60 s | Self | 85 | 69 | 1,700 |
| [AShFr1] Frost Barrier | Frost Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [AShFr2] Frost Shield | Frost Shield 40 for 60 s | Self | 30 | 41 | 600 |
| [AShFr3] Strong Frost Shield | Frost Shield 80 for 60 s | Self | 85 | 69 | 1,700 |
| [AShFr~] Cold Aura | Frost Shield 5 for 180 s | Self | 10 | 31 | 200 |
| [AShS1] Shock Barrier | Lightning Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [AShS2] Lightning Shield | Lightning Shield 40 for 60 s | Self | 30 | 41 | 600 |
| [AShS3] Strong Shock Shield | Lightning Shield 80 for 60 s | Self | 85 | 69 | 1,700 |
| [ASl] Slowfall | Slow Fall 100 for 300 s | Self | 10 | 31 | 200 |
| [ASw1] Buoyancy | Swift Swim 40 for 300 s | Self | 10 | 31 | 200 |
| [ASw2] Swimmer's Blessing | Swift Swim 80 for 300 s + Water Breathing for 300 s | Self | 15 | 34 | 300 |
| [AWb1] Vivec's Kiss | Water Breathing for 60 s | Self | 5 | 29 | 100 |
| [AWb2] Water Breathing | Water Breathing for 300 s | Self | 10 | 31 | 200 |
| [AWw] Water Walking | Water Walking for 300 s | Self | 10 | 31 | 200 |

## Conjuration (35)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [CBAr] Bound Boots | Bound Boots for 60 s | Self | 6 | 29 | 120 |
| [CBAr] Bound Cuirass | Bound Cuirass for 60 s | Self | 6 | 29 | 120 |
| [CBAr] Bound Gauntlets | Bound Gloves for 60 s | Self | 6 | 29 | 120 |
| [CBAr] Bound Helm | Bound Helm for 60 s | Self | 6 | 29 | 120 |
| [CBAr] Bound Shield | Bound Shield for 60 s | Self | 6 | 29 | 120 |
| [CBWe] Bound Battle-Axe | Bound Battle Axe for 60 s | Self | 6 | 29 | 120 |
| [CBWe] Bound Dagger | Bound Dagger for 60 s | Self | 6 | 29 | 120 |
| [CBWe] Bound Longbow | Bound Longbow for 60 s | Self | 6 | 29 | 120 |
| [CBWe] Bound Longsword | Bound Longsword for 60 s | Self | 6 | 29 | 120 |
| [CBWe] Bound Mace | Bound Mace for 60 s | Self | 6 | 29 | 120 |
| [CBWe] Bound Spear | Bound Spear for 60 s | Self | 6 | 29 | 120 |
| [CCCr] Command Creature | Command Creature 10 for 60 s | Target | 40 | 46 | 800 |
| [CCHu] Command Humanoid | Command Humanoid 10 for 60 s | Target | 120 | 86 | 2,400 |
| [CCHuT] Commanding Touch | Command Humanoid 10 for 30 s | Touch | 60 | 56 | 1,200 |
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
| [DDaAgiT] Stumble | Damage Agility 5 | Touch | 5 | 29 | 100 |
| [DDaEndT] Emasculate | Damage Endurance 5 | Touch | 5 | 29 | 100 |
| [DDaFT1] Fleabite | Damage Fatigue 50 | Touch | 10 | 31 | 200 |
| [DDaFT2] Doze | Damage Fatigue 100 | Touch | 20 | 36 | 400 |
| [DDaFT3] Hornhand | Damage Fatigue 150 | Touch | 30 | 41 | 600 |
| [DDaH3] Daedric Bite | Damage Health 50 | Target | 30 | 41 | 600 |
| [DDaHT1] Spirit Knife | Damage Health 1-20 | Touch | 4 | 28 | 80 |
| [DDaHT2] Black Hand | Damage Health 1 for 10 s + Poison 1-2 for 10 s | Touch | 10 | 31 | 200 |
| [DDaHT2] Heartbite | Damage Health 10-50 | Touch | 10 | 31 | 200 |
| [DDaIntT] Fuddle | Damage Intelligence 5 | Touch | 5 | 29 | 100 |
| [DDaLucT] Hex | Damage Luck 5 | Touch | 5 | 29 | 100 |
| [DDaMT] Soulpinch | Damage Magicka 20 | Touch | 15 | 34 | 300 |
| [DDaPerT] Evil Eye | Damage Personality 5 | Touch | 5 | 29 | 100 |
| [DDaSpdT] Clench | Damage Speed 5 | Touch | 5 | 29 | 100 |
| [DDaWilT] Woe | Damage Willpower 5 | Touch | 5 | 29 | 100 |
| [DDiArT] Armor Eater | Disintegrate Armor 10-30 | Touch | 5 | 29 | 100 |
| [DDiWeT] Weapon Eater | Disintegrate Weapon 6-25 | Touch | 5 | 29 | 100 |
| [DDrAgiT] Clumsy Touch | Drain Agility 20 for 60 s | Touch | 20 | 36 | 400 |
| [DDrAlc] Drain Alchemy | Drain Alchemy 25 for 60 s | Target | 20 | 36 | 400 |
| [DDrAlt] Drain Alteration | Drain Alteration 25 for 60 s | Target | 20 | 36 | 400 |
| [DDrAth] Drain Athletics | Drain Athletics 25 for 60 s | Target | 20 | 36 | 400 |
| [DDrBlo] Drain Block | Drain Block 25 for 60 s | Target | 20 | 36 | 400 |
| [DDrCon] Drain Conjuration | Drain Conjuration 25 for 60 s | Target | 20 | 36 | 400 |
| [DDrDes] Drain Destruction | Drain Destruction 25 for 60 s | Target | 20 | 36 | 400 |
| [DDrEnd] Enervate | Drain Endurance 20 for 60 s | Target | 25 | 39 | 500 |
| [DDrF1] Sleep | Drain Fatigue 100 for 30 s | Target | 35 | 44 | 700 |
| [DDrFT1] Wearying Touch | Drain Fatigue 100 for 30 s | Touch | 25 | 39 | 500 |
| [DDrFT2] Exhausting Touch | Drain Fatigue 200 for 60 s | Touch | 50 | 51 | 1,000 |
| [DDrFT3] Ordeal of St. Olms | Drain Fatigue 300 for 60 s | Touch | 75 | 64 | 1,500 |
| [DDrF~] Wild Exhaustion | Drain Fatigue 50-300 for 60 s | Target | 60 | 56 | 1,200 |
| [DDrHMT] Drain Blood | Drain Health 10 for 30 s + Drain Magicka 20 for 30 s | Touch | 25 | 39 | 500 |
| [DDrInt] Distraction | Drain Intelligence 20 for 60 s | Target | 25 | 39 | 500 |
| [DDrIntT] Distracting Touch | Drain Intelligence 20 for 60 s | Touch | 20 | 36 | 400 |
| [DDrInt~] Wild Distraction | Drain Intelligence 5-40 for 60 s | Target | 25 | 39 | 500 |
| [DDrLonSho] Scourge Blade | Drain Long Blade 25 for 60 s + Drain Short Blade 25 for 60 s | Target | 35 | 44 | 700 |
| [DDrM1] Gash Spirit | Drain Magicka 20 for 30 s | Target | 25 | 39 | 500 |
| [DDrMT1] Gash Spirit | Drain Magicka 20 for 30 s | Touch | 20 | 36 | 400 |
| [DDrMT2] Flay Spirit | Drain Magicka 40 for 60 s | Touch | 40 | 46 | 800 |
| [DDrMT3] Magicka Leech | Drain Magicka 60 for 60 s | Touch | 60 | 56 | 1,200 |
| [DDrMys] Drain Mysticism | Drain Mysticism 25 for 60 s | Target | 20 | 36 | 400 |
| [DDrM~] Wild Flay Spirit | Drain Magicka 20-60 for 30 s | Target | 30 | 41 | 600 |
| [DDrPer] Spite | Drain Personality 20 for 60 s | Target | 25 | 39 | 500 |
| [DDrRes] Drain Restoration | Drain Restoration 25 for 60 s | Target | 20 | 36 | 400 |
| [DDrSpd] Torpor | Drain Speed 20 for 60 s | Target | 25 | 39 | 500 |
| [DDrStrT] Strength Leech | Drain Strength 30 for 60 s | Touch | 30 | 41 | 600 |
| [DDrUna] Drain Unarmored | Drain Unarmored 25 for 60 s | Target | 20 | 36 | 400 |
| [DDrWil1] Temptation | Drain Willpower 20 for 60 s | Target | 25 | 39 | 500 |
| [DDrWil2] Blood Despair | Drain Willpower 30 for 60 s | Target | 40 | 46 | 800 |
| [DFiA1] Cruel Firebloom | Fire Damage 14-20, area 10 + Fire Damage 1 for 5 s, area 10 | Target | 10 | 31 | 200 |
| [DFiA1] Fireball | Fire Damage 2-20, area 5 + Fire Damage 1 for 5 s, area 5 | Target | 5 | 29 | 100 |
| [DFiA2] Greater Fireball | Fire Damage 2-40, area 10 + Fire Damage 1-2 for 5 s, area 10 | Target | 10 | 31 | 200 |
| [DFiA3] Fire Storm | Fire Damage 1-10 for 10 s, area 35 + Fire Damage 1-4 for 5 s, area 35 | Target | 25 | 39 | 500 |
| [DFiA4] God's Fire | Fire Damage 11-60 for 10 s, area 40 + Fire Damage 4-24 for 5 s, area 40 | Target | 135 | 94 | 2,700 |
| [DFiT1] Fire Bite | Fire Damage 15-30 + Fire Damage 1 for 5 s | Touch | 5 | 29 | 100 |
| [DFrA2] Greater Frostball | Frost Damage 2-40, area 10 + Frost Damage 1 for 3 s, area 10 | Target | 10 | 31 | 200 |
| [DFrA3] Frost Storm | Frost Damage 1-10 for 10 s, area 35 + Frost Damage 1-3 for 3 s, area 35 | Target | 25 | 39 | 500 |
| [DFrA4] God's Frost | Frost Damage 11-60 for 10 s, area 40 + Frost Damage 4-20 for 3 s, area 40 | Target | 135 | 94 | 2,700 |
| [DFrT1] Frostbite | Frost Damage 15-30 + Frost Damage 1 for 3 s | Touch | 5 | 29 | 100 |
| [DPoA1] Poison | Poison 1 for 15 s, area 5 | Target | 10 | 31 | 200 |
| [DPoA3] Poisonbloom | Poison 1 for 120 s, area 20 | Target | 45 | 49 | 900 |
| [DPoA3] Viperbolt | Poison 2 for 60 s, area 5 | Target | 50 | 51 | 1,000 |
| [DPoA4] Toxic Cloud | Poison 2 for 180 s, area 35 | Target | 65 | 59 | 1,300 |
| [DPoT1] Poisonous Touch | Poison 1 for 30 s | Touch | 10 | 31 | 200 |
| [DPoT3] Deadly Poison | Poison 2 for 120 s | Touch | 50 | 51 | 1,000 |
| [DPoT5] Potent Poison | Poison 3 for 300 s | Touch | 75 | 64 | 1,500 |
| [DSA2] Spark | Shock Damage 2-20, area 5 | Target | 5 | 29 | 100 |
| [DSA3] Shockball | Shock Damage 2-40, area 15 | Target | 10 | 31 | 200 |
| [DSA4] Greater Shockball | Shock Damage 2-60, area 15 | Target | 15 | 34 | 300 |
| [DSA5] Lightning Bolt | Shock Damage 10-50 for 2 s, area 15 | Target | 30 | 41 | 600 |
| [DSA5] Lightning Storm | Shock Damage 2-10 for 10 s, area 35 | Target | 30 | 41 | 600 |
| [DSA6] Shockbloom | Shock Damage 1-25 for 5 s, area 20 | Target | 35 | 44 | 700 |
| [DST1] Shock | Shock Damage 1-15 | Touch | 3 | 28 | 60 |
| [DST2] Stormhand | Damage Health 5-12 + Shock Damage 5-12 | Touch | 5 | 29 | 100 |
| [DWFi1] Weakness to Fire | Weakness To Fire 25% for 60 s | Target | 25 | 39 | 500 |
| [DWFi2] Dire Weakness to Fire | Weakness To Fire 50% for 60 s | Target | 35 | 44 | 700 |
| [DWFr] Dire Weakness to Frost | Weakness To Frost 50% for 60 s | Target | 35 | 44 | 700 |
| [DWM] Dire Weakness to Magicka | Weakness To Magicka 50% for 60 s | Target | 35 | 44 | 700 |
| [DWPo] Dire Weakness to Poison | Weakness To Poison 200% for 60 s | Target | 20 | 36 | 400 |
| [DWPoD] Weakness to Disease | Weakness To Common Disease 90% for 300 s + Weakness To Poison 25% for 60 s | Target | 15 | 34 | 300 |
| [DWS] Dire Weakness to Shock | Weakness To Shock 50% for 60 s | Target | 35 | 44 | 700 |

## Illusion (42)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [IB1] Crying Eye | Blind 20% for 30 s | Target | 5 | 29 | 100 |
| [IBT2] Alad's Caliginy | Blind 50% for 30 s | Touch | 25 | 39 | 500 |
| [IBT~] Erelvam's Wild Sty | Blind 20-60% for 30 s | Touch | 15 | 34 | 300 |
| [ICaCr] Calm Creature | Calm Creature 30 for 10 s | Target | 23 | 38 | 460 |
| [ICaHu] Calm Humanoid | Calm Humanoid 30 for 10 s | Target | 23 | 38 | 460 |
| [ICaHuT] Calming Touch | Calm Humanoid 30 for 10 s | Touch | 15 | 34 | 300 |
| [ICh1] Chameleon | Chameleon 10% for 30 s | Self | 10 | 31 | 200 |
| [ICh2] Shadow Form | Chameleon 6-15% for 40 s | Self | 15 | 34 | 300 |
| [ICh3] Shadowmask | Chameleon 40-70% for 60 s | Self | 90 | 71 | 1,800 |
| [ICh~] Golanar's Eye-Maze | Chameleon 10-40% for 40 s | Self | 20 | 36 | 400 |
| [ICh~] Shadow Weave | Chameleon 20% for 60 s + Sanctuary 20 for 60 s | Self | 35 | 44 | 700 |
| [ICm1] Charm Mortal | Charm 10 for 5 s | Target | 20 | 36 | 400 |
| [ICmT2] Charming Touch | Charm 20 for 5 s | Touch | 30 | 41 | 600 |
| [IDmCr] Demoralize Creature | Demoralize Creature 85 for 10 s | Target | 20 | 36 | 400 |
| [IDmCrA~] Demoralize Beast | Demoralize Creature 85 for 10 s, area 10 | Target | 30 | 41 | 600 |
| [IFCr] Frenzy Creature | Frenzy Creature 55 for 10 s | Target | 10 | 31 | 200 |
| [IFCrT] Frenzy Beast | Frenzy Creature 55 for 10 s | Touch | 5 | 29 | 100 |
| [IFHuT] Frenzying Touch | Frenzy Humanoid 55 for 10 s | Touch | 15 | 34 | 300 |
| [II1] Brevusa's Averted Eyes | Invisibility for 10 s | Self | 20 | 36 | 400 |
| [II2] Invisibility | Invisibility for 30 s | Self | 60 | 56 | 1,200 |
| [II3] Concealment | Invisibility for 90 s | Self | 120 | 86 | 2,400 |
| [II~] Hide | Invisibility for 30 s + Chameleon 10% for 60 s | Self | 80 | 66 | 1,600 |
| [IL] Light | Light 20 for 300 s | Self | 5 | 29 | 100 |
| [IN] Night-Eye | Night Eye 20 for 300 s | Self | 10 | 31 | 200 |
| [IP2] Medusa's Gaze | Paralyze for 15 s | Target | 75 | 64 | 1,500 |
| [IPT1] Paralysis | Paralyze for 5 s | Touch | 25 | 39 | 500 |
| [IRCr] Rally Creature | Rally Creature 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 200 |
| [IRCrA~] Rally Beast | Rally Creature 85 for 30 s, area 10 + Restore Fatigue 5 for 30 s, area 10 | Target | 15 | 34 | 300 |
| [IRHu] Rally Humanoid | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 200 |
| [IRHuT] Rallying Touch | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Touch | 5 | 29 | 100 |
| [ISa1] Sotha's Grace | Sanctuary 1-20 for 60 s | Self | 10 | 31 | 200 |
| [ISa2] Sanctuary | Sanctuary 20 for 60 s | Self | 25 | 39 | 500 |
| [ISa~] Father's Hand | Sanctuary 5-40 for 30 s | Self | 20 | 36 | 400 |
| [ISi1] Silence | Silence for 10 s | Target | 25 | 39 | 500 |
| [ISi2] Far Silence | Silence for 20 s | Target | 50 | 51 | 1,000 |
| [ISoA1] Earwig | Sound 5-15% for 30 s, area 20 + Sound 20% for 5 s, area 20 | Target | 10 | 31 | 200 |
| [ISoA1] Noise | Sound 5-15% for 30 s, area 10 + Sound 20% for 5 s, area 10 | Target | 5 | 29 | 100 |
| [ISoA2] Cruel Earwig | Sound 10-30% for 30 s, area 20 + Sound 40% for 5 s, area 20 | Target | 25 | 39 | 500 |
| [ISoA2] Cruel Noise | Sound 10-30% for 30 s, area 10 + Sound 40% for 5 s, area 10 | Target | 20 | 36 | 400 |
| [ISoA3] Dire Earwig | Sound 20-60% for 30 s, area 30 + Sound 80% for 5 s, area 30 | Target | 40 | 46 | 800 |
| [ISoA3] Dire Noise | Sound 20-60% for 30 s, area 15 + Sound 80% for 5 s, area 15 | Target | 30 | 41 | 600 |
| [ISoA~] Wild Earwig | Sound 5-60% for 30 s, area 20 + Sound 20-80% for 5 s, area 20 | Target | 30 | 41 | 600 |

## Mysticism (44)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [MAAgiT] Absorb Agility | Absorb Agility 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAEndT] Absorb Endurance | Absorb Endurance 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAF] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Target | 65 | 59 | 1,300 |
| [MAFMT~] Energy Leech | Absorb Fatigue 5-10 for 30 s + Absorb Magicka 1 for 30 s | Touch | 45 | 49 | 900 |
| [MAFT] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Touch | 45 | 49 | 900 |
| [MAHT1] Righteousness | Absorb Health 10 | Touch | 10 | 31 | 200 |
| [MAHT2] Absorb Health | Absorb Health 5-52 | Touch | 35 | 44 | 700 |
| [MAIntT] Absorb Intelligence | Absorb Intelligence 20 for 60 s | Touch | 35 | 44 | 700 |
| [MALucT] Absorb Luck | Absorb Luck 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAPer] Absorb Personality | Absorb Personality 20 for 60 s | Target | 45 | 49 | 900 |
| [MAPerT] Absorb Personality | Absorb Personality 20 for 60 s | Touch | 35 | 44 | 700 |
| [MASpd] Absorb Speed | Absorb Speed 20 for 60 s | Target | 45 | 49 | 900 |
| [MASpdT] Absorb Speed | Absorb Speed 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAStr] Absorb Strength | Absorb Strength 20 for 60 s | Target | 45 | 49 | 900 |
| [MAStrT] Absorb Strength | Absorb Strength 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAWil] Crimson Despair | Absorb Willpower 30 for 60 s | Target | 65 | 59 | 1,300 |
| [MAWilT] Absorb Willpower | Absorb Willpower 20 for 60 s | Touch | 35 | 44 | 700 |
| [MDeCr] Detect Creature | Detect Animal 150 for 5 s | Self | 20 | 36 | 400 |
| [MDeE] Detect Enchantment | Detect Enchantment 150 for 5 s | Self | 5 | 29 | 100 |
| [MDeK1] Tevral's Hawkshaw | Detect Key 50 for 5 s | Self | 5 | 29 | 100 |
| [MDeK2] Detect Key | Detect Key 150 for 5 s | Self | 10 | 31 | 200 |
| [MDi1] Almalexia's Grace | Dispel 50% | Self | 5 | 29 | 100 |
| [MDi2] Dispel | Dispel 100% | Self | 10 | 31 | 200 |
| [MDiR1] Purge Magic | Dispel 50% | Target | 5 | 29 | 100 |
| [MDmHu] Demoralize Humanoid | Demoralize Humanoid 85 for 10 s | Target | 20 | 36 | 400 |
| [MDmHuT] Demoralizing Touch | Demoralize Humanoid 85 for 10 s | Touch | 15 | 34 | 300 |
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
| [RCB1] Cure Blight Disease | Cure Blight Disease | Self | 50 | 51 | 1,000 |
| [RCB2] Vivec's Tears | Cure Blight Disease + Resist Blight Disease 50% for 600 s | Self | 60 | 56 | 1,200 |
| [RCD1] Cure Common Disease | Cure Common Disease | Self | 10 | 31 | 200 |
| [RCD2] Rilm's Cure | Cure Common Disease + Resist Common Disease 50% for 600 s | Self | 15 | 34 | 300 |
| [RCDBT3] Rilm's Gift | Cure Common Disease + Cure Blight Disease | Touch | 60 | 56 | 1,200 |
| [RCDR2] Cure Disease Victim | Cure Common Disease | Target | 15 | 34 | 300 |
| [RCDT1] Cure Disease on Other | Cure Common Disease | Touch | 10 | 31 | 200 |
| [RCPo1] Cure Poison | Cure Poison | Self | 5 | 29 | 100 |
| [RCPo2] Balyna's Antidote | Cure Poison + Resist Poison 50% for 60 s | Self | 10 | 31 | 200 |
| [RCPoDB3] Panacea | Cure Poison + Cure Common Disease + Cure Blight Disease | Self | 70 | 61 | 1,400 |
| [RCPoT1] Seryn's Gift | Cure Poison | Touch | 3 | 28 | 60 |
| [RFAgi] Nimbleness | Fortify Agility 10 for 300 s | Self | 25 | 39 | 500 |
| [RFAlc1] Fortify Alchemy | Fortify Alchemy 5 for 300 s | Self | 20 | 36 | 400 |
| [RFAlc2] Sublime Wisdom | Fortify Alchemy 10 for 300 s | Self | 40 | 46 | 800 |
| [RFAlc3] Sublime Wisdom | Fortify Alchemy 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RFAlt1] Fortify Alteration | Fortify Alteration 5 for 300 s | Self | 20 | 36 | 400 |
| [RFAlt2] Golden Wisdom | Fortify Alteration 10 for 300 s | Self | 40 | 46 | 800 |
| [RFAlt3] Golden Wisdom | Fortify Alteration 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RFCon] Transcendant Wisdom | Fortify Conjuration 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RFDes] Red Wisdom | Fortify Destruction 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RFDes~] Assured Red Wisdom | Fortify Destruction 5 for 600 s | Self | 25 | 39 | 500 |
| [RFEnd] Fortitude | Fortify Endurance 10 for 300 s | Self | 25 | 39 | 500 |
| [RFF1] Vigor | Fortify Fatigue 200 for 300 s | Self | 10 | 31 | 200 |
| [RFF2] Enrichment | Fortify Fatigue 300 for 300 s | Self | 15 | 34 | 300 |
| [RFF3] Daedric Fatigue | Fortify Fatigue 500 for 300 s | Self | 30 | 41 | 600 |
| [RFH1] Vitality | Fortify Health 25 for 300 s | Self | 15 | 34 | 300 |
| [RFH2] Blood Gift | Fortify Health 50 for 300 s | Self | 40 | 46 | 800 |
| [RFH3] Daedric Health | Fortify Health 100 for 300 s | Self | 90 | 71 | 1,800 |
| [RFIll1] Fortify Illusion | Fortify Illusion 5 for 300 s | Self | 20 | 36 | 400 |
| [RFIll2] Silver Wisdom | Fortify Illusion 10 for 300 s | Self | 40 | 46 | 800 |
| [RFIll3] Silver Wisdom | Fortify Illusion 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RFInt] Wisdom | Fortify Intelligence 10 for 300 s | Self | 25 | 39 | 500 |
| [RFLuc1] Turn of the Wheel | Fortify Luck 5-20 for 60 s | Self | 20 | 36 | 400 |
| [RFLuc2] Jack of Trades | Fortify Luck 10 for 300 s | Self | 25 | 39 | 500 |
| [RFM] Powerwell | Fortify Magicka 50 for 300 s | Self | 25 | 39 | 500 |
| [RFMys1] Fortify Mysticism | Fortify Mysticism 5 for 300 s | Self | 20 | 36 | 400 |
| [RFMys2] Unseen Wisdom | Fortify Mysticism 10 for 300 s | Self | 40 | 46 | 800 |
| [RFMys3] Unseen Wisdom | Fortify Mysticism 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RFMys~] Assured Unseen Wisdom | Fortify Mysticism 5 for 600 s | Self | 25 | 39 | 500 |
| [RFPer1] Charisma | Fortify Personality 10 for 300 s | Self | 25 | 39 | 500 |
| [RFPer2] Zenithar's Gospel | Fortify Personality 20 for 300 s | Self | 50 | 51 | 1,000 |
| [RFRes1] Fortify Restoration | Fortify Restoration 5 for 300 s | Self | 20 | 36 | 400 |
| [RFRes2] Green Wisdom | Fortify Restoration 10 for 300 s | Self | 40 | 46 | 800 |
| [RFRes3] Green Wisdom | Fortify Restoration 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RFSpd1] Quicksilver | Fortify Speed 40 for 300 s | Self | 25 | 39 | 500 |
| [RFSpd2] Feet of Notorgo | Fortify Speed 80 for 300 s | Self | 50 | 51 | 1,000 |
| [RFStr1] Troll Strength | Fortify Strength 10 for 300 s | Self | 25 | 39 | 500 |
| [RFStr2] Orc Strength | Fortify Strength 20 for 300 s | Self | 50 | 51 | 1,000 |
| [RFUna1] Fortify Unarmored | Fortify Unarmored 5 for 300 s | Self | 20 | 36 | 400 |
| [RFUna2] Fluid Evasion | Fortify Unarmored 10 for 300 s | Self | 40 | 46 | 800 |
| [RFUna3] Fluid Evasion | Fortify Unarmored 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RFWil2] Iron Will | Fortify Willpower 10 for 300 s | Self | 25 | 39 | 500 |
| [RFWil3] Daedric Willpower | Fortify Willpower 20 for 300 s | Self | 50 | 51 | 1,000 |
| [RFWilLuc1] Divine Aid | Fortify Willpower 5 for 300 s + Fortify Luck 5 for 300 s | Self | 10 | 31 | 200 |
| [RRAtr] Restore Agility | Restore Agility 50 | Self | 5 | 29 | 100 |
| [RRAtr] Restore Endurance | Restore Endurance 50 | Self | 5 | 29 | 100 |
| [RRAtr] Restore Intelligence | Restore Intelligence 50 | Self | 5 | 29 | 100 |
| [RRAtr] Restore Luck | Restore Luck 50 | Self | 5 | 29 | 100 |
| [RRAtr] Restore Personality | Restore Personality 50 | Self | 5 | 29 | 100 |
| [RRAtr] Restore Speed | Restore Speed 50 | Self | 5 | 29 | 100 |
| [RRAtr] Restore Strength | Restore Strength 50 | Self | 5 | 29 | 100 |
| [RRAtr] Restore Willpower | Restore Willpower 50 | Self | 5 | 29 | 100 |
| [RRF1] Rest of St. Merris | Restore Fatigue 100 | Self | 5 | 29 | 100 |
| [RRF2] Stamina | Restore Fatigue 400 | Self | 15 | 34 | 300 |
| [RRH1] Balyna's Effective Balm | Restore Health 8-22 | Self | 3 | 28 | 60 |
| [RRH1] Balyna's Perfect Balm | Restore Health 5-30 | Self | 4 | 28 | 80 |
| [RRH1] Balyna's Soothing Balm | Restore Health 5-12 | Self | 2 | 27 | 40 |
| [RRH1] Mother's Kiss | Restore Health 15-20 | Self | 4 | 28 | 80 |
| [RRH1] Regenerate | Restore Health 1 for 300 s | Self | 40 | 46 | 800 |
| [RRH1] Veloth's Benison | Restore Health 15 | Self | 3 | 28 | 60 |
| [RRH1] Veloth's Grace | Restore Health 20 | Self | 5 | 29 | 100 |
| [RRH2] Hearth Heal | Restore Health 30-80 | Self | 13 | 33 | 260 |
| [RRH2] Rapid Regenerate | Restore Health 3 for 300 s | Self | 90 | 71 | 1,800 |
| [RRHT1] Heal Companion | Restore Health 9-15 | Touch | 3 | 28 | 60 |
| [RRsB1] Vivec's Mercy | Resist Blight Disease 70% for 600 s | Self | 25 | 39 | 500 |
| [RRsB2] Shield of the Armiger | Resist Blight Disease 95% for 600 s | Self | 40 | 46 | 800 |
| [RRsB~] Poet's Whim | Resist Blight Disease 50-85% for 600 s | Self | 15 | 34 | 300 |
| [RRsC1] Strong Resist Corprus | Resist Corprus 45% for 600 s | Self | 50 | 51 | 1,000 |
| [RRsC2] Great Resist Corprus | Resist Corprus 75% for 600 s | Self | 75 | 64 | 1,500 |
| [RRsC~] Variable Resist Corprus | Resist Corprus 35-70% for 60 s | Self | 39 | 46 | 780 |
| [RRsD1] Resist Common Disease | Resist Common Disease 50% for 600 s | Self | 5 | 29 | 100 |
| [RRsD2] Seryn's Blessing | Resist Common Disease 70% for 600 s | Self | 15 | 34 | 300 |
| [RRsD3] Great Resist Disease | Resist Common Disease 95% for 600 s | Self | 25 | 39 | 500 |
| [RRsD~] Variable Resist Disease | Resist Common Disease 50-85% for 600 s | Self | 10 | 31 | 200 |
| [RRsFi1] Resist Fire | Resist Fire 20% for 300 s | Self | 20 | 36 | 400 |
| [RRsFi2] Strong Resist Fire | Resist Fire 50% for 300 s | Self | 60 | 56 | 1,200 |
| [RRsFi3] Great Resist Fire | Resist Fire 75% for 300 s | Self | 110 | 81 | 2,200 |
| [RRsFi~] Flameguard | Resist Fire 95% for 30 s | Self | 75 | 64 | 1,500 |
| [RRsFi~] Variable Resist Fire | Resist Fire 25-50% for 30 s | Self | 20 | 36 | 400 |
| [RRsFr1] Resist Frost | Resist Frost 20% for 300 s | Self | 20 | 36 | 400 |
| [RRsFr2] Strong Resist Frost | Resist Frost 50% for 300 s | Self | 60 | 56 | 1,200 |
| [RRsFr3] Great Resist Frost | Resist Frost 75% for 300 s | Self | 110 | 81 | 2,200 |
| [RRsFr~] Frostguard | Resist Frost 95% for 30 s | Self | 75 | 64 | 1,500 |
| [RRsFr~] Variable Resist Frost | Resist Frost 25-50% for 30 s | Self | 20 | 36 | 400 |
| [RRsM1] Resist Magicka | Resist Magicka 10% for 300 s | Self | 5 | 29 | 100 |
| [RRsM2] Strong Resist Magicka | Resist Magicka 20% for 300 s | Self | 15 | 34 | 300 |
| [RRsM3] Great Resist Magicka | Resist Magicka 30% for 300 s | Self | 25 | 39 | 500 |
| [RRsM4] Magickguard | Resist Magicka 50% for 300 s | Self | 45 | 49 | 900 |
| [RRsM~] Variable Resist Magicka | Resist Magicka 10-85% for 20 s | Self | 10 | 31 | 200 |
| [RRsPa1] Free Action | Resist Paralysis 50% for 60 s | Self | 15 | 34 | 300 |
| [RRsPa2] Resist Paralysis | Resist Paralysis 95% for 60 s | Self | 35 | 44 | 700 |
| [RRsPo1] Resist Poison | Resist Poison 50% for 600 s | Self | 5 | 29 | 100 |
| [RRsPo2] Strong Resist Poison | Resist Poison 70% for 600 s | Self | 10 | 31 | 200 |
| [RRsPo3] Greater Resist Poison | Resist Poison 90% for 600 s | Self | 20 | 36 | 400 |
| [RRsPo4] Poisonguard | Resist Poison 95% for 600 s | Self | 25 | 39 | 500 |
| [RRsPo~] Variable Resist Poison | Resist Poison 25-95% for 30 s | Self | 10 | 31 | 200 |
| [RRsS1] Resist Shock | Resist Shock 20% for 300 s | Self | 20 | 36 | 400 |
| [RRsS2] Strong Resist Shock | Resist Shock 50% for 300 s | Self | 60 | 56 | 1,200 |
| [RRsS3] Great Resist Shock | Resist Shock 75% for 300 s | Self | 110 | 81 | 2,200 |
| [RRsS~] Shockguard | Resist Shock 95% for 30 s | Self | 75 | 64 | 1,500 |
| [RRsS~] Variable Resist Shock | Resist Shock 25-50% for 30 s | Self | 20 | 36 | 400 |
