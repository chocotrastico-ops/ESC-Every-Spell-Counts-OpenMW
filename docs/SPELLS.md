# The spells for sale

All 452 spells you can buy, with ESC's values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md).

- **Skill** is the skill at which the spell works 80% of the time, with Willpower 40, Luck 40 and full fatigue.
- **Gold** is the base price. Haggling changes it.

## How to read a name

`[DF1] Minor Flamebolt` is **D**estruction, **F**ire, tier **1**. `[RCT3&] Rilm's Gift` is **R**estoration, **C**ure Common Disease, **T**ouch, tier **3**, and it does something more. Scrolls use the same letters. The tag only tells you the spell's main effect.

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
| D Destruction | **A** Damage Attribute; **B** Disintegrate Armor; **C** Frost Damage (cold); **D** Damage Health; **E** Drain Fatigue; **F** Fire Damage; **G** Disintegrate Weapon; **H** Drain Health; **I** Weakness to Fire; **K** Drain Skill; **L** Weakness to Blight Disease; **M** Damage Magicka; **N** Drain Magicka; **O** Weakness to Corprus; **P** Poison; **R** Drain Attribute; **S** Shock Damage; **T** Damage Fatigue; **U** Weakness to Common Disease; **V** Weakness to Shock; **W** Weakness to Poison; **X** Weakness to Magicka; **Y** Weakness to Frost |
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
| [AB1&] Weary | Burden 200 for 10 s + Damage Fatigue 5 for 30 s | Target | 5 | 29 | 100 |
| [AB1] Burden | Burden 200 for 10 s | Target | 2 | 27 | 40 |
| [AB2&] Cruel Weary | Burden 300 for 10 s + Damage Fatigue 10 for 30 s | Target | 15 | 34 | 300 |
| [AB2] Great Burden of Sin | Burden 400 for 10 s, area 10 | Target | 25 | 39 | 500 |
| [AB2] Heavy Burden | Burden 300 for 10 s | Target | 10 | 31 | 200 |
| [AB3&] Dire Weary | Burden 400 for 10 s + Damage Fatigue 15 for 30 s | Target | 25 | 39 | 500 |
| [AB3+] Crushing Burden of Sin | Burden 500 for 15 s, area 25 | Target | 45 | 49 | 900 |
| [AB3] Crushing Burden | Burden 400 for 15 s | Target | 15 | 34 | 300 |
| [ABT1] Burden of Sin | Burden 300 for 10 s, area 10 | Touch | 15 | 34 | 300 |
| [ABT2] Heavy Burden Touch | Burden 400 for 10 s | Touch | 10 | 31 | 200 |
| [ABT3] Crushing Burden Touch | Burden 600 for 15 s | Touch | 20 | 36 | 400 |
| [AC1] Frost Barrier | Frost Shield 10 for 60 s | Self | 3 | 28 | 60 |
| [AC2] Frost Shield | Frost Shield 20 for 60 s | Self | 10 | 31 | 200 |
| [AC3] Strong Frost Shield | Frost Shield 30 for 60 s | Self | 20 | 36 | 400 |
| [AC~] Cold Aura | Frost Shield 10 for 180 s | Self | 10 | 31 | 200 |
| [AF&] Ulms' Juicedaw's Feather | Feather 150 for 300 s + Jump 10 for 300 s | Self | 35 | 44 | 700 |
| [AF1] Feather | Feather 50 for 300 s | Self | 5 | 29 | 100 |
| [AF2] Strong Feather | Feather 200 for 300 s | Self | 35 | 44 | 700 |
| [AF3] Great Feather | Feather 300 for 300 s | Self | 50 | 51 | 1,000 |
| [AG] Slowfall | Slow Fall 5 for 300 s | Self | 10 | 31 | 200 |
| [AH1] Fire Barrier | Fire Shield 10 for 60 s | Self | 3 | 28 | 60 |
| [AH2] Fire Shield | Fire Shield 20 for 60 s | Self | 10 | 31 | 200 |
| [AH3] Strong Fire Shield | Fire Shield 30 for 60 s | Self | 20 | 36 | 400 |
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
| [AS1] Shield | Shield 5 for 60 s | Self | 2 | 27 | 40 |
| [AS2] First Barrier | Shield 10 for 60 s | Self | 5 | 29 | 100 |
| [AS3] Second Barrier | Shield 20 for 60 s | Self | 10 | 31 | 200 |
| [AS4] Third Barrier | Shield 30 for 60 s | Self | 15 | 34 | 300 |
| [AS5] Fourth Barrier | Shield 40 for 60 s | Self | 20 | 36 | 400 |
| [AS6] Fifth Barrier | Shield 50 for 60 s | Self | 25 | 39 | 500 |
| [AS7] Sixth Barrier | Shield 60 for 60 s | Self | 30 | 41 | 600 |
| [AW1] Vivec's Kiss | Water Breathing for 60 s | Self | 5 | 29 | 100 |
| [AW2] Water Breathing | Water Breathing for 300 s | Self | 10 | 31 | 200 |
| [AZ1] Shock Barrier | Lightning Shield 10 for 60 s | Self | 3 | 28 | 60 |
| [AZ2] Lightning Shield | Lightning Shield 20 for 60 s | Self | 10 | 31 | 200 |
| [AZ3] Strong Shock Shield | Lightning Shield 30 for 60 s | Self | 20 | 36 | 400 |

