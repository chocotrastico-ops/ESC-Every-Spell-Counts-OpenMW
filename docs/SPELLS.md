# The spells for sale

All 359 spells you can buy, with ESC's values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md).

- **Skill** is the skill at which the spell works 80% of the time, with Willpower 40, Luck 40 and full fatigue.
- **Gold** is the base price. Haggling changes it.

## How to read a name

`[DF1] Fireball` is **D**estruction, **F**ire, tier **1**. `[RCT3&] Rilm's Gift` is **R**estoration, **C**ure Common Disease, **T**ouch, tier **3**, and it does something more. Scrolls use the same letters. The tag only tells you the spell's main effect.

1. **School:** **A** Alteration, **C** Conjuration, **D** Destruction, **I** Illusion, **M** Mysticism, **R** Restoration.
2. **Effect:** one letter, that no other effect of the school has. See the table below. It is the effect's own first letter where that is free. The same letter can mean something else in another school.
3. **Attribute or skill**, only for an effect that works on one: `[RFS1] Troll Strength` is Fortify **S**trength.
4. **Reach**, only if it isn't the obvious one. Without a letter, a spell that helps you is on yourself, and a spell for or against others is ranged. **T** is touch. **R** is a ranged spell that you would expect on yourself, like `[MDR2] Dispel Other`.
5. **Tier:** higher is stronger. No number means there is only one, or no room: letters and number are at most 4 characters.
6. **Symbols**, at most one of the first five:

| Symbol | Meaning |
| --- | --- |
| **!** | A negative effect that lasts more than 60 s, like a curse. For a poison: more than 100 s. |
| **&** | Two or more different effects. |
| **^** | Perfection, or nearly: 95% and up, often with a catch such as a short duration. |
| **?** | A gamble: you may get a lot or very little. |
| **~** | An uncommon spell in its family, without another effect. |
| **+** | An area of 20 feet or more. It always comes last and can join another symbol. |

| School | Letters |
| --- | --- |
| A Alteration | **A** Water Walking; **B** Burden; **C** Frost Shield (cold); **F** Feather; **G** Slowfall (glide); **H** Fire Shield (heat); **J** Jump; **K** Lock; **L** Levitate; **M** Swift Swim; **O** Open; **S** Shield; **W** Water Breathing; **Z** Lightning Shield (zap) |
| C Conjuration | **B** Bound armor; **C** Command Creature; **H** Command Humanoid; **S** Summon (all creatures); **T** Turn Undead; **W** Bound weapon |
| D Destruction | **A** Damage Attribute; **B** Disintegrate Armor; **C** Frost Damage (cold); **D** Damage Health; **E** Drain Fatigue; **F** Fire Damage; **G** Disintegrate Weapon; **H** Drain Health; **I** Weakness to Fire; **K** Drain Skill; **M** Damage Magicka; **N** Drain Magicka; **P** Poison; **R** Drain Attribute; **S** Shock Damage; **T** Damage Fatigue; **U** Weakness to Common Disease; **V** Weakness to Shock; **W** Weakness to Poison; **X** Weakness to Magicka; **Y** Weakness to Frost |
| I Illusion | **A** Sanctuary; **B** Blind; **C** Chameleon; **D** Demoralize Creature; **E** Calm Creature; **F** Frenzy Creature; **G** Frenzy Humanoid; **I** Invisibility; **K** Calm Humanoid; **L** Light; **M** Charm; **N** Night Eye; **P** Paralyze; **Q** Silence; **R** Rally Humanoid; **S** Sound; **Y** Rally Creature |
| M Mysticism | **A** Absorb Attribute; **C** Detect Creature; **D** Dispel; **E** Detect Enchantment; **F** Absorb Fatigue; **H** Absorb Health; **I** Almsivi Intervention; **K** Detect Key; **L** Recall; **M** Mark; **N** Absorb Magicka; **O** Soul Trap; **P** Demoralize Humanoid; **R** Reflect; **S** Spell Absorption; **T** Telekinesis; **U** Absorb Skill; **V** Divine Intervention |
| R Restoration | **A** Restore Attribute; **B** Cure Blight Disease; **C** Cure Common Disease; **D** Resist Common Disease; **E** Restore Fatigue; **F** Fortify Attribute; **G** Resist Blight Disease; **H** Resist Fire; **J** Restore Skill; **K** Fortify Skill; **L** Resist Paralysis; **M** Resist Magicka; **N** Fortify Magicka; **O** Resist Poison; **P** Cure Poison; **R** Restore Health; **S** Fortify Fatigue; **V** Fortify Health; **W** Resist Frost; **X** Resist Corprus; **Z** Resist Shock |

| Works on | Letters |
| --- | --- |
| Attributes | **S** Strength; **I** Intelligence; **W** Willpower; **A** Agility; **D** Speed; **E** Endurance; **P** Personality; **L** Luck; **X** several |
| Skills | **A** Alchemy; **L** Alteration; **H** Athletics; **C** Acrobatics; **B** Block; **J** Conjuration; **D** Destruction; **I** Illusion; **M** Mysticism; **E** Restoration; **U** Unarmored; **X** several, or another skill |

