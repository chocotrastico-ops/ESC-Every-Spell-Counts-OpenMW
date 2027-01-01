# The spells for sale

All 452 spells you can buy, with ESC's values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md).

- **Skill** is the skill at which the spell works 80% of the time, with Willpower 40, Luck 40 and full fatigue.
- **Gold** is the base price. Haggling changes it.

## How to read a name

`[DHF1] Minor Flamebolt` is **D**estruction, take **H**ealth, **F**ire, tier **1**. `[RCCT3&] Rilm's Gift` is **R**estoration, **C**ure, **C**ommon Disease, **T**ouch, tier **3**, and it does something more. Scrolls use the same letters. The tag only tells you the spell's main effect.

The game sorts your spells by name, so the tag puts spells that do the same job next to each other. In OpenMW you can also type a part of it in the spell window's search box: `[DH` shows everything that takes Health, `[RM` every resistance to damage and magic.

1. **School:** **A** Alteration, **C** Conjuration, **D** Destruction, **I** Illusion, **M** Mysticism, **R** Restoration.
2. **Family:** one letter for the job the spell does. The table below has them all. The same letter can mean something else in another school.
3. **Effect:** one letter, only if the family has more than one effect. For an effect that works on an attribute or a skill, it is the letter of that: `[RFS1] Troll Strength` is Fortify **S**trength.
4. **Reach**, only if it isn't the obvious one. Without a letter, a spell that helps you is on yourself, and a spell for or against others is ranged. **T** is touch. **R** is a ranged spell that you would expect on yourself, like `[MNR1] Purge Magic`.
5. **Tier:** higher is stronger. No number means there is only one, or no room: letters and number are at most 5 characters.
6. **Symbols**, at most one of the first five:

| Symbol | Meaning |
| --- | --- |
| **!** | A negative effect that lasts more than 60 s, like a curse. For a poison: more than 100 s. |
| **&** | Two or more different effects. |
| **^** | Perfection, or nearly: 95% and up, often with a catch such as a short duration. |
| **?** | A gamble: you may get a lot or very little. |
| **~** | An uncommon spell in its family, without another effect. |
| **+** | An area of 20 feet or more. It always comes last and can join another symbol. |

| School | Family | Effects |
| --- | --- | --- |
| Alteration | **AB** Burden |  |
| Alteration | **AE** Elemental shields | **F** Fire Shield; **I** Frost Shield; **S** Lightning Shield |
| Alteration | **AF** Feather |  |
| Alteration | **AK** Lock |  |
| Alteration | **AO** Open |  |
| Alteration | **AS** Shield |  |
| Alteration | **AV** Vertical movement | **J** Jump; **L** Levitate; **S** Slowfall |
| Alteration | **AW** Water travel | **B** Water Breathing; **S** Swift Swim; **W** Water Walking |
| Conjuration | **CB** Bound equipment | **A** Bound armor; **W** Bound weapon |
| Conjuration | **CC** Command | **C** Command Creature; **H** Command Humanoid |
| Conjuration | **CS** Summon | Summon (all creatures) |
| Conjuration | **CT** Turn Undead |  |
| Destruction | **DA** Damage Attribute | the letter of the attribute |
| Destruction | **DB** Drain Attribute | the letter of the attribute |
| Destruction | **DC** Drain Skill | the letter of the skill |
| Destruction | **DD** Weakness to disease | **B** Weakness to Blight Disease; **C** Weakness to Common Disease; **O** Weakness to Corprus |
| Destruction | **DF** Take Fatigue | **D** Damage Fatigue; **E** Drain Fatigue |
| Destruction | **DG** Break gear | **A** Disintegrate Armor; **W** Disintegrate Weapon |
| Destruction | **DH** Take Health | **D** Damage Health; **E** Drain Health; **F** Fire Damage; **I** Frost Damage (ice); **P** Poison; **S** Shock Damage |
| Destruction | **DM** Take Magicka | **D** Damage Magicka; **E** Drain Magicka |
| Destruction | **DW** Weakness to damage | **F** Weakness to Fire; **I** Weakness to Frost; **M** Weakness to Magicka; **P** Weakness to Poison; **S** Weakness to Shock; **X** several, equally strong |
| Illusion | **IA** Sanctuary |  |
| Illusion | **IB** Blind |  |
| Illusion | **IC** Calm | **C** Calm Creature; **H** Calm Humanoid |
| Illusion | **ID** Demoralize Creature |  |
| Illusion | **IF** Frenzy | **C** Frenzy Creature; **H** Frenzy Humanoid |
| Illusion | **IH** Hiding | **C** Chameleon; **I** Invisibility |
| Illusion | **IL** Seeing in the dark | **L** Light; **N** Night Eye |
| Illusion | **IM** Charm |  |
| Illusion | **IP** Paralyze |  |
| Illusion | **IR** Rally | **C** Rally Creature; **H** Rally Humanoid |
| Illusion | **IS** Stop spellcasting | **N** Sound (noise); **S** Silence |
| Mysticism | **MA** Absorb Attribute | the letter of the attribute |
| Mysticism | **MB** Absorb Health, Fatigue, Magicka | **F** Absorb Fatigue; **H** Absorb Health; **M** Absorb Magicka |
| Mysticism | **MC** Absorb Skill | the letter of the skill |
| Mysticism | **MD** Detect | **C** Detect Creature; **E** Detect Enchantment; **K** Detect Key |
| Mysticism | **MN** Dispel |  |
| Mysticism | **MO** Soul Trap |  |
| Mysticism | **MP** Demoralize Humanoid |  |
| Mysticism | **MS** Stop incoming spells | **A** Spell Absorption; **F** Reflect |
| Mysticism | **MT** Telekinesis |  |
| Mysticism | **MV** Teleport | **A** Almsivi Intervention; **D** Divine Intervention; **L** Recall; **M** Mark |
| Restoration | **RA** Restore Attribute | the letter of the attribute |
| Restoration | **RB** Restore Skill | the letter of the skill |
| Restoration | **RC** Cure | **B** Cure Blight Disease; **C** Cure Common Disease; **P** Cure Poison |
| Restoration | **RD** Resist disease | **B** Resist Blight Disease; **C** Resist Common Disease; **O** Resist Corprus |
| Restoration | **RE** Fortify Health, Fatigue, Magicka | **F** Fortify Fatigue; **H** Fortify Health; **M** Fortify Magicka |
| Restoration | **RF** Fortify Attribute | the letter of the attribute |
| Restoration | **RG** Fortify Skill | the letter of the skill |
| Restoration | **RM** Resist damage and magic | **F** Resist Fire; **I** Resist Frost; **M** Resist Magicka; **P** Resist Poison; **S** Resist Shock |
| Restoration | **RP** Resist Paralysis |  |
| Restoration | **RR** Restore Health and Fatigue | **F** Restore Fatigue; **H** Restore Health |

| Works on | Letters |
| --- | --- |
| Attributes | **S** Strength; **I** Intelligence; **W** Willpower; **A** Agility; **D** Speed; **E** Endurance; **P** Personality; **L** Luck; **X** several |
| Skills | **A** Alchemy; **L** Alteration; **H** Athletics; **C** Acrobatics; **B** Block; **J** Conjuration; **D** Destruction; **I** Illusion; **M** Mysticism; **E** Restoration; **U** Unarmored; **X** several, or another skill |