## Conjuration (35)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [CB] Bound Boots | Bound Boots for 60 s | Self | 5 | 29 | 100 |
| [CB] Bound Cuirass | Bound Cuirass for 60 s | Self | 5 | 29 | 100 |
| [CB] Bound Gauntlets | Bound Gloves for 60 s | Self | 5 | 29 | 100 |
| [CB] Bound Helm | Bound Helm for 60 s | Self | 5 | 29 | 100 |
| [CB] Bound Shield | Bound Shield for 60 s | Self | 5 | 29 | 100 |
| [CC] Command Creature | Command Creature 10 for 60 s | Target | 40 | 46 | 800 |
| [CH] Command Humanoid | Command Humanoid 10 for 60 s | Target | 120 | 86 | 2,400 |
| [CHT] Commanding Touch | Command Humanoid 10 for 30 s | Touch | 60 | 56 | 1,200 |
| [CS] Summon Ancestral Ghost | Summon Ghost for 60 s | Self | 20 | 36 | 400 |
| [CS] Summon Bonelord | Summon Bonelord for 60 s | Self | 65 | 59 | 1,300 |
| [CS] Summon Clannfear | Summon Clannfear for 60 s | Self | 55 | 54 | 1,100 |
| [CS] Summon Daedroth | Summon Daedroth for 60 s | Self | 85 | 69 | 1,700 |
| [CS] Summon Dremora | Summon Dremora for 60 s | Self | 70 | 61 | 1,400 |
| [CS] Summon Flame Atronach | Summon Flame Atronach for 60 s | Self | 55 | 54 | 1,100 |
| [CS] Summon Frost Atronach | Summon Frost Atronach for 60 s | Self | 70 | 61 | 1,400 |
| [CS] Summon Golden Saint | Summon Golden Saint for 60 s | Self | 145 | 99 | 2,900 |
| [CS] Summon Greater Bonewalker | Summon Greater Bonewalker for 60 s | Self | 40 | 46 | 800 |
| [CS] Summon Hunger | Summon Hunger for 60 s | Self | 75 | 64 | 1,500 |
| [CS] Summon Least Bonewalker | Summon Least Bonewalker for 60 s | Self | 30 | 41 | 600 |
| [CS] Summon Scamp | Summon Scamp for 60 s | Self | 30 | 41 | 600 |
| [CS] Summon Skeletal Minion | Summon Skeleton for 60 s | Self | 30 | 41 | 600 |
| [CS] Summon Storm Atronach | Summon Storm Atronach for 60 s | Self | 95 | 74 | 1,900 |
| [CS] Summon Winged Twilight | Summon Twilight for 60 s | Self | 135 | 94 | 2,700 |
| [CT1] Holy Word | Turn Undead 85 for 10 s | Target | 10 | 31 | 200 |
| [CT4] Saintly Word | Turn Undead 85 for 60 s, area 10 | Target | 35 | 44 | 700 |
| [CTT1] Turn Undead | Turn Undead 85 for 10 s | Touch | 5 | 29 | 100 |
| [CTT2] Blessed Touch | Turn Undead 85 for 30 s | Touch | 10 | 31 | 200 |
| [CTT3] Holy Touch | Turn Undead 85 for 60 s | Touch | 15 | 34 | 300 |
| [CTT4] Saintly Touch | Turn Undead 85 for 60 s, area 10 | Touch | 25 | 39 | 500 |
| [CW] Bound Battle-Axe | Bound Battle Axe for 60 s | Self | 5 | 29 | 100 |
| [CW] Bound Dagger | Bound Dagger for 60 s | Self | 5 | 29 | 100 |
| [CW] Bound Longbow | Bound Longbow for 60 s | Self | 5 | 29 | 100 |
| [CW] Bound Longsword | Bound Longsword for 60 s | Self | 5 | 29 | 100 |
| [CW] Bound Mace | Bound Mace for 60 s | Self | 5 | 29 | 100 |
| [CW] Bound Spear | Bound Spear for 60 s | Self | 5 | 29 | 100 |