## Alteration (47)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [AA] Water Walking | Water Walking for 300 s | Self | 10 | 31 | 200 |
| [AB1&] Weary | Burden 200 for 10 s + Damage Fatigue 5 for 30 s | Target | 25 | 39 | 500 |
| [AB1] Burden | Burden 200 for 10 s | Target | 10 | 31 | 200 |
| [AB2&] Cruel Weary | Burden 300 for 10 s + Damage Fatigue 10 for 30 s | Target | 45 | 49 | 900 |
| [AB2] Great Burden of Sin | Burden 400 for 10 s, area 10 | Target | 70 | 61 | 1,400 |
| [AB2] Heavy Burden | Burden 300 for 10 s | Target | 25 | 39 | 500 |
| [AB3&] Dire Weary | Burden 400 for 10 s + Damage Fatigue 15 for 30 s | Target | 65 | 59 | 1,300 |
| [AB3+] Crushing Burden of Sin | Burden 500 for 15 s, area 25 | Target | 100 | 76 | 2,000 |
| [AB3] Crushing Burden | Burden 400 for 15 s | Target | 45 | 49 | 900 |
| [ABT1] Burden of Sin | Burden 300 for 10 s, area 10 | Touch | 40 | 46 | 800 |
| [ABT2] Heavy Burden Touch | Burden 400 for 10 s | Touch | 25 | 39 | 500 |
| [ABT3] Crushing Burden Touch | Burden 600 for 15 s | Touch | 45 | 49 | 900 |
| [AC1] Frost Barrier | Frost Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [AC2] Frost Shield | Frost Shield 40 for 60 s | Self | 30 | 41 | 600 |
| [AC3] Strong Frost Shield | Frost Shield 80 for 60 s | Self | 85 | 69 | 1,700 |
| [AC~] Cold Aura | Frost Shield 5 for 180 s | Self | 10 | 31 | 200 |
| [AF&] Ulms' Juicedaw's Feather | Feather 150 for 300 s + Jump 10 for 300 s | Self | 35 | 44 | 700 |
| [AF1] Feather | Feather 50 for 300 s | Self | 5 | 29 | 100 |
| [AF2] Strong Feather | Feather 200 for 300 s | Self | 35 | 44 | 700 |
| [AF3] Great Feather | Feather 300 for 300 s | Self | 50 | 51 | 1,000 |
| [AG] Slowfall | Slow Fall 5 for 300 s | Self | 10 | 31 | 200 |
| [AH1] Fire Barrier | Fire Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [AH2] Fire Shield | Fire Shield 40 for 60 s | Self | 30 | 41 | 600 |
| [AH3] Strong Fire Shield | Fire Shield 80 for 60 s | Self | 85 | 69 | 1,700 |
| [AJ] Tinur's Hoptoad | Jump 20 for 300 s | Self | 10 | 31 | 200 |
| [AKT] Fenrick's Doorjam | Lock 20 | Touch | 5 | 29 | 100 |
| [AL1] Levitate | Levitate 25 for 5 s | Self | 10 | 31 | 200 |
| [AL2] Strong Levitate | Levitate 50 for 5 s | Self | 20 | 36 | 400 |
| [AL3] Great Levitate | Levitate 100 for 5 s | Self | 40 | 46 | 800 |
| [AL~] Wild Levitate | Levitate 50 for 60 s | Self | 100 | 76 | 2,000 |
| [AM1] Buoyancy | Swift Swim 40 for 300 s | Self | 10 | 31 | 200 |
| [AM2&] Swimmer's Blessing | Swift Swim 80 for 300 s + Water Breathing for 300 s | Self | 15 | 34 | 300 |
| [AO2] Strong Open | Open 75 | Target | 45 | 49 | 900 |
| [AOT1] Ondusi's Open Door | Open 50 | Touch | 25 | 39 | 500 |
| [AOT?] Wild Open | Open 35-100 | Touch | 30 | 41 | 600 |
| [AS1] Shield | Shield 10 for 60 s | Self | 10 | 31 | 200 |
| [AS2] First Barrier | Shield 15 for 60 s | Self | 15 | 34 | 300 |
| [AS3] Second Barrier | Shield 20 for 60 s | Self | 20 | 36 | 400 |
| [AS4] Third Barrier | Shield 30 for 60 s | Self | 35 | 44 | 700 |
| [AS5] Fourth Barrier | Shield 40 for 60 s | Self | 50 | 51 | 1,000 |
| [AS6] Fifth Barrier | Shield 50 for 60 s | Self | 70 | 61 | 1,400 |
| [AS7] Sixth Barrier | Shield 60 for 60 s | Self | 100 | 76 | 2,000 |
| [AW1] Vivec's Kiss | Water Breathing for 60 s | Self | 5 | 29 | 100 |
| [AW2] Water Breathing | Water Breathing for 300 s | Self | 10 | 31 | 200 |
| [AZ1] Shock Barrier | Lightning Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [AZ2] Lightning Shield | Lightning Shield 40 for 60 s | Self | 30 | 41 | 600 |
| [AZ3] Strong Shock Shield | Lightning Shield 80 for 60 s | Self | 85 | 69 | 1,700 |