## Alteration (47)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [AB1&] Weary | Burden 200 for 10 s + Damage Fatigue 5 for 30 s | Target | 5 | 29 | 200 |
| [AB1] Burden | Burden 200 for 10 s | Target | 2 | 27 | 80 |
| [AB2&] Cruel Weary | Burden 300 for 10 s + Damage Fatigue 10 for 30 s | Target | 15 | 34 | 600 |
| [AB2] Great Burden of Sin | Burden 400 for 10 s, area 10 | Target | 25 | 39 | 1,000 |
| [AB2] Heavy Burden | Burden 300 for 10 s | Target | 10 | 31 | 400 |
| [AB3&] Dire Weary | Burden 400 for 10 s + Damage Fatigue 15 for 30 s | Target | 25 | 39 | 1,000 |
| [AB3+] Crushing Burden of Sin | Burden 500 for 15 s, area 25 | Target | 45 | 49 | 1,800 |
| [AB3] Crushing Burden | Burden 400 for 15 s | Target | 15 | 34 | 600 |
| [ABT1] Burden of Sin | Burden 300 for 10 s, area 10 | Touch | 15 | 34 | 600 |
| [ABT2] Heavy Burden Touch | Burden 400 for 10 s | Touch | 10 | 31 | 400 |
| [ABT3] Crushing Burden Touch | Burden 600 for 15 s | Touch | 20 | 36 | 800 |
| [AEF1] Fire Barrier | Fire Shield 10 for 60 s | Self | 2 | 27 | 80 |
| [AEF2] Fire Shield | Fire Shield 20 for 60 s | Self | 10 | 31 | 400 |
| [AEF3] Strong Fire Shield | Fire Shield 30 for 60 s | Self | 20 | 36 | 800 |
| [AEI1] Frost Barrier | Frost Shield 10 for 60 s | Self | 2 | 27 | 80 |
| [AEI2] Frost Shield | Frost Shield 20 for 60 s | Self | 10 | 31 | 400 |
| [AEI3] Strong Frost Shield | Frost Shield 30 for 60 s | Self | 20 | 36 | 800 |
| [AEI~] Cold Aura | Frost Shield 10 for 180 s | Self | 10 | 31 | 400 |
| [AES1] Shock Barrier | Lightning Shield 10 for 60 s | Self | 2 | 27 | 80 |
| [AES2] Lightning Shield | Lightning Shield 20 for 60 s | Self | 10 | 31 | 400 |
| [AES3] Strong Shock Shield | Lightning Shield 30 for 60 s | Self | 20 | 36 | 800 |
| [AF&] Ulms' Juicedaw's Feather | Feather 150 for 300 s + Jump 10 for 300 s | Self | 35 | 44 | 1,400 |
| [AF1] Feather | Feather 50 for 300 s | Self | 4 | 28 | 160 |
| [AF2] Strong Feather | Feather 200 for 300 s | Self | 35 | 44 | 1,400 |
| [AF3] Great Feather | Feather 300 for 300 s | Self | 50 | 51 | 2,000 |
| [AKT] Fenrick's Doorjam | Lock 20 | Touch | 3 | 28 | 120 |
| [AO2] Strong Open | Open 75 | Target | 45 | 49 | 1,800 |
| [AOT1] Ondusi's Open Door | Open 50 | Touch | 25 | 39 | 1,000 |
| [AOT?] Wild Open | Open 35-100 | Touch | 30 | 41 | 1,200 |
| [AS1] Shield | Shield 5 for 60 s | Self | 2 | 27 | 80 |
| [AS2] First Barrier | Shield 10 for 60 s | Self | 3 | 28 | 120 |
| [AS3] Second Barrier | Shield 20 for 60 s | Self | 10 | 31 | 400 |
| [AS4] Third Barrier | Shield 30 for 60 s | Self | 15 | 34 | 600 |
| [AS5] Fourth Barrier | Shield 40 for 60 s | Self | 20 | 36 | 800 |
| [AS6] Fifth Barrier | Shield 50 for 60 s | Self | 25 | 39 | 1,000 |
| [AS7] Sixth Barrier | Shield 60 for 60 s | Self | 30 | 41 | 1,200 |
| [AVJ] Tinur's Hoptoad | Jump 20 for 5 s | Self | 5 | 29 | 200 |
| [AVL1] Levitate | Levitate 50 for 5 s | Self | 20 | 36 | 800 |
| [AVL2] Strong Levitate | Levitate 100 for 5 s | Self | 40 | 46 | 1,600 |
| [AVL3] Great Levitate | Levitate 220 for 5 s | Self | 75 | 64 | 3,000 |
| [AVL~] Wild Levitate | Levitate 50 for 60 s | Self | 80 | 66 | 3,200 |
| [AVS] Slowfall | Slow Fall 5 for 300 s | Self | 10 | 31 | 400 |
| [AWB1] Vivec's Kiss | Water Breathing for 60 s | Self | 3 | 28 | 120 |
| [AWB2] Water Breathing | Water Breathing for 300 s | Self | 10 | 31 | 400 |
| [AWS1] Buoyancy | Swift Swim 40 for 300 s | Self | 10 | 31 | 400 |
| [AWS2&] Swimmer's Blessing | Swift Swim 80 for 300 s + Water Breathing for 300 s | Self | 15 | 34 | 600 |
| [AWW] Water Walking | Water Walking for 300 s | Self | 10 | 31 | 400 |

## Conjuration (35)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [CBA] Bound Boots | Bound Boots for 60 s | Self | 4 | 28 | 160 |
| [CBA] Bound Cuirass | Bound Cuirass for 60 s | Self | 4 | 28 | 160 |
| [CBA] Bound Gauntlets | Bound Gloves for 60 s | Self | 4 | 28 | 160 |
| [CBA] Bound Helm | Bound Helm for 60 s | Self | 4 | 28 | 160 |
| [CBA] Bound Shield | Bound Shield for 60 s | Self | 4 | 28 | 160 |
| [CBW] Bound Battle-Axe | Bound Battle Axe for 60 s | Self | 4 | 28 | 160 |
| [CBW] Bound Dagger | Bound Dagger for 60 s | Self | 4 | 28 | 160 |
| [CBW] Bound Longbow | Bound Longbow for 60 s | Self | 4 | 28 | 160 |
| [CBW] Bound Longsword | Bound Longsword for 60 s | Self | 4 | 28 | 160 |
| [CBW] Bound Mace | Bound Mace for 60 s | Self | 4 | 28 | 160 |
| [CBW] Bound Spear | Bound Spear for 60 s | Self | 4 | 28 | 160 |
| [CCC] Command Creature | Command Creature 10 for 60 s | Target | 40 | 46 | 1,600 |
| [CCH] Command Humanoid | Command Humanoid 10 for 60 s | Target | 120 | 86 | 4,800 |
| [CCHT] Commanding Touch | Command Humanoid 10 for 30 s | Touch | 60 | 56 | 2,400 |
| [CS] Summon Ancestral Ghost | Summon Ghost for 60 s | Self | 20 | 36 | 800 |
| [CS] Summon Bonelord | Summon Bonelord for 60 s | Self | 65 | 59 | 2,600 |
| [CS] Summon Clannfear | Summon Clannfear for 60 s | Self | 55 | 54 | 2,200 |
| [CS] Summon Daedroth | Summon Daedroth for 60 s | Self | 85 | 69 | 3,400 |
| [CS] Summon Dremora | Summon Dremora for 60 s | Self | 70 | 61 | 2,800 |
| [CS] Summon Flame Atronach | Summon Flame Atronach for 60 s | Self | 55 | 54 | 2,200 |
| [CS] Summon Frost Atronach | Summon Frost Atronach for 60 s | Self | 70 | 61 | 2,800 |
| [CS] Summon Golden Saint | Summon Golden Saint for 60 s | Self | 145 | 99 | 5,800 |
| [CS] Summon Greater Bonewalker | Summon Greater Bonewalker for 60 s | Self | 40 | 46 | 1,600 |
| [CS] Summon Hunger | Summon Hunger for 60 s | Self | 75 | 64 | 3,000 |
| [CS] Summon Least Bonewalker | Summon Least Bonewalker for 60 s | Self | 30 | 41 | 1,200 |
| [CS] Summon Scamp | Summon Scamp for 60 s | Self | 30 | 41 | 1,200 |
| [CS] Summon Skeletal Minion | Summon Skeleton for 60 s | Self | 30 | 41 | 1,200 |
| [CS] Summon Storm Atronach | Summon Storm Atronach for 60 s | Self | 95 | 74 | 3,800 |
| [CS] Summon Winged Twilight | Summon Twilight for 60 s | Self | 135 | 94 | 5,400 |
| [CT1] Holy Word | Turn Undead 85 for 10 s | Target | 10 | 31 | 400 |
| [CT4] Saintly Word | Turn Undead 85 for 60 s, area 10 | Target | 35 | 44 | 1,400 |
| [CTT1] Turn Undead | Turn Undead 85 for 10 s | Touch | 4 | 28 | 160 |
| [CTT2] Blessed Touch | Turn Undead 85 for 30 s | Touch | 10 | 31 | 400 |
| [CTT3] Holy Touch | Turn Undead 85 for 60 s | Touch | 15 | 34 | 600 |
| [CTT4] Saintly Touch | Turn Undead 85 for 60 s, area 10 | Touch | 25 | 39 | 1,000 |