## Destruction (161)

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
| [DC1] Minor Frost Bolt | Frost Damage 2-20, area 1 + Frost Damage 1 for 3 s, area 1 | Target | 5 | 29 | 100 |
| [DC2] Lesser Frost Bolt | Frost Damage 2-40, area 1 + Frost Damage 1 for 3 s, area 1 | Target | 10 | 31 | 200 |
| [DC3&] Numbing Cold | Frost Damage 15-75, area 1 + Damage Fatigue 50-100, area 1 | Target | 25 | 39 | 500 |
| [DC3+] Frostball | Frost Damage 10-80, area 20 + Frost Damage 1-3 for 3 s, area 20 | Target | 25 | 39 | 500 |
| [DC3] Frost Bolt | Frost Damage 20-100, area 1 + Frost Damage 1-3 for 3 s, area 1 | Target | 25 | 39 | 500 |
| [DC4&] Greater Frostblast | Frost Damage 25-50, area 10 + Damage Health 25-50, area 10 | Target | 35 | 44 | 700 |
| [DC4+] Greater Frostball | Frost Damage 20-160, area 25 + Frost Damage 1-5 for 3 s, area 25 | Target | 40 | 46 | 800 |
| [DC4] Greater Frost Bolt | Frost Damage 40-200, area 1 + Frost Damage 1-7 for 3 s, area 1 | Target | 40 | 46 | 800 |
| [DC5&] Flash Freeze | Frost Damage 50-250, area 1 + Damage Fatigue 100-200, area 1 + Paralyze, area 1 | Target | 70 | 61 | 1,400 |
| [DC5+] Dire Frostball | Frost Damage 35-280, area 30 + Frost Damage 1-9 for 3 s, area 30 | Target | 70 | 61 | 1,400 |
| [DC5] Dire Frost Bolt | Frost Damage 70-350, area 1 + Frost Damage 2-12 for 3 s, area 1 | Target | 70 | 61 | 1,400 |
| [DC6&] Daedric Frostblast | Frost Damage 60-120, area 15 + Damage Health 60-120, area 15 + Blind 50% for 3 s, area 15 | Target | 85 | 69 | 1,700 |
| [DC6+] Daedric Frostball | Frost Damage 50-400, area 35 + Frost Damage 2-13 for 3 s, area 35 | Target | 95 | 74 | 1,900 |
| [DC6] Daedric Frost Bolt | Frost Damage 100-500, area 1 + Frost Damage 3-17 for 3 s, area 1 | Target | 95 | 74 | 1,900 |
| [DCT1] Minor Frostbite | Frost Damage 15-30 + Frost Damage 1 for 3 s | Touch | 5 | 29 | 100 |
| [DCT2&] Frostfist | Frost Damage 10-24 + Damage Health 10-24 | Touch | 10 | 31 | 200 |
| [DCT2] Lesser Frostbite | Frost Damage 25-50 + Frost Damage 1-2 for 3 s | Touch | 10 | 31 | 200 |
| [DCT3] Frostbite | Frost Damage 70-140 + Frost Damage 2-5 for 3 s | Touch | 25 | 39 | 500 |
| [DCT4] Greater Frostbite | Frost Damage 120-240 + Frost Damage 4-8 for 3 s | Touch | 40 | 46 | 800 |
| [DCT5] Dire Frostbite | Frost Damage 200-400 + Frost Damage 7-13 for 3 s | Touch | 65 | 59 | 1,300 |
| [DCT6] Daedric Frostbite | Frost Damage 300-600 + Frost Damage 10-20 for 3 s | Touch | 95 | 74 | 1,900 |
| [DD1] Minor Heartbolt | Damage Health 1-20, area 1 | Target | 5 | 29 | 100 |
| [DD2&] Black Bolt | Damage Health 1 for 20 s, area 1 + Poison 1-2 for 20 s, area 1 | Target | 10 | 31 | 200 |
| [DD2] Lesser Heartbolt | Damage Health 10-30, area 1 | Target | 10 | 31 | 200 |
| [DD3&+] Vivec's Wrath | Damage Health 10-20, area 25 + Fire Damage 10-20, area 25 + Fire Damage 1-2 for 2 s, area 25 + Frost Damage 10-20, area 25 + Frost Damage 1-2 for 2 s, area 25 + Shock Damage 10-20, area 25 + Shock Damage 1-2 for 2 s, area 25 | Target | 30 | 41 | 600 |
| [DD3] Heartbolt | Damage Health 50, area 1 | Target | 30 | 41 | 600 |
| [DD4] Greater Heartbolt | Damage Health 50-100, area 1 | Target | 40 | 46 | 800 |
| [DD5] Dire Heartbolt | Damage Health 75-150, area 1 | Target | 55 | 54 | 1,100 |
| [DD6&] Daedric Black Bolt | Damage Health 2 for 60 s, area 1 + Poison 2-4 for 60 s, area 1 | Target | 95 | 74 | 1,900 |
| [DD6] Daedric Heartbolt | Damage Health 120-240, area 1 | Target | 90 | 71 | 1,800 |
| [DDT1] Minor Heartbite | Damage Health 1-20 | Touch | 4 | 28 | 80 |
| [DDT2&] Black Hand | Damage Health 1 for 30 s + Poison 1-2 for 30 s | Touch | 10 | 31 | 200 |
| [DDT2] Lesser Heartbite | Damage Health 10-50 | Touch | 10 | 31 | 200 |
| [DDT3] Heartbite | Damage Health 35-70 | Touch | 20 | 36 | 400 |
| [DDT4] Greater Heartbite | Damage Health 70-140 | Touch | 35 | 44 | 700 |
| [DDT5] Dire Heartbite | Damage Health 100-200 | Touch | 50 | 51 | 1,000 |
| [DDT6!] Daedric Black Hand | Damage Health 2 for 90 s + Poison 2-4 for 90 s | Touch | 80 | 66 | 1,600 |
| [DDT6] Daedric Heartbite | Damage Health 150-300 | Touch | 80 | 66 | 1,600 |
| [DE2] Sleep | Drain Fatigue 200 for 10 s | Target | 15 | 34 | 300 |
| [DE?] Wild Exhaustion | Drain Fatigue 100-500 for 10 s | Target | 20 | 36 | 400 |
| [DET1] Wearying Touch | Drain Fatigue 100 for 10 s | Touch | 5 | 29 | 100 |
| [DET3] Exhausting Touch | Drain Fatigue 300 for 10 s | Touch | 20 | 36 | 400 |
| [DET4] Ordeal of St. Olms | Drain Fatigue 400 for 10 s | Touch | 25 | 39 | 500 |
| [DF1] Minor Flamebolt | Fire Damage 2-20, area 1 + Fire Damage 1 for 5 s, area 1 | Target | 5 | 29 | 100 |
| [DF2] Lesser Flamebolt | Fire Damage 2-40, area 1 + Fire Damage 1-2 for 5 s, area 1 | Target | 10 | 31 | 200 |
| [DF3&] Scorch | Fire Damage 15-75, area 1 + Weakness To Fire 50% for 5 s, area 1 | Target | 25 | 39 | 500 |
| [DF3+] Fireball | Fire Damage 10-80, area 20 + Fire Damage 1-3 for 5 s, area 20 | Target | 25 | 39 | 500 |
| [DF3] Flamebolt | Fire Damage 20-100, area 1 + Fire Damage 1-4 for 5 s, area 1 | Target | 25 | 39 | 500 |
| [DF4&] Greater Fireblast | Fire Damage 25-50, area 10 + Damage Health 25-50, area 10 | Target | 35 | 44 | 700 |
| [DF4+] Greater Fireball | Fire Damage 20-160, area 25 + Fire Damage 1-6 for 5 s, area 25 | Target | 40 | 46 | 800 |
| [DF4] Greater Flamebolt | Fire Damage 40-200, area 1 + Fire Damage 2-8 for 5 s, area 1 | Target | 40 | 46 | 800 |
| [DF5&] Immolate | Fire Damage 50-250, area 1 + Weakness To Fire 75% for 5 s, area 1 | Target | 70 | 61 | 1,400 |
| [DF5+] Dire Fireball | Fire Damage 35-280, area 30 + Fire Damage 1-11 for 5 s, area 30 | Target | 70 | 61 | 1,400 |
| [DF5] Dire Flamebolt | Fire Damage 70-350, area 1 + Fire Damage 3-14 for 5 s, area 1 | Target | 70 | 61 | 1,400 |
| [DF6&] Daedric Fireblast | Fire Damage 60-120, area 15 + Damage Health 60-120, area 15 + Fire Damage 5-10 for 3 s, area 15 | Target | 85 | 69 | 1,700 |
| [DF6+] Daedric Fireball | Fire Damage 50-400, area 35 + Fire Damage 2-16 for 5 s, area 35 | Target | 95 | 74 | 1,900 |
| [DF6+] Enemies Explode | Fire Damage 200-500, area 35 + Fire Damage 8-20 for 5 s, area 35 | Target | 115 | 84 | 2,300 |
| [DF6] Daedric Flamebolt | Fire Damage 100-500, area 1 + Fire Damage 4-20 for 5 s, area 1 | Target | 95 | 74 | 1,900 |
| [DFT1] Minor Fire Bite | Fire Damage 15-30 + Fire Damage 1 for 5 s | Touch | 5 | 29 | 100 |
| [DFT2&] Firefist | Fire Damage 10-24 + Damage Health 10-24 | Touch | 10 | 31 | 200 |
| [DFT2] Lesser Fire Bite | Fire Damage 25-50 + Fire Damage 1-2 for 5 s | Touch | 10 | 31 | 200 |
| [DFT3] Fire Bite | Fire Damage 70-140 + Fire Damage 3-6 for 5 s | Touch | 25 | 39 | 500 |
| [DFT4] Greater Fire Bite | Fire Damage 120-240 + Fire Damage 5-10 for 5 s | Touch | 40 | 46 | 800 |
| [DFT5] Dire Fire Bite | Fire Damage 200-400 + Fire Damage 8-16 for 5 s | Touch | 65 | 59 | 1,300 |
| [DFT6] Daedric Fire Bite | Fire Damage 300-600 + Fire Damage 12-24 for 5 s | Touch | 95 | 74 | 1,900 |
| [DGT] Weapon Eater | Disintegrate Weapon 6-25 | Touch | 5 | 29 | 100 |
| [DHT&] Drain Blood | Drain Health 30 for 30 s + Drain Magicka 20 for 30 s | Touch | 10 | 31 | 200 |
| [DI1&] Weakness to Elements | Weakness To Fire 25% for 30 s + Weakness To Frost 25% for 30 s + Weakness To Shock 25% for 30 s | Target | 5 | 29 | 100 |
| [DI1] Weakness to Fire | Weakness To Fire 25% for 30 s | Target | 2 | 27 | 40 |
| [DI2&] Weakness to Elements | Weakness To Fire 50% for 30 s + Weakness To Frost 50% for 30 s + Weakness To Shock 50% for 30 s | Target | 10 | 31 | 200 |
| [DI2] Weakness to Fire | Weakness To Fire 50% for 30 s | Target | 5 | 29 | 100 |
| [DI3&] Weakness to Elements | Weakness To Fire 100% for 30 s + Weakness To Frost 100% for 30 s + Weakness To Shock 100% for 30 s | Target | 20 | 36 | 400 |
| [DI3] Weakness to Fire | Weakness To Fire 100% for 30 s | Target | 10 | 31 | 200 |
| [DKA] Drain Alchemy | Drain Alchemy 25 for 60 s | Target | 2 | 27 | 40 |
| [DKB] Drain Block | Drain Block 25 for 60 s | Target | 5 | 29 | 100 |
| [DKD] Drain Destruction | Drain Destruction 25 for 60 s | Target | 5 | 29 | 100 |
| [DKE] Drain Restoration | Drain Restoration 25 for 60 s | Target | 5 | 29 | 100 |
| [DKH] Drain Athletics | Drain Athletics 25 for 60 s | Target | 2 | 27 | 40 |
| [DKJ] Drain Conjuration | Drain Conjuration 25 for 60 s | Target | 5 | 29 | 100 |
| [DKL] Drain Alteration | Drain Alteration 25 for 60 s | Target | 5 | 29 | 100 |
| [DKM] Drain Mysticism | Drain Mysticism 25 for 60 s | Target | 5 | 29 | 100 |
| [DKU] Drain Unarmored | Drain Unarmored 25 for 60 s | Target | 5 | 29 | 100 |
| [DKX] Scourge Blade | Drain Long Blade 25 for 60 s + Drain Short Blade 25 for 60 s | Target | 15 | 34 | 300 |
| [DMT] Soulpinch | Damage Magicka 20 | Touch | 10 | 31 | 200 |
| [DN1] Gash Spirit | Drain Magicka 8-12 for 60 s | Target | 3 | 28 | 60 |
| [DN?] Wild Flay Spirit | Drain Magicka 0-125 for 25 s | Target | 10 | 31 | 200 |
| [DNT1] Gash Spirit | Drain Magicka 8-12 for 60 s | Touch | 2 | 27 | 40 |
| [DNT2] Flay Spirit | Drain Magicka 12-24 for 60 s | Touch | 6 | 29 | 120 |
| [DNT3] Magicka Leech | Drain Magicka 85-125 for 60 s | Touch | 25 | 39 | 500 |
| [DP1] Minor Viperbolt | Poison 1 for 25 s, area 1 | Target | 5 | 29 | 100 |
| [DP2] Lesser Viperbolt | Poison 1-2 for 60 s, area 1 | Target | 25 | 39 | 500 |
| [DP3+] Toxic Cloud | Poison 1-2 for 60 s, area 20 | Target | 35 | 44 | 700 |
| [DP3] Viperbolt | Poison 1-2 for 90 s, area 1 | Target | 40 | 46 | 800 |
| [DP4!] Greater Viperbolt | Poison 1-2 for 120 s, area 1 | Target | 45 | 49 | 900 |
| [DP4&] Cryolysis | Frost Damage 2-4 for 30 s, area 1 + Poison 1-2 for 30 s, area 1 | Target | 40 | 46 | 800 |
| [DP4&] Electrolysis | Shock Damage 2-4 for 30 s, area 1 + Poison 1-2 for 30 s, area 1 | Target | 40 | 46 | 800 |
| [DP4&] Pyrolysis | Fire Damage 2-4 for 30 s, area 1 + Poison 1-2 for 30 s, area 1 | Target | 40 | 46 | 800 |
| [DP5!+] Dire Toxic Cloud | Poison 1-3 for 150 s, area 30 | Target | 60 | 56 | 1,200 |
| [DP5!] Dire Viperbolt | Poison 2-3 for 150 s, area 1 | Target | 75 | 64 | 1,500 |
| [DP6!] Daedric Viperbolt | Poison 3-4 for 150 s, area 1 | Target | 100 | 76 | 2,000 |
| [DPT1] Minor Viperbite | Poison 1 for 45 s | Touch | 5 | 29 | 100 |
| [DPT2] Lesser Viperbite | Poison 1-2 for 90 s | Touch | 20 | 36 | 400 |
| [DPT3!] Viperbite | Poison 1-2 for 150 s | Touch | 30 | 41 | 600 |
| [DPT4!] Greater Viperbite | Poison 1-2 for 300 s | Touch | 45 | 49 | 900 |
| [DPT5!] Dire Viperbite | Poison 1-3 for 300 s | Touch | 55 | 54 | 1,100 |
| [DPT6!] Daedric Viperbite | Poison 2-4 for 300 s | Touch | 70 | 61 | 1,400 |
| [DRAT] Clumsy Touch | Drain Agility 40 for 60 s | Touch | 10 | 31 | 200 |
| [DRD] Torpor | Drain Speed 40 for 60 s | Target | 10 | 31 | 200 |
| [DRE] Enervate | Drain Endurance 40 for 60 s | Target | 10 | 31 | 200 |
| [DRI?] Wild Distraction | Drain Intelligence 5-40 for 60 s | Target | 20 | 36 | 400 |
| [DRI] Distraction | Drain Intelligence 20 for 60 s | Target | 20 | 36 | 400 |
| [DRIT] Distracting Touch | Drain Intelligence 20 for 60 s | Touch | 15 | 34 | 300 |
| [DRP] Spite | Drain Personality 20 for 60 s | Target | 2 | 27 | 40 |
| [DRST] Strength Leech | Drain Strength 30 for 60 s | Touch | 10 | 31 | 200 |
| [DRW1] Temptation | Drain Willpower 40 for 60 s | Target | 10 | 31 | 200 |
| [DRW2] Blood Despair | Drain Willpower 60 for 60 s | Target | 15 | 34 | 300 |
| [DS1] Minor Lightning Bolt | Shock Damage 2-25, area 1 | Target | 5 | 29 | 100 |
| [DS2] Lesser Lightning Bolt | Shock Damage 2-45, area 1 | Target | 15 | 34 | 300 |
| [DS3&] Static Shock | Shock Damage 15-90, area 1 + Damage Magicka 20-40, area 1 | Target | 25 | 39 | 500 |
| [DS3+] Shockball | Shock Damage 10-80, area 20 | Target | 25 | 39 | 500 |
| [DS3] Lightning Bolt | Shock Damage 20-120, area 1 | Target | 25 | 39 | 500 |
| [DS4&] Greater Shockblast | Shock Damage 20-40, area 10 + Damage Health 25-50, area 10 | Target | 35 | 44 | 700 |
| [DS4+] Greater Shockball | Shock Damage 20-160, area 25 | Target | 40 | 46 | 800 |
| [DS4] Greater Lightning Bolt | Shock Damage 30-180, area 1 | Target | 40 | 46 | 800 |
| [DS5&] Overload | Shock Damage 35-210, area 1 + Damage Magicka 40-80, area 1 + Weakness To Shock 50% for 3 s, area 1 | Target | 75 | 64 | 1,500 |
| [DS5+] Dire Shockball | Shock Damage 35-280, area 30 | Target | 70 | 61 | 1,400 |
| [DS5] Dire Lightning Bolt | Shock Damage 50-300, area 1 | Target | 75 | 64 | 1,500 |
| [DS6&] Daedric Shockblast | Shock Damage 50-100, area 15 + Damage Health 60-120, area 15 + Silence for 3 s, area 15 | Target | 85 | 69 | 1,700 |
| [DS6+] Daedric Shockball | Shock Damage 50-400, area 35 | Target | 110 | 81 | 2,200 |
| [DS6] Daedric Lightning Bolt | Shock Damage 70-420, area 1 | Target | 110 | 81 | 2,200 |
| [DST1] Minor Shockbite | Shock Damage 10-20 | Touch | 4 | 28 | 80 |
| [DST2&] Stormfist | Shock Damage 10-24 + Damage Health 10-24 | Touch | 15 | 34 | 300 |
| [DST2] Lesser Shockbite | Shock Damage 20-40 | Touch | 10 | 31 | 200 |
| [DST3] Shockbite | Shock Damage 60-120 | Touch | 30 | 41 | 600 |
| [DST4] Greater Shockbite | Shock Damage 100-200 | Touch | 40 | 46 | 800 |
| [DST5] Dire Shockbite | Shock Damage 160-320 | Touch | 70 | 61 | 1,400 |
| [DST6] Daedric Shockbite | Shock Damage 240-480 | Touch | 105 | 79 | 2,100 |
| [DTT1] Fleabite | Damage Fatigue 100 | Touch | 3 | 28 | 60 |
| [DTT2] Doze | Damage Fatigue 200 | Touch | 10 | 31 | 200 |
| [DTT3] Hornhand | Damage Fatigue 300 | Touch | 15 | 34 | 300 |
| [DU!] Weakness to Disease | Weakness To Common Disease 90% for 300 s | Target | 2 | 27 | 40 |
| [DV1] Weakness to Shock | Weakness To Shock 25% for 30 s | Target | 2 | 27 | 40 |
| [DV2] Weakness to Shock | Weakness To Shock 50% for 30 s | Target | 5 | 29 | 100 |
| [DV3] Weakness to Shock | Weakness To Shock 100% for 30 s | Target | 10 | 31 | 200 |
| [DW1] Weakness to Poison | Weakness To Poison 50% for 30 s | Target | 2 | 27 | 40 |
| [DW2] Weakness to Poison | Weakness To Poison 100% for 30 s | Target | 5 | 29 | 100 |
| [DW3] Weakness to Poison | Weakness To Poison 200% for 30 s | Target | 10 | 31 | 200 |
| [DX1] Weakness to Magicka | Weakness To Magicka 10% for 30 s | Target | 1 | 27 | 20 |
| [DX2] Weakness to Magicka | Weakness To Magicka 20% for 30 s | Target | 3 | 28 | 60 |
| [DX3] Weakness to Magicka | Weakness To Magicka 30% for 30 s | Target | 5 | 29 | 100 |
| [DY1] Weakness to Frost | Weakness To Frost 25% for 30 s | Target | 2 | 27 | 40 |
| [DY2] Weakness to Frost | Weakness To Frost 50% for 30 s | Target | 5 | 29 | 100 |
| [DY3] Weakness to Frost | Weakness To Frost 100% for 30 s | Target | 10 | 31 | 200 |