## Conjuration (35)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [CB] Bound Boots | Bound Boots for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Cuirass | Bound Cuirass for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Gauntlets | Bound Gloves for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Helm | Bound Helm for 60 s | Self | 6 | 29 | 120 |
| [CB] Bound Shield | Bound Shield for 60 s | Self | 6 | 29 | 120 |
| [CC] Command Creature | Command Creature 10 for 60 s | Target | 40 | 46 | 800 |
| [CH] Command Humanoid | Command Humanoid 10 for 60 s | Target | 120 | 86 | 2,400 |
| [CHT] Commanding Touch | Command Humanoid 10 for 30 s | Touch | 60 | 56 | 1,200 |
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
| [CT1] Holy Word | Turn Undead 85 for 10 s | Target | 10 | 31 | 200 |
| [CT4] Saintly Word | Turn Undead 85 for 60 s, area 10 | Target | 35 | 44 | 700 |
| [CTT1] Turn Undead | Turn Undead 85 for 10 s | Touch | 5 | 29 | 100 |
| [CTT2] Blessed Touch | Turn Undead 85 for 30 s | Touch | 10 | 31 | 200 |
| [CTT3] Holy Touch | Turn Undead 85 for 60 s | Touch | 15 | 34 | 300 |
| [CTT4] Saintly Touch | Turn Undead 85 for 60 s, area 10 | Touch | 25 | 39 | 500 |
| [CW] Bound Battle-Axe | Bound Battle Axe for 60 s | Self | 6 | 29 | 120 |
| [CW] Bound Dagger | Bound Dagger for 60 s | Self | 6 | 29 | 120 |
| [CW] Bound Longbow | Bound Longbow for 60 s | Self | 6 | 29 | 120 |
| [CW] Bound Longsword | Bound Longsword for 60 s | Self | 6 | 29 | 120 |
| [CW] Bound Mace | Bound Mace for 60 s | Self | 6 | 29 | 120 |
| [CW] Bound Spear | Bound Spear for 60 s | Self | 6 | 29 | 120 |