## Destruction (161)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [DAAT] Stumble | Damage Agility 5 | Touch | 5 | 29 | 200 |
| [DADT] Clench | Damage Speed 5 | Touch | 5 | 29 | 200 |
| [DAET] Emasculate | Damage Endurance 5 | Touch | 5 | 29 | 200 |
| [DAIT] Fuddle | Damage Intelligence 5 | Touch | 5 | 29 | 200 |
| [DALT] Hex | Damage Luck 5 | Touch | 5 | 29 | 200 |
| [DAPT] Evil Eye | Damage Personality 5 | Touch | 5 | 29 | 200 |
| [DAWT] Woe | Damage Willpower 5 | Touch | 5 | 29 | 200 |
| [DBAT] Clumsy Touch | Drain Agility 40 for 60 s | Touch | 10 | 31 | 400 |
| [DBD] Torpor | Drain Speed 40 for 60 s | Target | 10 | 31 | 400 |
| [DBE] Enervate | Drain Endurance 40 for 60 s | Target | 10 | 31 | 400 |
| [DBI?] Wild Distraction | Drain Intelligence 5-40 for 60 s | Target | 20 | 36 | 800 |
| [DBI] Distraction | Drain Intelligence 20 for 60 s | Target | 20 | 36 | 800 |
| [DBIT] Distracting Touch | Drain Intelligence 20 for 60 s | Touch | 15 | 34 | 600 |
| [DBP] Spite | Drain Personality 20 for 60 s | Target | 2 | 27 | 80 |
| [DBST] Strength Leech | Drain Strength 30 for 60 s | Touch | 10 | 31 | 400 |
| [DBW1] Temptation | Drain Willpower 40 for 60 s | Target | 10 | 31 | 400 |
| [DBW2] Blood Despair | Drain Willpower 60 for 60 s | Target | 15 | 34 | 600 |
| [DCA] Drain Alchemy | Drain Alchemy 25 for 60 s | Target | 2 | 27 | 80 |
| [DCB] Drain Block | Drain Block 25 for 60 s | Target | 5 | 29 | 200 |
| [DCD] Drain Destruction | Drain Destruction 25 for 60 s | Target | 5 | 29 | 200 |
| [DCE] Drain Restoration | Drain Restoration 25 for 60 s | Target | 5 | 29 | 200 |
| [DCH] Drain Athletics | Drain Athletics 25 for 60 s | Target | 2 | 27 | 80 |
| [DCJ] Drain Conjuration | Drain Conjuration 25 for 60 s | Target | 5 | 29 | 200 |
| [DCL] Drain Alteration | Drain Alteration 25 for 60 s | Target | 5 | 29 | 200 |
| [DCM] Drain Mysticism | Drain Mysticism 25 for 60 s | Target | 5 | 29 | 200 |
| [DCU] Drain Unarmored | Drain Unarmored 25 for 60 s | Target | 5 | 29 | 200 |
| [DCX] Scourge Blade | Drain Long Blade 25 for 60 s + Drain Short Blade 25 for 60 s | Target | 15 | 34 | 600 |
| [DDC!] Weakness to Disease | Weakness To Common Disease 90% for 300 s | Target | 2 | 27 | 80 |
| [DFDT1] Fleabite | Damage Fatigue 100 | Touch | 3 | 28 | 120 |
| [DFDT2] Doze | Damage Fatigue 200 | Touch | 10 | 31 | 400 |
| [DFDT3] Hornhand | Damage Fatigue 300 | Touch | 15 | 34 | 600 |
| [DFE2] Sleep | Drain Fatigue 200 for 10 s | Target | 15 | 34 | 600 |
| [DFE?] Wild Exhaustion | Drain Fatigue 100-500 for 10 s | Target | 20 | 36 | 800 |
| [DFET1] Wearying Touch | Drain Fatigue 100 for 10 s | Touch | 5 | 29 | 200 |
| [DFET3] Exhausting Touch | Drain Fatigue 300 for 10 s | Touch | 20 | 36 | 800 |
| [DFET4] Ordeal of St. Olms | Drain Fatigue 400 for 10 s | Touch | 25 | 39 | 1,000 |
| [DGAT] Armor Eater | Disintegrate Armor 10-30 | Touch | 5 | 29 | 200 |
| [DGWT] Weapon Eater | Disintegrate Weapon 6-25 | Touch | 5 | 29 | 200 |
| [DHD1] Minor Heartbolt | Damage Health 1-20, area 1 | Target | 5 | 29 | 200 |
| [DHD2&] Black Bolt | Damage Health 1 for 20 s, area 1 + Poison 1-2 for 20 s, area 1 | Target | 10 | 31 | 400 |
| [DHD2] Lesser Heartbolt | Damage Health 10-30, area 1 | Target | 10 | 31 | 400 |
| [DHD3&+] Vivec's Wrath | Damage Health 10-20, area 25 + Fire Damage 10-20, area 25 + Fire Damage 1-2 for 2 s, area 25 + Frost Damage 10-20, area 25 + Frost Damage 1-2 for 2 s, area 25 + Shock Damage 10-20, area 25 + Shock Damage 1-2 for 2 s, area 25 | Target | 30 | 41 | 1,200 |
| [DHD3] Heartbolt | Damage Health 50, area 1 | Target | 30 | 41 | 1,200 |
| [DHD4] Greater Heartbolt | Damage Health 50-100, area 1 | Target | 40 | 46 | 1,600 |
| [DHD5] Dire Heartbolt | Damage Health 75-150, area 1 | Target | 55 | 54 | 2,200 |
| [DHD6&] Daedric Black Bolt | Damage Health 2 for 60 s, area 1 + Poison 2-4 for 60 s, area 1 | Target | 95 | 74 | 3,800 |
| [DHD6] Daedric Heartbolt | Damage Health 120-240, area 1 | Target | 90 | 71 | 3,600 |
| [DHDT1] Minor Heartbite | Damage Health 1-20 | Touch | 4 | 28 | 160 |
| [DHDT2&] Black Hand | Damage Health 1 for 30 s + Poison 1-2 for 30 s | Touch | 10 | 31 | 400 |
| [DHDT2] Lesser Heartbite | Damage Health 10-50 | Touch | 10 | 31 | 400 |
| [DHDT3] Heartbite | Damage Health 35-70 | Touch | 20 | 36 | 800 |
| [DHDT4] Greater Heartbite | Damage Health 70-140 | Touch | 35 | 44 | 1,400 |
| [DHDT5] Dire Heartbite | Damage Health 100-200 | Touch | 50 | 51 | 2,000 |
| [DHDT6!] Daedric Black Hand | Damage Health 2 for 90 s + Poison 2-4 for 90 s | Touch | 80 | 66 | 3,200 |
| [DHDT6] Daedric Heartbite | Damage Health 150-300 | Touch | 80 | 66 | 3,200 |
| [DHET&] Drain Blood | Drain Health 30 for 30 s + Drain Magicka 20 for 30 s | Touch | 10 | 31 | 400 |
| [DHF1] Minor Flamebolt | Fire Damage 2-20, area 1 + Fire Damage 1 for 5 s, area 1 | Target | 5 | 29 | 200 |
| [DHF2] Lesser Flamebolt | Fire Damage 2-40, area 1 + Fire Damage 1-2 for 5 s, area 1 | Target | 10 | 31 | 400 |
| [DHF3&] Scorch | Fire Damage 15-75, area 1 + Weakness To Fire 50% for 5 s, area 1 | Target | 25 | 39 | 1,000 |
| [DHF3+] Fireball | Fire Damage 10-80, area 20 + Fire Damage 1-3 for 5 s, area 20 | Target | 25 | 39 | 1,000 |
| [DHF3] Flamebolt | Fire Damage 20-100, area 1 + Fire Damage 1-4 for 5 s, area 1 | Target | 25 | 39 | 1,000 |
| [DHF4&] Greater Fireblast | Fire Damage 25-50, area 10 + Damage Health 25-50, area 10 | Target | 35 | 44 | 1,400 |
| [DHF4+] Greater Fireball | Fire Damage 20-160, area 25 + Fire Damage 1-6 for 5 s, area 25 | Target | 40 | 46 | 1,600 |
| [DHF4] Greater Flamebolt | Fire Damage 40-200, area 1 + Fire Damage 2-8 for 5 s, area 1 | Target | 40 | 46 | 1,600 |
| [DHF5&] Immolate | Fire Damage 50-250, area 1 + Weakness To Fire 75% for 5 s, area 1 | Target | 70 | 61 | 2,800 |
| [DHF5+] Dire Fireball | Fire Damage 35-280, area 30 + Fire Damage 1-11 for 5 s, area 30 | Target | 70 | 61 | 2,800 |
| [DHF5] Dire Flamebolt | Fire Damage 70-350, area 1 + Fire Damage 3-14 for 5 s, area 1 | Target | 70 | 61 | 2,800 |
| [DHF6&] Daedric Fireblast | Fire Damage 60-120, area 15 + Damage Health 60-120, area 15 + Fire Damage 5-10 for 3 s, area 15 | Target | 85 | 69 | 3,400 |
| [DHF6+] Daedric Fireball | Fire Damage 50-400, area 35 + Fire Damage 2-16 for 5 s, area 35 | Target | 95 | 74 | 3,800 |
| [DHF6+] Enemies Explode | Fire Damage 200-500, area 35 + Fire Damage 8-20 for 5 s, area 35 | Target | 115 | 84 | 4,600 |
| [DHF6] Daedric Flamebolt | Fire Damage 100-500, area 1 + Fire Damage 4-20 for 5 s, area 1 | Target | 95 | 74 | 3,800 |
| [DHFT1] Minor Fire Bite | Fire Damage 15-30 + Fire Damage 1 for 5 s | Touch | 4 | 28 | 160 |
| [DHFT2&] Firefist | Fire Damage 10-24 + Damage Health 10-24 | Touch | 10 | 31 | 400 |
| [DHFT2] Lesser Fire Bite | Fire Damage 25-50 + Fire Damage 1-2 for 5 s | Touch | 10 | 31 | 400 |
| [DHFT3] Fire Bite | Fire Damage 70-140 + Fire Damage 3-6 for 5 s | Touch | 25 | 39 | 1,000 |
| [DHFT4] Greater Fire Bite | Fire Damage 120-240 + Fire Damage 5-10 for 5 s | Touch | 40 | 46 | 1,600 |
| [DHFT5] Dire Fire Bite | Fire Damage 200-400 + Fire Damage 8-16 for 5 s | Touch | 65 | 59 | 2,600 |
| [DHFT6] Daedric Fire Bite | Fire Damage 300-600 + Fire Damage 12-24 for 5 s | Touch | 95 | 74 | 3,800 |
| [DHI1] Minor Frost Bolt | Frost Damage 2-20, area 1 + Frost Damage 1 for 3 s, area 1 | Target | 5 | 29 | 200 |
| [DHI2] Lesser Frost Bolt | Frost Damage 2-40, area 1 + Frost Damage 1 for 3 s, area 1 | Target | 10 | 31 | 400 |
| [DHI3&] Numbing Cold | Frost Damage 15-75, area 1 + Damage Fatigue 50-100, area 1 | Target | 25 | 39 | 1,000 |
| [DHI3+] Frostball | Frost Damage 10-80, area 20 + Frost Damage 1-3 for 3 s, area 20 | Target | 25 | 39 | 1,000 |
| [DHI3] Frost Bolt | Frost Damage 20-100, area 1 + Frost Damage 1-3 for 3 s, area 1 | Target | 25 | 39 | 1,000 |
| [DHI4&] Greater Frostblast | Frost Damage 25-50, area 10 + Damage Health 25-50, area 10 | Target | 35 | 44 | 1,400 |
| [DHI4+] Greater Frostball | Frost Damage 20-160, area 25 + Frost Damage 1-5 for 3 s, area 25 | Target | 40 | 46 | 1,600 |
| [DHI4] Greater Frost Bolt | Frost Damage 40-200, area 1 + Frost Damage 1-7 for 3 s, area 1 | Target | 40 | 46 | 1,600 |
| [DHI5&] Flash Freeze | Frost Damage 50-250, area 1 + Damage Fatigue 100-200, area 1 + Paralyze, area 1 | Target | 70 | 61 | 2,800 |
| [DHI5+] Dire Frostball | Frost Damage 35-280, area 30 + Frost Damage 1-9 for 3 s, area 30 | Target | 70 | 61 | 2,800 |
| [DHI5] Dire Frost Bolt | Frost Damage 70-350, area 1 + Frost Damage 2-12 for 3 s, area 1 | Target | 70 | 61 | 2,800 |
| [DHI6&] Daedric Frostblast | Frost Damage 60-120, area 15 + Damage Health 60-120, area 15 + Blind 50% for 3 s, area 15 | Target | 85 | 69 | 3,400 |
| [DHI6+] Daedric Frostball | Frost Damage 50-400, area 35 + Frost Damage 2-13 for 3 s, area 35 | Target | 95 | 74 | 3,800 |
| [DHI6] Daedric Frost Bolt | Frost Damage 100-500, area 1 + Frost Damage 3-17 for 3 s, area 1 | Target | 95 | 74 | 3,800 |
| [DHIT1] Minor Frostbite | Frost Damage 15-30 + Frost Damage 1 for 3 s | Touch | 4 | 28 | 160 |
| [DHIT2&] Frostfist | Frost Damage 10-24 + Damage Health 10-24 | Touch | 10 | 31 | 400 |
| [DHIT2] Lesser Frostbite | Frost Damage 25-50 + Frost Damage 1-2 for 3 s | Touch | 10 | 31 | 400 |
| [DHIT3] Frostbite | Frost Damage 70-140 + Frost Damage 2-5 for 3 s | Touch | 25 | 39 | 1,000 |
| [DHIT4] Greater Frostbite | Frost Damage 120-240 + Frost Damage 4-8 for 3 s | Touch | 40 | 46 | 1,600 |
| [DHIT5] Dire Frostbite | Frost Damage 200-400 + Frost Damage 7-13 for 3 s | Touch | 65 | 59 | 2,600 |
| [DHIT6] Daedric Frostbite | Frost Damage 300-600 + Frost Damage 10-20 for 3 s | Touch | 95 | 74 | 3,800 |
| [DHP1] Minor Viperbolt | Poison 1 for 25 s, area 1 | Target | 5 | 29 | 200 |
| [DHP2] Lesser Viperbolt | Poison 1-2 for 60 s, area 1 | Target | 25 | 39 | 1,000 |
| [DHP3+] Toxic Cloud | Poison 1-2 for 60 s, area 20 | Target | 35 | 44 | 1,400 |
| [DHP3] Viperbolt | Poison 1-2 for 90 s, area 1 | Target | 40 | 46 | 1,600 |
| [DHP4!] Greater Viperbolt | Poison 1-2 for 120 s, area 1 | Target | 45 | 49 | 1,800 |
| [DHP4&] Cryolysis | Frost Damage 2-4 for 30 s, area 1 + Poison 1-2 for 30 s, area 1 | Target | 40 | 46 | 1,600 |
| [DHP4&] Electrolysis | Shock Damage 2-4 for 30 s, area 1 + Poison 1-2 for 30 s, area 1 | Target | 40 | 46 | 1,600 |
| [DHP4&] Pyrolysis | Fire Damage 2-4 for 30 s, area 1 + Poison 1-2 for 30 s, area 1 | Target | 40 | 46 | 1,600 |
| [DHP5!+] Dire Toxic Cloud | Poison 1-3 for 150 s, area 30 | Target | 60 | 56 | 2,400 |
| [DHP5!] Dire Viperbolt | Poison 2-3 for 150 s, area 1 | Target | 75 | 64 | 3,000 |
| [DHP6!] Daedric Viperbolt | Poison 3-4 for 150 s, area 1 | Target | 100 | 76 | 4,000 |
| [DHPT1] Minor Viperbite | Poison 1 for 45 s | Touch | 5 | 29 | 200 |
| [DHPT2] Lesser Viperbite | Poison 1-2 for 90 s | Touch | 20 | 36 | 800 |
| [DHPT3!] Viperbite | Poison 1-2 for 150 s | Touch | 30 | 41 | 1,200 |
| [DHPT4!] Greater Viperbite | Poison 1-2 for 300 s | Touch | 45 | 49 | 1,800 |
| [DHPT5!] Dire Viperbite | Poison 1-3 for 300 s | Touch | 55 | 54 | 2,200 |
| [DHPT6!] Daedric Viperbite | Poison 2-4 for 300 s | Touch | 70 | 61 | 2,800 |
| [DHS1] Minor Lightning Bolt | Shock Damage 2-25, area 1 | Target | 5 | 29 | 200 |
| [DHS2] Lesser Lightning Bolt | Shock Damage 2-45, area 1 | Target | 15 | 34 | 600 |
| [DHS3&] Static Shock | Shock Damage 15-90, area 1 + Damage Magicka 20-40, area 1 | Target | 25 | 39 | 1,000 |
| [DHS3+] Shockball | Shock Damage 10-80, area 20 | Target | 25 | 39 | 1,000 |
| [DHS3] Lightning Bolt | Shock Damage 20-120, area 1 | Target | 25 | 39 | 1,000 |
| [DHS4&] Greater Shockblast | Shock Damage 20-40, area 10 + Damage Health 25-50, area 10 | Target | 35 | 44 | 1,400 |
| [DHS4+] Greater Shockball | Shock Damage 20-160, area 25 | Target | 40 | 46 | 1,600 |
| [DHS4] Greater Lightning Bolt | Shock Damage 30-180, area 1 | Target | 40 | 46 | 1,600 |
| [DHS5&] Overload | Shock Damage 35-210, area 1 + Damage Magicka 40-80, area 1 + Weakness To Shock 50% for 3 s, area 1 | Target | 75 | 64 | 3,000 |
| [DHS5+] Dire Shockball | Shock Damage 35-280, area 30 | Target | 70 | 61 | 2,800 |
| [DHS5] Dire Lightning Bolt | Shock Damage 50-300, area 1 | Target | 75 | 64 | 3,000 |
| [DHS6&] Daedric Shockblast | Shock Damage 50-100, area 15 + Damage Health 60-120, area 15 + Silence for 3 s, area 15 | Target | 85 | 69 | 3,400 |
| [DHS6+] Daedric Shockball | Shock Damage 50-400, area 35 | Target | 110 | 81 | 4,400 |
| [DHS6] Daedric Lightning Bolt | Shock Damage 70-420, area 1 | Target | 110 | 81 | 4,400 |
| [DHST1] Minor Shockbite | Shock Damage 10-20 | Touch | 4 | 28 | 160 |
| [DHST2&] Stormfist | Shock Damage 10-24 + Damage Health 10-24 | Touch | 15 | 34 | 600 |
| [DHST2] Lesser Shockbite | Shock Damage 20-40 | Touch | 10 | 31 | 400 |
| [DHST3] Shockbite | Shock Damage 60-120 | Touch | 30 | 41 | 1,200 |
| [DHST4] Greater Shockbite | Shock Damage 100-200 | Touch | 40 | 46 | 1,600 |
| [DHST5] Dire Shockbite | Shock Damage 160-320 | Touch | 70 | 61 | 2,800 |
| [DHST6] Daedric Shockbite | Shock Damage 240-480 | Touch | 105 | 79 | 4,200 |
| [DMDT] Soulpinch | Damage Magicka 20 | Touch | 10 | 31 | 400 |
| [DME1] Gash Spirit | Drain Magicka 8-12 for 60 s | Target | 3 | 28 | 120 |
| [DME?] Wild Flay Spirit | Drain Magicka 0-125 for 25 s | Target | 10 | 31 | 400 |
| [DMET1] Gash Spirit | Drain Magicka 8-12 for 60 s | Touch | 2 | 27 | 80 |
| [DMET2] Flay Spirit | Drain Magicka 12-24 for 60 s | Touch | 6 | 29 | 240 |
| [DMET3] Magicka Leech | Drain Magicka 85-125 for 60 s | Touch | 25 | 39 | 1,000 |
| [DWF1] Weakness to Fire | Weakness To Fire 25% for 30 s | Target | 2 | 27 | 80 |
| [DWF2] Weakness to Fire | Weakness To Fire 50% for 30 s | Target | 5 | 29 | 200 |
| [DWF3] Weakness to Fire | Weakness To Fire 100% for 30 s | Target | 10 | 31 | 400 |
| [DWI1] Weakness to Frost | Weakness To Frost 25% for 30 s | Target | 2 | 27 | 80 |
| [DWI2] Weakness to Frost | Weakness To Frost 50% for 30 s | Target | 5 | 29 | 200 |
| [DWI3] Weakness to Frost | Weakness To Frost 100% for 30 s | Target | 10 | 31 | 400 |
| [DWM1] Weakness to Magicka | Weakness To Magicka 10% for 30 s | Target | 1 | 27 | 40 |
| [DWM2] Weakness to Magicka | Weakness To Magicka 20% for 30 s | Target | 3 | 28 | 120 |
| [DWM3] Weakness to Magicka | Weakness To Magicka 30% for 30 s | Target | 5 | 29 | 200 |
| [DWP1] Weakness to Poison | Weakness To Poison 50% for 30 s | Target | 2 | 27 | 80 |
| [DWP2] Weakness to Poison | Weakness To Poison 100% for 30 s | Target | 5 | 29 | 200 |
| [DWP3] Weakness to Poison | Weakness To Poison 200% for 30 s | Target | 10 | 31 | 400 |
| [DWS1] Weakness to Shock | Weakness To Shock 25% for 30 s | Target | 2 | 27 | 80 |
| [DWS2] Weakness to Shock | Weakness To Shock 50% for 30 s | Target | 5 | 29 | 200 |
| [DWS3] Weakness to Shock | Weakness To Shock 100% for 30 s | Target | 10 | 31 | 400 |
| [DWX1&] Weakness to Elements | Weakness To Fire 25% for 30 s + Weakness To Frost 25% for 30 s + Weakness To Shock 25% for 30 s | Target | 5 | 29 | 200 |
| [DWX2&] Weakness to Elements | Weakness To Fire 50% for 30 s + Weakness To Frost 50% for 30 s + Weakness To Shock 50% for 30 s | Target | 10 | 31 | 400 |
| [DWX3&] Weakness to Elements | Weakness To Fire 100% for 30 s + Weakness To Frost 100% for 30 s + Weakness To Shock 100% for 30 s | Target | 20 | 36 | 800 |