## Illusion (42)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [IA1] Sotha's Grace | Sanctuary 10 for 60 s | Self | 3 | 28 | 60 |
| [IA2] Sanctuary | Sanctuary 25 for 60 s | Self | 10 | 31 | 200 |
| [IA?] Father's Hand | Sanctuary 5-25 for 60 s | Self | 5 | 29 | 100 |
| [IBT1] Crying Eye | Blind 25% for 30 s | Touch | 2 | 27 | 40 |
| [IBT2] Alad's Caliginy | Blind 50% for 30 s | Touch | 10 | 31 | 200 |
| [IBT?] Erelvam's Wild Sty | Blind 5-75% for 30 s | Touch | 5 | 29 | 100 |
| [IC&] Shadow Weave | Chameleon 20% for 60 s + Sanctuary 20 for 60 s | Self | 20 | 36 | 400 |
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
| [II&] Hide | Invisibility for 30 s + Chameleon 10% for 60 s | Self | 40 | 46 | 800 |
| [II1] Brevusa's Averted Eyes | Invisibility for 10 s | Self | 10 | 31 | 200 |
| [II2] Invisibility | Invisibility for 30 s | Self | 30 | 41 | 600 |
| [II3] Concealment | Invisibility for 90 s | Self | 80 | 66 | 1,600 |
| [IK] Calm Humanoid | Calm Humanoid 30 for 10 s | Target | 23 | 38 | 460 |
| [IKT] Calming Touch | Calm Humanoid 30 for 10 s | Touch | 15 | 34 | 300 |
| [IL] Light | Light 20 for 300 s | Self | 5 | 29 | 100 |
| [IM1] Charm Mortal | Charm 10 for 5 s | Target | 20 | 36 | 400 |
| [IMT2] Charming Touch | Charm 20 for 5 s | Touch | 30 | 41 | 600 |
| [IN] Night-Eye | Night Eye 20 for 300 s | Self | 10 | 31 | 200 |
| [IP2] Medusa's Gaze | Paralyze for 8 s | Target | 40 | 46 | 800 |
| [IPT1] Paralysis | Paralyze for 3 s | Touch | 10 | 31 | 200 |
| [IQ1] Silence | Silence for 10 s | Target | 15 | 34 | 300 |
| [IQ2] Far Silence | Silence for 20 s | Target | 30 | 41 | 600 |
| [IR&] Rally Humanoid | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 200 |
| [IRT&] Rallying Touch | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Touch | 5 | 29 | 100 |
| [IS1+] Earwig | Sound 10-15% for 30 s, area 25 | Target | 2 | 27 | 40 |
| [IS1] Noise | Sound 15-20% for 30 s | Target | 2 | 27 | 40 |
| [IS2+] Cruel Earwig | Sound 20-25% for 30 s, area 30 | Target | 5 | 29 | 100 |
| [IS2] Cruel Noise | Sound 25-30% for 30 s | Target | 5 | 29 | 100 |
| [IS3+] Dire Earwig | Sound 30-35% for 30 s, area 35 | Target | 10 | 31 | 200 |
| [IS3] Dire Noise | Sound 35-40% for 30 s | Target | 10 | 31 | 200 |
| [IS?+] Wild Earwig | Sound 5-50% for 30 s, area 27 | Target | 5 | 29 | 100 |
| [IY&] Rally Beast | Rally Creature 85 for 30 s, area 10 + Restore Fatigue 5 for 30 s, area 10 | Target | 15 | 34 | 300 |
| [IY&] Rally Creature | Rally Creature 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 200 |