## Destruction (80)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [DAAT] Stumble | Damage Agility 5 | Touch | 5 | 29 | 100 |
| [DADT] Clench | Damage Speed 5 | Touch | 5 | 29 | 100 |
| [DAET] Emasculate | Damage Endurance 5 | Touch | 5 | 29 | 100 |
| [DAIT] Fuddle | Damage Intelligence 5 | Touch | 5 | 29 | 100 |
| [DALT] Hex | Damage Luck 5 | Touch | 5 | 29 | 100 |
| [DAPT] Evil Eye | Damage Personality 5 | Touch | 5 | 29 | 100 |
| [DAWT] Woe | Damage Willpower 5 | Touch | 5 | 29 | 100 |
| [DBT] Armor Eater | Disintegrate Armor 10-30 | Touch | 5 | 29 | 100 |
| [DC2] Greater Frostball | Frost Damage 2-40, area 10 + Frost Damage 1 for 3 s, area 10 | Target | 10 | 31 | 200 |
| [DC3+] Frost Storm | Frost Damage 1-10 for 10 s, area 35 + Frost Damage 1-3 for 3 s, area 35 | Target | 25 | 39 | 500 |
| [DC4+] God's Frost | Frost Damage 11-60 for 10 s, area 40 + Frost Damage 4-20 for 3 s, area 40 | Target | 135 | 94 | 2,700 |
| [DCT1] Frostbite | Frost Damage 15-30 + Frost Damage 1 for 3 s | Touch | 5 | 29 | 100 |
| [DD3] Daedric Bite | Damage Health 50 | Target | 30 | 41 | 600 |
| [DDT1] Spirit Knife | Damage Health 1-20 | Touch | 4 | 28 | 80 |
| [DDT2&] Black Hand | Damage Health 1 for 10 s + Poison 1-2 for 10 s | Touch | 10 | 31 | 200 |
| [DDT2] Heartbite | Damage Health 10-50 | Touch | 10 | 31 | 200 |
| [DE2] Sleep | Drain Fatigue 100 for 10 s | Target | 15 | 34 | 300 |
| [DE?] Wild Exhaustion | Drain Fatigue 50-300 for 10 s | Target | 25 | 39 | 500 |
| [DET1] Wearying Touch | Drain Fatigue 50 for 30 s | Touch | 10 | 31 | 200 |
| [DET3] Exhausting Touch | Drain Fatigue 200 for 10 s | Touch | 20 | 36 | 400 |
| [DET4] Ordeal of St. Olms | Drain Fatigue 300 for 10 s | Touch | 30 | 41 | 600 |
| [DF1] Cruel Firebloom | Fire Damage 14-20, area 10 + Fire Damage 1 for 5 s, area 10 | Target | 10 | 31 | 200 |
| [DF1] Fireball | Fire Damage 2-20, area 5 + Fire Damage 1 for 5 s, area 5 | Target | 5 | 29 | 100 |
| [DF2] Greater Fireball | Fire Damage 2-40, area 10 + Fire Damage 1-2 for 5 s, area 10 | Target | 10 | 31 | 200 |
| [DF3+] Fire Storm | Fire Damage 1-10 for 10 s, area 35 + Fire Damage 1-4 for 5 s, area 35 | Target | 25 | 39 | 500 |
| [DF4+] God's Fire | Fire Damage 11-60 for 10 s, area 40 + Fire Damage 4-24 for 5 s, area 40 | Target | 135 | 94 | 2,700 |
| [DFT1] Fire Bite | Fire Damage 15-30 + Fire Damage 1 for 5 s | Touch | 5 | 29 | 100 |
| [DGT] Weapon Eater | Disintegrate Weapon 6-25 | Touch | 5 | 29 | 100 |
| [DHT&] Drain Blood | Drain Health 10 for 30 s + Drain Magicka 20 for 30 s | Touch | 25 | 39 | 500 |
| [DI1] Weakness to Fire | Weakness To Fire 25% for 60 s | Target | 25 | 39 | 500 |
| [DI2] Dire Weakness to Fire | Weakness To Fire 50% for 60 s | Target | 35 | 44 | 700 |
| [DKA] Drain Alchemy | Drain Alchemy 25 for 60 s | Target | 20 | 36 | 400 |
| [DKB] Drain Block | Drain Block 25 for 60 s | Target | 20 | 36 | 400 |
| [DKD] Drain Destruction | Drain Destruction 25 for 60 s | Target | 20 | 36 | 400 |
| [DKE] Drain Restoration | Drain Restoration 25 for 60 s | Target | 20 | 36 | 400 |
| [DKH] Drain Athletics | Drain Athletics 25 for 60 s | Target | 20 | 36 | 400 |
| [DKJ] Drain Conjuration | Drain Conjuration 25 for 60 s | Target | 20 | 36 | 400 |
| [DKL] Drain Alteration | Drain Alteration 25 for 60 s | Target | 20 | 36 | 400 |
| [DKM] Drain Mysticism | Drain Mysticism 25 for 60 s | Target | 20 | 36 | 400 |
| [DKU] Drain Unarmored | Drain Unarmored 25 for 60 s | Target | 20 | 36 | 400 |
| [DKX] Scourge Blade | Drain Long Blade 25 for 60 s + Drain Short Blade 25 for 60 s | Target | 35 | 44 | 700 |
| [DMT] Soulpinch | Damage Magicka 20 | Touch | 15 | 34 | 300 |
| [DN1] Gash Spirit | Drain Magicka 20 for 30 s | Target | 25 | 39 | 500 |
| [DN?] Wild Flay Spirit | Drain Magicka 20-60 for 30 s | Target | 30 | 41 | 600 |
| [DNT1] Gash Spirit | Drain Magicka 20 for 30 s | Touch | 20 | 36 | 400 |
| [DNT2] Flay Spirit | Drain Magicka 40 for 60 s | Touch | 40 | 46 | 800 |
| [DNT3] Magicka Leech | Drain Magicka 60 for 60 s | Touch | 60 | 56 | 1,200 |
| [DP1] Poison | Poison 1 for 30 s, area 5 | Target | 10 | 31 | 200 |
| [DP3!+] Poisonbloom | Poison 1 for 120 s, area 20 | Target | 45 | 49 | 900 |
| [DP3] Viperbolt | Poison 2 for 60 s, area 5 | Target | 50 | 51 | 1,000 |
| [DP4!+] Toxic Cloud | Poison 2 for 180 s, area 35 | Target | 65 | 59 | 1,300 |
| [DPT1] Poisonous Touch | Poison 1 for 60 s | Touch | 10 | 31 | 200 |
| [DPT3!] Deadly Poison | Poison 2 for 120 s | Touch | 50 | 51 | 1,000 |
| [DPT5!] Potent Poison | Poison 3 for 300 s | Touch | 75 | 64 | 1,500 |
| [DRAT] Clumsy Touch | Drain Agility 20 for 60 s | Touch | 20 | 36 | 400 |
| [DRD] Torpor | Drain Speed 20 for 60 s | Target | 25 | 39 | 500 |
| [DRE] Enervate | Drain Endurance 20 for 60 s | Target | 25 | 39 | 500 |
| [DRI?] Wild Distraction | Drain Intelligence 5-40 for 60 s | Target | 25 | 39 | 500 |
| [DRI] Distraction | Drain Intelligence 20 for 60 s | Target | 25 | 39 | 500 |
| [DRIT] Distracting Touch | Drain Intelligence 20 for 60 s | Touch | 20 | 36 | 400 |
| [DRP] Spite | Drain Personality 20 for 60 s | Target | 25 | 39 | 500 |
| [DRST] Strength Leech | Drain Strength 30 for 60 s | Touch | 30 | 41 | 600 |
| [DRW1] Temptation | Drain Willpower 20 for 60 s | Target | 25 | 39 | 500 |
| [DRW2] Blood Despair | Drain Willpower 30 for 60 s | Target | 40 | 46 | 800 |
| [DS2] Spark | Shock Damage 2-20, area 5 | Target | 5 | 29 | 100 |
| [DS3] Shockball | Shock Damage 2-40, area 15 | Target | 10 | 31 | 200 |
| [DS4] Greater Shockball | Shock Damage 2-60, area 15 | Target | 15 | 34 | 300 |
| [DS5+] Lightning Storm | Shock Damage 2-10 for 10 s, area 35 | Target | 30 | 41 | 600 |
| [DS5] Lightning Bolt | Shock Damage 10-50 for 2 s, area 15 | Target | 30 | 41 | 600 |
| [DS6+] Shockbloom | Shock Damage 1-25 for 5 s, area 20 | Target | 35 | 44 | 700 |
| [DST1] Shock | Shock Damage 1-15 | Touch | 3 | 28 | 60 |
| [DST2&] Stormhand | Damage Health 5-12 + Shock Damage 5-12 | Touch | 5 | 29 | 100 |
| [DTT1] Fleabite | Damage Fatigue 50 | Touch | 10 | 31 | 200 |
| [DTT2] Doze | Damage Fatigue 100 | Touch | 20 | 36 | 400 |
| [DTT3] Hornhand | Damage Fatigue 150 | Touch | 30 | 41 | 600 |
| [DU!] Weakness to Disease | Weakness To Common Disease 90% for 300 s | Target | 2 | 27 | 40 |
| [DV] Dire Weakness to Shock | Weakness To Shock 50% for 60 s | Target | 35 | 44 | 700 |
| [DW] Dire Weakness to Poison | Weakness To Poison 200% for 60 s | Target | 20 | 36 | 400 |
| [DX] Dire Weakness to Magicka | Weakness To Magicka 50% for 60 s | Target | 35 | 44 | 700 |
| [DY] Dire Weakness to Frost | Weakness To Frost 50% for 60 s | Target | 35 | 44 | 700 |