## Illusion (42)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [IA1] Sotha's Grace | Sanctuary 10 for 60 s | Self | 3 | 28 | 120 |
| [IA2] Sanctuary | Sanctuary 25 for 60 s | Self | 10 | 31 | 400 |
| [IA?] Father's Hand | Sanctuary 5-25 for 60 s | Self | 5 | 29 | 200 |
| [IBT1] Crying Eye | Blind 25% for 30 s | Touch | 2 | 27 | 80 |
| [IBT2] Alad's Caliginy | Blind 50% for 30 s | Touch | 10 | 31 | 400 |
| [IBT?] Erelvam's Wild Sty | Blind 5-75% for 30 s | Touch | 5 | 29 | 200 |
| [ICC] Calm Creature | Calm Creature 30 for 10 s | Target | 23 | 38 | 920 |
| [ICH] Calm Humanoid | Calm Humanoid 30 for 10 s | Target | 23 | 38 | 920 |
| [ICHT] Calming Touch | Calm Humanoid 30 for 10 s | Touch | 15 | 34 | 600 |
| [ID] Demoralize Creature | Demoralize Creature 85 for 10 s | Target | 20 | 36 | 800 |
| [ID~] Demoralize Beast | Demoralize Creature 85 for 10 s, area 10 | Target | 30 | 41 | 1,200 |
| [IFC] Frenzy Creature | Frenzy Creature 55 for 10 s | Target | 10 | 31 | 400 |
| [IFCT] Frenzy Beast | Frenzy Creature 55 for 10 s | Touch | 5 | 29 | 200 |
| [IFHT] Frenzying Touch | Frenzy Humanoid 55 for 10 s | Touch | 15 | 34 | 600 |
| [IHC&] Shadow Weave | Chameleon 20% for 60 s + Sanctuary 20 for 60 s | Self | 20 | 36 | 800 |
| [IHC1] Chameleon | Chameleon 10% for 30 s | Self | 10 | 31 | 400 |
| [IHC2] Shadow Form | Chameleon 6-15% for 40 s | Self | 15 | 34 | 600 |
| [IHC3] Shadowmask | Chameleon 40-70% for 60 s | Self | 90 | 71 | 3,600 |
| [IHC?] Golanar's Eye-Maze | Chameleon 10-40% for 40 s | Self | 20 | 36 | 800 |
| [IHI&] Hide | Invisibility for 30 s + Chameleon 10% for 60 s | Self | 40 | 46 | 1,600 |
| [IHI1] Brevusa's Averted Eyes | Invisibility for 10 s | Self | 10 | 31 | 400 |
| [IHI2] Invisibility | Invisibility for 30 s | Self | 30 | 41 | 1,200 |
| [IHI3] Concealment | Invisibility for 90 s | Self | 80 | 66 | 3,200 |
| [ILL] Light | Light 20 for 300 s | Self | 2 | 27 | 80 |
| [ILN] Night-Eye | Night Eye 20 for 300 s | Self | 4 | 28 | 160 |
| [IM1] Charm Mortal | Charm 10 for 5 s | Target | 20 | 36 | 800 |
| [IMT2] Charming Touch | Charm 20 for 5 s | Touch | 30 | 41 | 1,200 |
| [IP2+] Medusa's Gaze | Paralyze for 30 s, area 50 | Target | 150 | 101 | 6,000 |
| [IPT1] Paralysis | Paralyze for 25 s | Touch | 50 | 51 | 2,000 |
| [IRC&] Rally Beast | Rally Creature 85 for 30 s, area 10 + Restore Fatigue 5 for 30 s, area 10 | Target | 15 | 34 | 600 |
| [IRC&] Rally Creature | Rally Creature 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 400 |
| [IRH&] Rally Humanoid | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Target | 10 | 31 | 400 |
| [IRHT&] Rallying Touch | Rally Humanoid 85 for 30 s + Restore Fatigue 5 for 30 s | Touch | 5 | 29 | 200 |
| [ISN1+] Earwig | Sound 10-15% for 30 s, area 25 | Target | 2 | 27 | 80 |
| [ISN1] Noise | Sound 15-20% for 30 s | Target | 2 | 27 | 80 |
| [ISN2+] Cruel Earwig | Sound 20-25% for 30 s, area 30 | Target | 5 | 29 | 200 |
| [ISN2] Cruel Noise | Sound 25-30% for 30 s | Target | 5 | 29 | 200 |
| [ISN3+] Dire Earwig | Sound 30-35% for 30 s, area 35 | Target | 10 | 31 | 400 |
| [ISN3] Dire Noise | Sound 35-40% for 30 s | Target | 10 | 31 | 400 |
| [ISN?+] Wild Earwig | Sound 5-50% for 30 s, area 27 | Target | 5 | 29 | 200 |
| [ISS1] Silence | Silence for 10 s | Target | 15 | 34 | 600 |
| [ISS2] Far Silence | Silence for 20 s | Target | 30 | 41 | 1,200 |