## Mysticism (46)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [MAAT] Absorb Agility | Absorb Agility 20 for 60 s | Touch | 30 | 41 | 600 |
| [MAD] Absorb Speed | Absorb Speed 20 for 60 s | Target | 40 | 46 | 800 |
| [MADT] Absorb Speed | Absorb Speed 20 for 60 s | Touch | 30 | 41 | 600 |
| [MAET] Absorb Endurance | Absorb Endurance 20 for 60 s | Touch | 30 | 41 | 600 |
| [MAIT] Absorb Intelligence | Absorb Intelligence 20 for 60 s | Touch | 30 | 41 | 600 |
| [MALT] Absorb Luck | Absorb Luck 20 for 60 s | Touch | 30 | 41 | 600 |
| [MAP] Absorb Personality | Absorb Personality 20 for 60 s | Target | 40 | 46 | 800 |
| [MAPT] Absorb Personality | Absorb Personality 20 for 60 s | Touch | 30 | 41 | 600 |
| [MAS] Absorb Strength | Absorb Strength 20 for 60 s | Target | 40 | 46 | 800 |
| [MAST] Absorb Strength | Absorb Strength 20 for 60 s | Touch | 30 | 41 | 600 |
| [MAW] Crimson Despair | Absorb Willpower 30 for 60 s | Target | 65 | 59 | 1,300 |
| [MAWT] Absorb Willpower | Absorb Willpower 20 for 60 s | Touch | 30 | 41 | 600 |
| [MC] Detect Creature | Detect Animal 150 for 5 s | Self | 3 | 28 | 60 |
| [MD1] Almalexia's Grace | Dispel 50% | Self | 5 | 29 | 100 |
| [MD2] Dispel | Dispel 100% | Self | 10 | 31 | 200 |
| [MDR1] Purge Magic | Dispel 50% | Target | 5 | 29 | 100 |
| [ME] Detect Enchantment | Detect Enchantment 150 for 5 s | Self | 4 | 28 | 80 |
| [MF] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Target | 25 | 39 | 500 |
| [MFT&] Energy Leech | Absorb Fatigue 5-10 for 30 s + Absorb Magicka 1 for 30 s | Touch | 35 | 44 | 700 |
| [MFT] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Touch | 15 | 34 | 300 |
| [MH2] Absorb Health | Absorb Health 5-15 | Target | 20 | 36 | 400 |
| [MHT1] Righteousness | Absorb Health 10 | Touch | 10 | 31 | 200 |
| [MHT2] Absorb Health | Absorb Health 5-40 | Touch | 30 | 41 | 600 |
| [MHT~] Blood Tithe | Absorb Health 5-25 | Touch | 15 | 34 | 300 |
| [MI] Almsivi Intervention | Almsivi Intervention | Self | 10 | 31 | 200 |
| [MK1] Tevral's Hawkshaw | Detect Key 50 for 5 s | Self | 1 | 27 | 20 |
| [MK2] Detect Key | Detect Key 150 for 5 s | Self | 2 | 27 | 40 |
| [ML] Recall | Recall | Self | 20 | 36 | 400 |
| [MM] Mark | Mark | Self | 20 | 36 | 400 |
| [MOT] Soul Trap | Soul Trap for 60 s | Touch | 5 | 29 | 100 |
| [MP] Demoralize Humanoid | Demoralize Humanoid 85 for 10 s | Target | 20 | 36 | 400 |
| [MPT] Demoralizing Touch | Demoralize Humanoid 85 for 10 s | Touch | 15 | 34 | 300 |
| [MR1] Sotha's Mirror | Reflect 3% for 300 s | Self | 2 | 27 | 40 |
| [MR2] Reflect | Reflect 5% for 300 s | Self | 5 | 29 | 100 |
| [MR3] Strong Reflect | Reflect 8% for 300 s | Self | 10 | 31 | 200 |
| [MR4] Shalidor's Mirror | Reflect 10% for 300 s | Self | 20 | 36 | 400 |
| [MR5] Llivam's Reversal | Reflect 13% for 300 s | Self | 50 | 51 | 1,000 |
| [MR?] Wild Reflect | Reflect 1-8% for 300 s | Self | 5 | 29 | 100 |
| [MS1] Spell Absorption | Spell Absorption 3% for 300 s | Self | 2 | 27 | 40 |
| [MS2] Vivec's Feast | Spell Absorption 5% for 300 s | Self | 5 | 29 | 100 |
| [MS3] Weak Spelldrinker | Spell Absorption 8% for 300 s | Self | 10 | 31 | 200 |
| [MS4] Strong Spelldrinker | Spell Absorption 10% for 300 s | Self | 20 | 36 | 400 |
| [MS5] Tranasa's Spelltrap | Spell Absorption 13% for 300 s | Self | 50 | 51 | 1,000 |
| [MS?] Wild Spelldrinker | Spell Absorption 1-8% for 300 s | Self | 5 | 29 | 100 |
| [MT] Telekinesis | Telekinesis 25 for 5 s | Self | 5 | 29 | 100 |
| [MV] Divine Intervention | Divine Intervention | Self | 10 | 31 | 200 |