## Illusion (42)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [IA1] Sotha's Grace | Sanctuary 1-20 for 60 s | Self | 10 | 31 | 200 |
| [IA2] Sanctuary | Sanctuary 20 for 60 s | Self | 25 | 39 | 500 |
| [IA?] Father's Hand | Sanctuary 5-40 for 30 s | Self | 20 | 36 | 400 |
| [IB1] Crying Eye | Blind 20% for 30 s | Target | 5 | 29 | 100 |
| [IBT2] Alad's Caliginy | Blind 50% for 30 s | Touch | 25 | 39 | 500 |
| [IBT?] Erelvam's Wild Sty | Blind 20-60% for 30 s | Touch | 15 | 34 | 300 |
| [IC&] Shadow Weave | Chameleon 20% for 60 s + Sanctuary 20 for 60 s | Self | 35 | 44 | 700 |
| [IC1] Chameleon | Chameleon 10% for 30 s | Self | 10 | 31 | 200 |
| [IC2] Shadow Form | Chameleon 6-15% for 40 s | Self | 15 | 34 | 300 |
| [IC3] Shadowmask | Chameleon 40-70% for 60 s | Self | 90 | 71 | 1,800 |
| [IC?] Golanar's Eye-Maze | Chameleon 10-40% for 40 s | Self | 20 | 36 | 400 |
| [ID] Demoralize Creature | Demoralize Creature 85 for 10 s | Target | 20 | 36 | 400 |
| [ID~] Demoralize Beast | Demoralize Creature 85 for 10 s, area 10 | Target | 30 | 41 | 600 |
| [IE] Calm Creature | Calm Creature 30 for 10 s | Target | 23 | 38 | 460 |
| [IF] Frenzy Creature | Frenzy Creature 55 for 10 s | Target | 10 | 31 | 200 |
| [IFT] Frenzy Beast | Frenzy Creature 55 for 10 s | Touch | 5 | 29 | 100 |
| [IGT] Frenzying Touch | Frenzy Humanoid 55 for 10 s | Touch | 15 | 34 | 300 |
| [II&] Hide | Invisibility for 30 s + Chameleon 10% for 60 s | Self | 80 | 66 | 1,600 |
| [II1] Brevusa's Averted Eyes | Invisibility for 10 s | Self | 20 | 36 | 400 |
| [II2] Invisibility | Invisibility for 30 s | Self | 60 | 56 | 1,200 |
| [II3] Concealment | Invisibility for 90 s | Self | 120 | 86 | 2,400 |
| [IK] Calm Humanoid | Calm Humanoid 30 for 10 s | Target | 23 | 38 | 460 |
| [IKT] Calming Touch | Calm Humanoid 30 for 10 s | Touch | 15 | 34 | 300 |
| [IL] Light | Light 20 for 300 s | Self | 5 | 29 | 100 |
| [IM1] Charm Mortal | Charm 10 for 5 s | Target | 20 | 36 | 400 |
| [IMT2] Charming Touch | Charm 20 for 5 s | Touch | 30 | 41 | 600 |
| [IN] Night-Eye | Night Eye 20 for 300 s | Self | 10 | 31 | 200 |
| [IP2] Medusa's Gaze | Paralyze for 15 s | Target | 75 | 64 | 1,500 |
| [IPT1] Paralysis | Paralyze for 5 s | Touch | 25 | 39 | 500 |
| [IQ1] Silence | Silence for 10 s | Target | 25 | 39 | 500 |
| [IQ2] Far Silence | Silence for 20 s | Target | 50 | 51 | 1,000 |
| [IR&] Rally Humanoid | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 200 |
| [IRT&] Rallying Touch | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Touch | 5 | 29 | 100 |
| [IS1+] Earwig | Sound 5-15% for 30 s, area 20 + Sound 20% for 5 s, area 20 | Target | 10 | 31 | 200 |
| [IS1] Noise | Sound 5-15% for 30 s, area 10 + Sound 20% for 5 s, area 10 | Target | 5 | 29 | 100 |
| [IS2+] Cruel Earwig | Sound 10-30% for 30 s, area 20 + Sound 40% for 5 s, area 20 | Target | 25 | 39 | 500 |
| [IS2] Cruel Noise | Sound 10-30% for 30 s, area 10 + Sound 40% for 5 s, area 10 | Target | 20 | 36 | 400 |
| [IS3+] Dire Earwig | Sound 20-60% for 30 s, area 30 + Sound 80% for 5 s, area 30 | Target | 40 | 46 | 800 |
| [IS3] Dire Noise | Sound 20-60% for 30 s, area 15 + Sound 80% for 5 s, area 15 | Target | 30 | 41 | 600 |
| [IS?+] Wild Earwig | Sound 5-60% for 30 s, area 20 + Sound 20-80% for 5 s, area 20 | Target | 30 | 41 | 600 |
| [IY&] Rally Beast | Rally Creature 85 for 30 s, area 10 + Restore Fatigue 5 for 30 s, area 10 | Target | 15 | 34 | 300 |
| [IY&] Rally Creature | Rally Creature 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 200 |