## Mysticism (46)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [MAAT] Absorb Agility | Absorb Agility 20 for 60 s | Touch | 30 | 41 | 1,200 |
| [MAD] Absorb Speed | Absorb Speed 20 for 60 s | Target | 40 | 46 | 1,600 |
| [MADT] Absorb Speed | Absorb Speed 20 for 60 s | Touch | 30 | 41 | 1,200 |
| [MAET] Absorb Endurance | Absorb Endurance 20 for 60 s | Touch | 30 | 41 | 1,200 |
| [MAIT] Absorb Intelligence | Absorb Intelligence 20 for 60 s | Touch | 30 | 41 | 1,200 |
| [MALT] Absorb Luck | Absorb Luck 20 for 60 s | Touch | 30 | 41 | 1,200 |
| [MAP] Absorb Personality | Absorb Personality 20 for 60 s | Target | 40 | 46 | 1,600 |
| [MAPT] Absorb Personality | Absorb Personality 20 for 60 s | Touch | 30 | 41 | 1,200 |
| [MAS] Absorb Strength | Absorb Strength 20 for 60 s | Target | 40 | 46 | 1,600 |
| [MAST] Absorb Strength | Absorb Strength 20 for 60 s | Touch | 30 | 41 | 1,200 |
| [MAW] Crimson Despair | Absorb Willpower 30 for 60 s | Target | 65 | 59 | 2,600 |
| [MAWT] Absorb Willpower | Absorb Willpower 20 for 60 s | Touch | 30 | 41 | 1,200 |
| [MBF] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Target | 25 | 39 | 1,000 |
| [MBFT&] Energy Leech | Absorb Fatigue 5-10 for 30 s + Absorb Magicka 1 for 30 s | Touch | 35 | 44 | 1,400 |
| [MBFT] Absorb Fatigue | Absorb Fatigue 5-20 for 30 s | Touch | 15 | 34 | 600 |
| [MBH2] Absorb Health | Absorb Health 5-15 | Target | 125 | 89 | 5,000 |
| [MBHT1] Righteousness | Absorb Health 10 | Touch | 125 | 89 | 5,000 |
| [MBHT2] Absorb Health | Absorb Health 5-40 | Touch | 125 | 89 | 5,000 |
| [MBHT~] Blood Tithe | Absorb Health 5-25 | Touch | 125 | 89 | 5,000 |
| [MDC] Detect Creature | Detect Animal 150 for 5 s | Self | 3 | 28 | 120 |
| [MDE] Detect Enchantment | Detect Enchantment 150 for 5 s | Self | 4 | 28 | 160 |
| [MDK1] Tevral's Hawkshaw | Detect Key 50 for 5 s | Self | 1 | 27 | 40 |
| [MDK2] Detect Key | Detect Key 150 for 5 s | Self | 2 | 27 | 80 |
| [MN1] Almalexia's Grace | Dispel 50% | Self | 5 | 29 | 200 |
| [MN2] Dispel | Dispel 100% | Self | 10 | 31 | 400 |
| [MNR1] Purge Magic | Dispel 50% | Target | 5 | 29 | 200 |
| [MOT] Soul Trap | Soul Trap for 30 s | Touch | 2 | 27 | 80 |
| [MP] Demoralize Humanoid | Demoralize Humanoid 85 for 10 s | Target | 20 | 36 | 800 |
| [MPT] Demoralizing Touch | Demoralize Humanoid 85 for 10 s | Touch | 15 | 34 | 600 |
| [MSA1] Spell Absorption | Spell Absorption 3% for 300 s | Self | 2 | 27 | 80 |
| [MSA2] Vivec's Feast | Spell Absorption 5% for 300 s | Self | 5 | 29 | 200 |
| [MSA3] Weak Spelldrinker | Spell Absorption 8% for 300 s | Self | 10 | 31 | 400 |
| [MSA4] Strong Spelldrinker | Spell Absorption 10% for 300 s | Self | 20 | 36 | 800 |
| [MSA5] Tranasa's Spelltrap | Spell Absorption 13% for 300 s | Self | 50 | 51 | 2,000 |
| [MSA?] Wild Spelldrinker | Spell Absorption 1-8% for 300 s | Self | 5 | 29 | 200 |
| [MSF1] Sotha's Mirror | Reflect 3% for 300 s | Self | 2 | 27 | 80 |
| [MSF2] Reflect | Reflect 5% for 300 s | Self | 5 | 29 | 200 |
| [MSF3] Strong Reflect | Reflect 8% for 300 s | Self | 10 | 31 | 400 |
| [MSF4] Shalidor's Mirror | Reflect 10% for 300 s | Self | 20 | 36 | 800 |
| [MSF5] Llivam's Reversal | Reflect 13% for 300 s | Self | 50 | 51 | 2,000 |
| [MSF?] Wild Reflect | Reflect 1-8% for 300 s | Self | 5 | 29 | 200 |
| [MT] Telekinesis | Telekinesis 25 for 5 s | Self | 4 | 28 | 160 |
| [MVA] Almsivi Intervention | Almsivi Intervention | Self | 10 | 31 | 400 |
| [MVD] Divine Intervention | Divine Intervention | Self | 10 | 31 | 400 |
| [MVL] Recall | Recall | Self | 20 | 36 | 800 |
| [MVM] Mark | Mark | Self | 20 | 36 | 800 |