## Restoration (121)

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
| [RB2&] Vivec's Tears | Cure Blight Disease + Resist Blight Disease 50% for 600 s | Self | 55 | 54 | 1,100 |
| [RC1] Cure Common Disease | Cure Common Disease | Self | 10 | 31 | 200 |
| [RC2&] Rilm's Cure | Cure Common Disease + Resist Common Disease 50% for 600 s | Self | 12 | 32 | 240 |
| [RCR2] Cure Disease Victim | Cure Common Disease | Target | 15 | 34 | 300 |
| [RCT1] Cure Disease on Other | Cure Common Disease | Touch | 10 | 31 | 200 |
| [RCT3&] Rilm's Gift | Cure Common Disease + Cure Blight Disease | Touch | 60 | 56 | 1,200 |
| [RD1] Resist Common Disease | Resist Common Disease 50% for 600 s | Self | 3 | 28 | 60 |
| [RD2] Seryn's Blessing | Resist Common Disease 70% for 600 s | Self | 5 | 29 | 100 |
| [RD3^] Great Resist Disease | Resist Common Disease 95% for 600 s | Self | 10 | 31 | 200 |
| [RD?] Variable Resist Disease | Resist Common Disease 50-85% for 600 s | Self | 4 | 28 | 80 |
| [RE1] Catch Breath | Restore Fatigue 25-75 for 2 s | Self | 2 | 27 | 40 |
| [RE2] Rest of St. Merris | Restore Fatigue 80-140 | Self | 4 | 28 | 80 |
| [RE2] Stamina | Restore Fatigue 1 for 300 s | Self | 9 | 31 | 180 |
| [RE3] Second Wind | Restore Fatigue 45-80 for 5 s | Self | 8 | 30 | 160 |
| [RE3] Tireless | Restore Fatigue 3 for 300 s | Self | 25 | 39 | 500 |
| [RE3] Vigor Surge | Restore Fatigue 95-154 for 2 s | Self | 8 | 30 | 160 |
| [RE4] Endless March | Restore Fatigue 5 for 300 s | Self | 75 | 64 | 1,500 |
| [RE4] Resurgence Rush | Restore Fatigue 140-255 for 2 s | Self | 14 | 33 | 280 |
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
| [RG1] Vivec's Mercy | Resist Blight Disease 70% for 600 s | Self | 10 | 31 | 200 |
| [RG2^] Shield of the Armiger | Resist Blight Disease 95% for 600 s | Self | 20 | 36 | 400 |
| [RG?] Poet's Whim | Resist Blight Disease 50-85% for 600 s | Self | 5 | 29 | 100 |
| [RH1] Resist Fire | Resist Fire 20% for 300 s | Self | 4 | 28 | 80 |
| [RH2] Strong Resist Fire | Resist Fire 30% for 300 s | Self | 21 | 37 | 420 |
| [RH3] Great Resist Fire | Resist Fire 40% for 300 s | Self | 30 | 41 | 600 |
| [RH?] Variable Resist Fire | Resist Fire 25-50% for 30 s | Self | 5 | 29 | 100 |
| [RH^] Flameguard | Resist Fire 95% for 5 s | Self | 7 | 30 | 140 |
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
| [RL1] Free Action | Resist Paralysis 50% for 60 s | Self | 5 | 29 | 100 |
| [RL2^] Resist Paralysis | Resist Paralysis 95% for 60 s | Self | 15 | 34 | 300 |
| [RM1] Resist Magicka | Resist Magicka 10% for 300 s | Self | 3 | 28 | 60 |
| [RM2] Strong Resist Magicka | Resist Magicka 15% for 300 s | Self | 15 | 34 | 300 |
| [RM3] Great Resist Magicka | Resist Magicka 20% for 300 s | Self | 25 | 39 | 500 |
| [RM?] Variable Resist Magicka | Resist Magicka 5-45% for 30 s | Self | 4 | 28 | 80 |
| [RM^] Magickguard | Resist Magicka 95% for 5 s | Self | 4 | 28 | 80 |
| [RN] Powerwell | Fortify Magicka 50 for 300 s | Self | 25 | 39 | 500 |
| [RO1] Resist Poison | Resist Poison 30% for 600 s | Self | 3 | 28 | 60 |
| [RO2] Strong Resist Poison | Resist Poison 40% for 600 s | Self | 5 | 29 | 100 |
| [RO3] Greater Resist Poison | Resist Poison 55% for 600 s | Self | 10 | 31 | 200 |
| [RO?] Variable Resist Poison | Resist Poison 25-95% for 30 s | Self | 4 | 28 | 80 |
| [RO^] Poisonguard | Resist Poison 95% for 5 s | Self | 3 | 28 | 60 |
| [RP1] Cure Poison | Cure Poison | Self | 5 | 29 | 100 |
| [RP2&] Balyna's Antidote | Cure Poison + Resist Poison 50% for 60 s | Self | 7 | 30 | 140 |
| [RP3&] Panacea | Cure Poison + Cure Common Disease + Cure Blight Disease | Self | 70 | 61 | 1,400 |
| [RPT1] Seryn's Gift | Cure Poison | Touch | 3 | 28 | 60 |
| [RR1] Balyna's Effective Balm | Restore Health 8-22 | Self | 3 | 28 | 60 |
| [RR1] Balyna's Perfect Balm | Restore Health 5-30 | Self | 4 | 28 | 80 |
| [RR1] Balyna's Soothing Balm | Restore Health 5-12 | Self | 2 | 27 | 40 |
| [RR1] Mother's Kiss | Restore Health 15-20 | Self | 4 | 28 | 80 |
| [RR1] Veloth's Benison | Restore Health 15 | Self | 3 | 28 | 60 |
| [RR1] Veloth's Grace | Restore Health 20 | Self | 5 | 29 | 100 |
| [RR2] Hearth Heal | Restore Health 30-80 | Self | 13 | 33 | 260 |
| [RR3] Greater Hearth Heal | Restore Health 60-140 | Self | 25 | 39 | 500 |
| [RR3] Regenerate | Restore Health 1 for 300 s | Self | 40 | 46 | 800 |
| [RR4] Rapid Regenerate | Restore Health 3 for 300 s | Self | 85 | 69 | 1,700 |
| [RR4] Veloth's Mercy | Restore Health 150-250 | Self | 40 | 46 | 800 |
| [RRR2] Healing Word | Restore Health 20-30 | Target | 20 | 36 | 400 |
| [RRT1] Heal Companion | Restore Health 9-15 | Touch | 3 | 28 | 60 |
| [RRT2] Great Heal Companion | Restore Health 6-45 | Touch | 6 | 29 | 120 |
| [RS1] Vigor | Fortify Fatigue 200 for 300 s | Self | 10 | 31 | 200 |
| [RS2] Enrichment | Fortify Fatigue 300 for 300 s | Self | 15 | 34 | 300 |
| [RS3] Daedric Fatigue | Fortify Fatigue 500 for 300 s | Self | 30 | 41 | 600 |
| [RV1] Vitality | Fortify Health 25 for 300 s | Self | 15 | 34 | 300 |
| [RV2] Blood Gift | Fortify Health 50 for 300 s | Self | 40 | 46 | 800 |
| [RV3] Daedric Health | Fortify Health 100 for 300 s | Self | 90 | 71 | 1,800 |
| [RW1] Resist Frost | Resist Frost 20% for 300 s | Self | 4 | 28 | 80 |
| [RW2] Strong Resist Frost | Resist Frost 30% for 300 s | Self | 21 | 37 | 420 |
| [RW3] Great Resist Frost | Resist Frost 40% for 300 s | Self | 30 | 41 | 600 |
| [RW?] Variable Resist Frost | Resist Frost 25-50% for 30 s | Self | 5 | 29 | 100 |
| [RW^] Frostguard | Resist Frost 95% for 5 s | Self | 7 | 30 | 140 |
| [RX1] Strong Resist Corprus | Resist Corprus 45% for 600 s | Self | 50 | 51 | 1,000 |
| [RX2] Great Resist Corprus | Resist Corprus 75% for 600 s | Self | 75 | 64 | 1,500 |
| [RX?] Variable Resist Corprus | Resist Corprus 35-70% for 60 s | Self | 39 | 46 | 780 |
| [RZ1] Resist Shock | Resist Shock 20% for 300 s | Self | 4 | 28 | 80 |
| [RZ2] Strong Resist Shock | Resist Shock 30% for 300 s | Self | 21 | 37 | 420 |
| [RZ3] Great Resist Shock | Resist Shock 40% for 300 s | Self | 30 | 41 | 600 |
| [RZ?] Variable Resist Shock | Resist Shock 25-50% for 30 s | Self | 5 | 29 | 100 |
| [RZ^] Shockguard | Resist Shock 95% for 5 s | Self | 7 | 30 | 140 |