## Mysticism (44)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [MAAT] Absorb Agility | Absorb Agility 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAD] Absorb Speed | Absorb Speed 20 for 60 s | Target | 45 | 49 | 900 |
| [MADT] Absorb Speed | Absorb Speed 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAET] Absorb Endurance | Absorb Endurance 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAIT] Absorb Intelligence | Absorb Intelligence 20 for 60 s | Touch | 35 | 44 | 700 |
| [MALT] Absorb Luck | Absorb Luck 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAP] Absorb Personality | Absorb Personality 20 for 60 s | Target | 45 | 49 | 900 |
| [MAPT] Absorb Personality | Absorb Personality 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAS] Absorb Strength | Absorb Strength 20 for 60 s | Target | 45 | 49 | 900 |
| [MAST] Absorb Strength | Absorb Strength 20 for 60 s | Touch | 35 | 44 | 700 |
| [MAW] Crimson Despair | Absorb Willpower 30 for 60 s | Target | 65 | 59 | 1,300 |
| [MAWT] Absorb Willpower | Absorb Willpower 20 for 60 s | Touch | 35 | 44 | 700 |
| [MC] Detect Creature | Detect Animal 150 for 5 s | Self | 20 | 36 | 400 |
| [MD1] Almalexia's Grace | Dispel 50% | Self | 5 | 29 | 100 |
| [MD2] Dispel | Dispel 100% | Self | 10 | 31 | 200 |
| [MDR1] Purge Magic | Dispel 50% | Target | 5 | 29 | 100 |
| [ME] Detect Enchantment | Detect Enchantment 150 for 5 s | Self | 5 | 29 | 100 |
| [MF] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Target | 65 | 59 | 1,300 |
| [MFT&] Energy Leech | Absorb Fatigue 5-10 for 30 s + Absorb Magicka 1 for 30 s | Touch | 45 | 49 | 900 |
| [MFT] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Touch | 45 | 49 | 900 |
| [MHT1] Righteousness | Absorb Health 10 | Touch | 10 | 31 | 200 |
| [MHT2] Absorb Health | Absorb Health 5-52 | Touch | 35 | 44 | 700 |
| [MI] Almsivi Intervention | Almsivi Intervention | Self | 10 | 31 | 200 |
| [MK1] Tevral's Hawkshaw | Detect Key 50 for 5 s | Self | 5 | 29 | 100 |
| [MK2] Detect Key | Detect Key 150 for 5 s | Self | 10 | 31 | 200 |
| [ML] Recall | Recall | Self | 20 | 36 | 400 |
| [MM] Mark | Mark | Self | 20 | 36 | 400 |
| [MOT] Soul Trap | Soul Trap for 60 s | Touch | 5 | 29 | 100 |
| [MP] Demoralize Humanoid | Demoralize Humanoid 85 for 10 s | Target | 20 | 36 | 400 |
| [MPT] Demoralizing Touch | Demoralize Humanoid 85 for 10 s | Touch | 15 | 34 | 300 |
| [MR1] Sotha's Mirror | Reflect 10% for 30 s | Self | 25 | 39 | 500 |
| [MR2] Reflect | Reflect 10-20% for 30 s | Self | 40 | 46 | 800 |
| [MR3] Strong Reflect | Reflect 20-30% for 30 s | Self | 65 | 59 | 1,300 |
| [MR4] Shalidor's Mirror | Reflect 30% for 30 s | Self | 85 | 69 | 1,700 |
| [MR5] Llivam's Reversal | Reflect 40% for 30 s | Self | 125 | 89 | 2,500 |
| [MR?] Wild Reflect | Reflect 10-50% for 30 s | Self | 75 | 64 | 1,500 |
| [MS1] Spell Absorption | Spell Absorption 10% for 30 s | Self | 25 | 39 | 500 |
| [MS2] Vivec's Feast | Spell Absorption 15% for 30 s | Self | 35 | 44 | 700 |
| [MS3] Weak Spelldrinker | Spell Absorption 20% for 30 s | Self | 45 | 49 | 900 |
| [MS4] Strong Spelldrinker | Spell Absorption 20-30% for 30 s | Self | 65 | 59 | 1,300 |
| [MS5] Tranasa's Spelltrap | Spell Absorption 40% for 30 s | Self | 125 | 89 | 2,500 |
| [MS?] Wild Spelldrinker | Spell Absorption 10-50% for 30 s | Self | 75 | 64 | 1,500 |
| [MT] Telekinesis | Telekinesis 25 for 5 s | Self | 5 | 29 | 100 |
| [MV] Divine Intervention | Divine Intervention | Self | 10 | 31 | 200 |