## Restoration (121)

| Spell | Effect | Range | Magicka | Skill | Gold |
| --- | --- | --- | --- | --- | --- |
| [RAA] Restore Agility | Restore Agility 50 | Self | 5 | 29 | 200 |
| [RAD] Restore Speed | Restore Speed 50 | Self | 5 | 29 | 200 |
| [RAE] Restore Endurance | Restore Endurance 50 | Self | 5 | 29 | 200 |
| [RAI] Restore Intelligence | Restore Intelligence 50 | Self | 5 | 29 | 200 |
| [RAL] Restore Luck | Restore Luck 50 | Self | 5 | 29 | 200 |
| [RAP] Restore Personality | Restore Personality 50 | Self | 5 | 29 | 200 |
| [RAS] Restore Strength | Restore Strength 50 | Self | 5 | 29 | 200 |
| [RAW] Restore Willpower | Restore Willpower 50 | Self | 5 | 29 | 200 |
| [RCB1] Cure Blight Disease | Cure Blight Disease | Self | 50 | 51 | 2,000 |
| [RCB2&] Vivec's Tears | Cure Blight Disease + Resist Blight Disease 70% for 600 s | Self | 55 | 54 | 2,200 |
| [RCC1] Cure Common Disease | Cure Common Disease | Self | 10 | 31 | 400 |
| [RCC2&] Rilm's Cure | Cure Common Disease + Resist Common Disease 50% for 600 s | Self | 12 | 32 | 480 |
| [RCCR2] Cure Disease Victim | Cure Common Disease | Target | 15 | 34 | 600 |
| [RCCT1] Cure Disease on Other | Cure Common Disease | Touch | 10 | 31 | 400 |
| [RCCT3&] Rilm's Gift | Cure Common Disease + Cure Blight Disease | Touch | 60 | 56 | 2,400 |
| [RCP1] Cure Poison | Cure Poison | Self | 3 | 28 | 120 |
| [RCP2&] Balyna's Antidote | Cure Poison + Resist Poison 50% for 300 s | Self | 5 | 29 | 200 |
| [RCP3&] Panacea | Cure Poison + Cure Common Disease + Cure Blight Disease | Self | 60 | 56 | 2,400 |
| [RCPT1] Seryn's Gift | Cure Poison | Touch | 3 | 28 | 120 |
| [RDB1] Vivec's Mercy | Resist Blight Disease 70% for 600 s | Self | 3 | 28 | 120 |
| [RDB2^] Shield of the Armiger | Resist Blight Disease 95% for 600 s | Self | 20 | 36 | 800 |
| [RDB?] Poet's Whim | Resist Blight Disease 50-85% for 600 s | Self | 3 | 28 | 120 |
| [RDC1] Resist Common Disease | Resist Common Disease 50% for 600 s | Self | 3 | 28 | 120 |
| [RDC2] Seryn's Blessing | Resist Common Disease 70% for 600 s | Self | 4 | 28 | 160 |
| [RDC3^] Great Resist Disease | Resist Common Disease 95% for 600 s | Self | 10 | 31 | 400 |
| [RDC?] Variable Resist Disease | Resist Common Disease 50-85% for 600 s | Self | 4 | 28 | 160 |
| [RDO1] Strong Resist Corprus | Resist Corprus 45% for 600 s | Self | 50 | 51 | 2,000 |
| [RDO2] Great Resist Corprus | Resist Corprus 75% for 600 s | Self | 75 | 64 | 3,000 |
| [RDO?] Variable Resist Corprus | Resist Corprus 35-70% for 60 s | Self | 39 | 46 | 1,560 |
| [REF1] Vigor | Fortify Fatigue 200 for 300 s | Self | 10 | 31 | 400 |
| [REF2] Enrichment | Fortify Fatigue 300 for 300 s | Self | 15 | 34 | 600 |
| [REF3] Daedric Fatigue | Fortify Fatigue 500 for 300 s | Self | 30 | 41 | 1,200 |
| [REH1] Vitality | Fortify Health 25 for 300 s | Self | 15 | 34 | 600 |
| [REH2] Blood Gift | Fortify Health 50 for 300 s | Self | 40 | 46 | 1,600 |
| [REH3] Daedric Health | Fortify Health 100 for 300 s | Self | 90 | 71 | 3,600 |
| [REM] Powerwell | Fortify Magicka 50 for 300 s | Self | 25 | 39 | 1,000 |
| [RFA] Nimbleness | Fortify Agility 10 for 300 s | Self | 25 | 39 | 1,000 |
| [RFD1] Quicksilver | Fortify Speed 40 for 300 s | Self | 25 | 39 | 1,000 |
| [RFD2] Feet of Notorgo | Fortify Speed 80 for 300 s | Self | 50 | 51 | 2,000 |
| [RFE] Fortitude | Fortify Endurance 10 for 300 s | Self | 25 | 39 | 1,000 |
| [RFI] Wisdom | Fortify Intelligence 10 for 300 s | Self | 25 | 39 | 1,000 |
| [RFL1] Turn of the Wheel | Fortify Luck 5-20 for 60 s | Self | 20 | 36 | 800 |
| [RFL2] Jack of Trades | Fortify Luck 10 for 300 s | Self | 25 | 39 | 1,000 |
| [RFP1] Charisma | Fortify Personality 10 for 300 s | Self | 25 | 39 | 1,000 |
| [RFP2] Zenithar's Gospel | Fortify Personality 20 for 300 s | Self | 50 | 51 | 2,000 |
| [RFS1] Troll Strength | Fortify Strength 10 for 300 s | Self | 25 | 39 | 1,000 |
| [RFS2] Orc Strength | Fortify Strength 20 for 300 s | Self | 50 | 51 | 2,000 |
| [RFW2] Iron Will | Fortify Willpower 10 for 300 s | Self | 25 | 39 | 1,000 |
| [RFW3] Daedric Willpower | Fortify Willpower 20 for 300 s | Self | 50 | 51 | 2,000 |
| [RFX1] Divine Aid | Fortify Willpower 5 for 300 s + Fortify Luck 5 for 300 s | Self | 10 | 31 | 400 |
| [RGA1] Fortify Alchemy | Fortify Alchemy 5 for 300 s | Self | 20 | 36 | 800 |
| [RGA2] Sublime Wisdom | Fortify Alchemy 10 for 300 s | Self | 40 | 46 | 1,600 |
| [RGA3] Sublime Wisdom | Fortify Alchemy 20 for 300 s | Self | 80 | 66 | 3,200 |
| [RGD] Red Wisdom | Fortify Destruction 20 for 300 s | Self | 80 | 66 | 3,200 |
| [RGD~] Assured Red Wisdom | Fortify Destruction 5 for 600 s | Self | 25 | 39 | 1,000 |
| [RGE1] Fortify Restoration | Fortify Restoration 5 for 300 s | Self | 20 | 36 | 800 |
| [RGE2] Green Wisdom | Fortify Restoration 10 for 300 s | Self | 40 | 46 | 1,600 |
| [RGE3] Green Wisdom | Fortify Restoration 20 for 300 s | Self | 80 | 66 | 3,200 |
| [RGI1] Fortify Illusion | Fortify Illusion 5 for 300 s | Self | 20 | 36 | 800 |
| [RGI2] Silver Wisdom | Fortify Illusion 10 for 300 s | Self | 40 | 46 | 1,600 |
| [RGI3] Silver Wisdom | Fortify Illusion 20 for 300 s | Self | 80 | 66 | 3,200 |
| [RGJ] Transcendant Wisdom | Fortify Conjuration 20 for 300 s | Self | 80 | 66 | 3,200 |
| [RGL1] Fortify Alteration | Fortify Alteration 5 for 300 s | Self | 20 | 36 | 800 |
| [RGL2] Golden Wisdom | Fortify Alteration 10 for 300 s | Self | 40 | 46 | 1,600 |
| [RGL3] Golden Wisdom | Fortify Alteration 20 for 300 s | Self | 80 | 66 | 3,200 |
| [RGM1] Fortify Mysticism | Fortify Mysticism 5 for 300 s | Self | 20 | 36 | 800 |
| [RGM2] Unseen Wisdom | Fortify Mysticism 10 for 300 s | Self | 40 | 46 | 1,600 |
| [RGM3] Unseen Wisdom | Fortify Mysticism 20 for 300 s | Self | 80 | 66 | 3,200 |
| [RGM~] Assured Unseen Wisdom | Fortify Mysticism 5 for 600 s | Self | 25 | 39 | 1,000 |
| [RGU1] Fortify Unarmored | Fortify Unarmored 5 for 300 s | Self | 20 | 36 | 800 |
| [RGU2] Fluid Evasion | Fortify Unarmored 10 for 300 s | Self | 40 | 46 | 1,600 |
| [RGU3] Fluid Evasion | Fortify Unarmored 20 for 300 s | Self | 80 | 66 | 3,200 |
| [RMF1] Resist Fire | Resist Fire 20% for 300 s | Self | 3 | 28 | 120 |
| [RMF2] Strong Resist Fire | Resist Fire 30% for 300 s | Self | 20 | 36 | 800 |
| [RMF3] Great Resist Fire | Resist Fire 40% for 300 s | Self | 30 | 41 | 1,200 |
| [RMF?] Variable Resist Fire | Resist Fire 25-50% for 30 s | Self | 3 | 28 | 120 |
| [RMF^] Flameguard | Resist Fire 95% for 5 s | Self | 7 | 30 | 280 |
| [RMI1] Resist Frost | Resist Frost 20% for 300 s | Self | 3 | 28 | 120 |
| [RMI2] Strong Resist Frost | Resist Frost 30% for 300 s | Self | 20 | 36 | 800 |
| [RMI3] Great Resist Frost | Resist Frost 40% for 300 s | Self | 30 | 41 | 1,200 |
| [RMI?] Variable Resist Frost | Resist Frost 25-50% for 30 s | Self | 3 | 28 | 120 |
| [RMI^] Frostguard | Resist Frost 95% for 5 s | Self | 7 | 30 | 280 |
| [RMM1] Resist Magicka | Resist Magicka 10% for 300 s | Self | 3 | 28 | 120 |
| [RMM2] Strong Resist Magicka | Resist Magicka 15% for 300 s | Self | 15 | 34 | 600 |
| [RMM3] Great Resist Magicka | Resist Magicka 20% for 300 s | Self | 25 | 39 | 1,000 |
| [RMM?] Variable Resist Magicka | Resist Magicka 5-45% for 30 s | Self | 4 | 28 | 160 |
| [RMM^] Magickguard | Resist Magicka 95% for 5 s | Self | 4 | 28 | 160 |
| [RMP1] Resist Poison | Resist Poison 30% for 600 s | Self | 3 | 28 | 120 |
| [RMP2] Strong Resist Poison | Resist Poison 40% for 600 s | Self | 4 | 28 | 160 |
| [RMP3] Greater Resist Poison | Resist Poison 55% for 600 s | Self | 10 | 31 | 400 |
| [RMP?] Variable Resist Poison | Resist Poison 25-95% for 30 s | Self | 4 | 28 | 160 |
| [RMP^] Poisonguard | Resist Poison 95% for 5 s | Self | 3 | 28 | 120 |
| [RMS1] Resist Shock | Resist Shock 20% for 300 s | Self | 3 | 28 | 120 |
| [RMS2] Strong Resist Shock | Resist Shock 30% for 300 s | Self | 20 | 36 | 800 |
| [RMS3] Great Resist Shock | Resist Shock 40% for 300 s | Self | 30 | 41 | 1,200 |
| [RMS?] Variable Resist Shock | Resist Shock 25-50% for 30 s | Self | 3 | 28 | 120 |
| [RMS^] Shockguard | Resist Shock 95% for 5 s | Self | 7 | 30 | 280 |
| [RP1] Free Action | Resist Paralysis 50% for 300 s | Self | 3 | 28 | 120 |
| [RP2^] Resist Paralysis | Resist Paralysis 100% for 300 s | Self | 40 | 46 | 1,600 |
| [RRF1] Catch Breath | Restore Fatigue 25-75 for 2 s | Self | 2 | 27 | 80 |
| [RRF2] Rest of St. Merris | Restore Fatigue 80-140 | Self | 4 | 28 | 160 |
| [RRF2] Stamina | Restore Fatigue 1 for 300 s | Self | 9 | 31 | 360 |
| [RRF3] Second Wind | Restore Fatigue 45-80 for 5 s | Self | 8 | 30 | 320 |
| [RRF3] Tireless | Restore Fatigue 3 for 300 s | Self | 25 | 39 | 1,000 |
| [RRF3] Vigor Surge | Restore Fatigue 95-154 for 2 s | Self | 8 | 30 | 320 |
| [RRF4] Endless March | Restore Fatigue 5 for 300 s | Self | 75 | 64 | 3,000 |
| [RRF4] Resurgence Rush | Restore Fatigue 140-255 for 2 s | Self | 14 | 33 | 560 |
| [RRH1] Balyna's Effective Balm | Restore Health 8-22 | Self | 3 | 28 | 120 |
| [RRH1] Balyna's Perfect Balm | Restore Health 5-30 | Self | 4 | 28 | 160 |
| [RRH1] Balyna's Soothing Balm | Restore Health 5-12 | Self | 2 | 27 | 80 |
| [RRH1] Mother's Kiss | Restore Health 15-20 | Self | 4 | 28 | 160 |
| [RRH1] Veloth's Benison | Restore Health 15 | Self | 3 | 28 | 120 |
| [RRH1] Veloth's Grace | Restore Health 20 | Self | 5 | 29 | 200 |
| [RRH2] Hearth Heal | Restore Health 30-80 | Self | 13 | 33 | 520 |
| [RRH3] Greater Hearth Heal | Restore Health 60-140 | Self | 25 | 39 | 1,000 |
| [RRH3] Regenerate | Restore Health 1 for 300 s | Self | 40 | 46 | 1,600 |
| [RRH4] Rapid Regenerate | Restore Health 3 for 300 s | Self | 85 | 69 | 3,400 |
| [RRH4] Veloth's Mercy | Restore Health 150-250 | Self | 40 | 46 | 1,600 |
| [RRHR2] Healing Word | Restore Health 20-30 | Target | 20 | 36 | 800 |
| [RRHT1] Heal Companion | Restore Health 9-15 | Touch | 3 | 28 | 120 |
| [RRHT2] Great Heal Companion | Restore Health 6-45 | Touch | 6 | 29 | 240 |