## Restoration (111)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [RAA] Restore Agility | Restore Agility 50 | Self | 5 | 29 | 100 |
| [RAD] Restore Speed | Restore Speed 50 | Self | 5 | 29 | 100 |
| [RAE] Restore Endurance | Restore Endurance 50 | Self | 5 | 29 | 100 |
| [RAI] Restore Intelligence | Restore Intelligence 50 | Self | 5 | 29 | 100 |
| [RAL] Restore Luck | Restore Luck 50 | Self | 5 | 29 | 100 |
| [RAP] Restore Personality | Restore Personality 50 | Self | 5 | 29 | 100 |
| [RAS] Restore Strength | Restore Strength 50 | Self | 5 | 29 | 100 |
| [RAW] Restore Willpower | Restore Willpower 50 | Self | 5 | 29 | 100 |
| [RB1] Cure Blight Disease | Cure Blight Disease | Self | 50 | 51 | 1,000 |
| [RB2&] Vivec's Tears | Cure Blight Disease + Resist Blight Disease 50% for 600 s | Self | 60 | 56 | 1,200 |
| [RC1] Cure Common Disease | Cure Common Disease | Self | 10 | 31 | 200 |
| [RC2&] Rilm's Cure | Cure Common Disease + Resist Common Disease 50% for 600 s | Self | 15 | 34 | 300 |
| [RCR2] Cure Disease Victim | Cure Common Disease | Target | 15 | 34 | 300 |
| [RCT1] Cure Disease on Other | Cure Common Disease | Touch | 10 | 31 | 200 |
| [RCT3&] Rilm's Gift | Cure Common Disease + Cure Blight Disease | Touch | 60 | 56 | 1,200 |
| [RD1] Resist Common Disease | Resist Common Disease 50% for 600 s | Self | 5 | 29 | 100 |
| [RD2] Seryn's Blessing | Resist Common Disease 70% for 600 s | Self | 15 | 34 | 300 |
| [RD3^] Great Resist Disease | Resist Common Disease 95% for 600 s | Self | 25 | 39 | 500 |
| [RD?] Variable Resist Disease | Resist Common Disease 50-85% for 600 s | Self | 10 | 31 | 200 |
| [RE1] Rest of St. Merris | Restore Fatigue 100 | Self | 5 | 29 | 100 |
| [RE2] Stamina | Restore Fatigue 400 | Self | 15 | 34 | 300 |
| [RFA] Nimbleness | Fortify Agility 10 for 300 s | Self | 25 | 39 | 500 |
| [RFD1] Quicksilver | Fortify Speed 40 for 300 s | Self | 25 | 39 | 500 |
| [RFD2] Feet of Notorgo | Fortify Speed 80 for 300 s | Self | 50 | 51 | 1,000 |
| [RFE] Fortitude | Fortify Endurance 10 for 300 s | Self | 25 | 39 | 500 |
| [RFI] Wisdom | Fortify Intelligence 10 for 300 s | Self | 25 | 39 | 500 |
| [RFL1] Turn of the Wheel | Fortify Luck 5-20 for 60 s | Self | 20 | 36 | 400 |
| [RFL2] Jack of Trades | Fortify Luck 10 for 300 s | Self | 25 | 39 | 500 |
| [RFP1] Charisma | Fortify Personality 10 for 300 s | Self | 25 | 39 | 500 |
| [RFP2] Zenithar's Gospel | Fortify Personality 20 for 300 s | Self | 50 | 51 | 1,000 |
| [RFS1] Troll Strength | Fortify Strength 10 for 300 s | Self | 25 | 39 | 500 |
| [RFS2] Orc Strength | Fortify Strength 20 for 300 s | Self | 50 | 51 | 1,000 |
| [RFW2] Iron Will | Fortify Willpower 10 for 300 s | Self | 25 | 39 | 500 |
| [RFW3] Daedric Willpower | Fortify Willpower 20 for 300 s | Self | 50 | 51 | 1,000 |
| [RFX1] Divine Aid | Fortify Willpower 5 for 300 s + Fortify Luck 5 for 300 s | Self | 10 | 31 | 200 |
| [RG1] Vivec's Mercy | Resist Blight Disease 70% for 600 s | Self | 25 | 39 | 500 |
| [RG2^] Shield of the Armiger | Resist Blight Disease 95% for 600 s | Self | 40 | 46 | 800 |
| [RG?] Poet's Whim | Resist Blight Disease 50-85% for 600 s | Self | 15 | 34 | 300 |
| [RH1] Resist Fire | Resist Fire 20% for 300 s | Self | 20 | 36 | 400 |
| [RH2] Strong Resist Fire | Resist Fire 50% for 300 s | Self | 60 | 56 | 1,200 |
| [RH3] Great Resist Fire | Resist Fire 75% for 300 s | Self | 110 | 81 | 2,200 |
| [RH?] Variable Resist Fire | Resist Fire 25-50% for 30 s | Self | 20 | 36 | 400 |
| [RH^] Flameguard | Resist Fire 95% for 30 s | Self | 75 | 64 | 1,500 |
| [RKA1] Fortify Alchemy | Fortify Alchemy 5 for 300 s | Self | 20 | 36 | 400 |
| [RKA2] Sublime Wisdom | Fortify Alchemy 10 for 300 s | Self | 40 | 46 | 800 |
| [RKA3] Sublime Wisdom | Fortify Alchemy 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RKD] Red Wisdom | Fortify Destruction 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RKD~] Assured Red Wisdom | Fortify Destruction 5 for 600 s | Self | 25 | 39 | 500 |
| [RKE1] Fortify Restoration | Fortify Restoration 5 for 300 s | Self | 20 | 36 | 400 |
| [RKE2] Green Wisdom | Fortify Restoration 10 for 300 s | Self | 40 | 46 | 800 |
| [RKE3] Green Wisdom | Fortify Restoration 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RKI1] Fortify Illusion | Fortify Illusion 5 for 300 s | Self | 20 | 36 | 400 |
| [RKI2] Silver Wisdom | Fortify Illusion 10 for 300 s | Self | 40 | 46 | 800 |
| [RKI3] Silver Wisdom | Fortify Illusion 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RKJ] Transcendant Wisdom | Fortify Conjuration 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RKL1] Fortify Alteration | Fortify Alteration 5 for 300 s | Self | 20 | 36 | 400 |
| [RKL2] Golden Wisdom | Fortify Alteration 10 for 300 s | Self | 40 | 46 | 800 |
| [RKL3] Golden Wisdom | Fortify Alteration 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RKM1] Fortify Mysticism | Fortify Mysticism 5 for 300 s | Self | 20 | 36 | 400 |
| [RKM2] Unseen Wisdom | Fortify Mysticism 10 for 300 s | Self | 40 | 46 | 800 |
| [RKM3] Unseen Wisdom | Fortify Mysticism 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RKM~] Assured Unseen Wisdom | Fortify Mysticism 5 for 600 s | Self | 25 | 39 | 500 |
| [RKU1] Fortify Unarmored | Fortify Unarmored 5 for 300 s | Self | 20 | 36 | 400 |
| [RKU2] Fluid Evasion | Fortify Unarmored 10 for 300 s | Self | 40 | 46 | 800 |
| [RKU3] Fluid Evasion | Fortify Unarmored 20 for 300 s | Self | 80 | 66 | 1,600 |
| [RL1] Free Action | Resist Paralysis 50% for 60 s | Self | 15 | 34 | 300 |
| [RL2^] Resist Paralysis | Resist Paralysis 95% for 60 s | Self | 35 | 44 | 700 |
| [RM1] Resist Magicka | Resist Magicka 10% for 300 s | Self | 5 | 29 | 100 |
| [RM2] Strong Resist Magicka | Resist Magicka 20% for 300 s | Self | 15 | 34 | 300 |
| [RM3] Great Resist Magicka | Resist Magicka 30% for 300 s | Self | 25 | 39 | 500 |
| [RM4] Magickguard | Resist Magicka 50% for 300 s | Self | 45 | 49 | 900 |
| [RM?] Variable Resist Magicka | Resist Magicka 10-85% for 20 s | Self | 10 | 31 | 200 |
| [RN] Powerwell | Fortify Magicka 50 for 300 s | Self | 25 | 39 | 500 |
| [RO1] Resist Poison | Resist Poison 50% for 600 s | Self | 5 | 29 | 100 |
| [RO2] Strong Resist Poison | Resist Poison 70% for 600 s | Self | 10 | 31 | 200 |
| [RO3] Greater Resist Poison | Resist Poison 90% for 600 s | Self | 20 | 36 | 400 |
| [RO4^] Poisonguard | Resist Poison 95% for 600 s | Self | 25 | 39 | 500 |
| [RO?] Variable Resist Poison | Resist Poison 25-95% for 30 s | Self | 10 | 31 | 200 |
| [RP1] Cure Poison | Cure Poison | Self | 5 | 29 | 100 |
| [RP2&] Balyna's Antidote | Cure Poison + Resist Poison 50% for 60 s | Self | 10 | 31 | 200 |
| [RP3&] Panacea | Cure Poison + Cure Common Disease + Cure Blight Disease | Self | 70 | 61 | 1,400 |
| [RPT1] Seryn's Gift | Cure Poison | Touch | 3 | 28 | 60 |
| [RR1] Balyna's Effective Balm | Restore Health 8-22 | Self | 3 | 28 | 60 |
| [RR1] Balyna's Perfect Balm | Restore Health 5-30 | Self | 4 | 28 | 80 |
| [RR1] Balyna's Soothing Balm | Restore Health 5-12 | Self | 2 | 27 | 40 |
| [RR1] Mother's Kiss | Restore Health 15-20 | Self | 4 | 28 | 80 |
| [RR1] Veloth's Benison | Restore Health 15 | Self | 3 | 28 | 60 |
| [RR1] Veloth's Grace | Restore Health 20 | Self | 5 | 29 | 100 |
| [RR2] Hearth Heal | Restore Health 30-80 | Self | 13 | 33 | 260 |
| [RR3] Regenerate | Restore Health 1 for 300 s | Self | 40 | 46 | 800 |
| [RR4] Rapid Regenerate | Restore Health 3 for 300 s | Self | 85 | 69 | 1,700 |
| [RRT1] Heal Companion | Restore Health 9-15 | Touch | 3 | 28 | 60 |
| [RS1] Vigor | Fortify Fatigue 200 for 300 s | Self | 10 | 31 | 200 |
| [RS2] Enrichment | Fortify Fatigue 300 for 300 s | Self | 15 | 34 | 300 |
| [RS3] Daedric Fatigue | Fortify Fatigue 500 for 300 s | Self | 30 | 41 | 600 |
| [RV1] Vitality | Fortify Health 25 for 300 s | Self | 15 | 34 | 300 |
| [RV2] Blood Gift | Fortify Health 50 for 300 s | Self | 40 | 46 | 800 |
| [RV3] Daedric Health | Fortify Health 100 for 300 s | Self | 90 | 71 | 1,800 |
| [RW1] Resist Frost | Resist Frost 20% for 300 s | Self | 20 | 36 | 400 |
| [RW2] Strong Resist Frost | Resist Frost 50% for 300 s | Self | 60 | 56 | 1,200 |
| [RW3] Great Resist Frost | Resist Frost 75% for 300 s | Self | 110 | 81 | 2,200 |
| [RW?] Variable Resist Frost | Resist Frost 25-50% for 30 s | Self | 20 | 36 | 400 |
| [RW^] Frostguard | Resist Frost 95% for 30 s | Self | 75 | 64 | 1,500 |
| [RX1] Strong Resist Corprus | Resist Corprus 45% for 600 s | Self | 50 | 51 | 1,000 |
| [RX2] Great Resist Corprus | Resist Corprus 75% for 600 s | Self | 75 | 64 | 1,500 |
| [RX?] Variable Resist Corprus | Resist Corprus 35-70% for 60 s | Self | 39 | 46 | 780 |
| [RZ1] Resist Shock | Resist Shock 20% for 300 s | Self | 20 | 36 | 400 |
| [RZ2] Strong Resist Shock | Resist Shock 50% for 300 s | Self | 60 | 56 | 1,200 |
| [RZ3] Great Resist Shock | Resist Shock 75% for 300 s | Self | 110 | 81 | 2,200 |
| [RZ?] Variable Resist Shock | Resist Shock 25-50% for 30 s | Self | 20 | 36 | 400 |
| [RZ^] Shockguard | Resist Shock 95% for 30 s | Self | 75 | 64 | 1,500 |
