# The scrolls

The 125 scrolls in the plugin, with the new values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md), section 16.

- **vanilla** means that ESC leaves that part as it is in the original game.
- **Gold** is the base price. Haggling changes it, and you sell for about half.
- The letters in front of each name are explained in [SPELLS.md](SPELLS.md#how-to-read-a-name). A number on a scroll means there is a weaker or stronger version.
- The other 9 scrolls are quest items and special finds. They are not in the plugin and stay fully vanilla, name included.

## Healing (12)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [RRH] Healing | Restore Health 75 | Self | 50 |
| [RRH] Vitality | Restore Health 2 for 100 s | Self | 100 |
| [RRH&] Restoration | Restore Health 2 for 100 s + Restore Magicka 1 for 100 s + Restore Fatigue 5 for 100 s | Self | 152 |
| [RRH&] Warrior's Blessing | Restore Health 40-160 + Restore Fatigue 40-160 + Fortify Attack Bonus 10-30 for 60 s | Self | 152 |
| [RCC&] Purity of Body | Cure Common Disease + Cure Blight Disease + Cure Poison + Restore Health 50 + Restore Fatigue 200 | Self | 119 |
| [RRF&] Argent Glow | Restore Fatigue 2 for 100 s + Restore Health 1 for 100 s + Restore Magicka 1 for 100 s | Self | 100 |
| [RCP&] Salen's Vivication | Cure Poison + Cure Common Disease + Resist Poison 70% for 600 s + Resist Paralysis 50% for 60 s | Self | 101 |
| [RCC] Daydene's Panacea | vanilla | vanilla | 40 |
| [RCB] Daerir's Miracle | vanilla | vanilla | 80 |
| [RCBR] Daerir's Blessing | vanilla | vanilla | 100 |
| [RRF] Vigor | Restore Fatigue 2 for 300 s | Self | 50 |
| [RRF&] Bloodfire | Restore Fatigue 10 for 60 s + Fortify Attack Bonus 10 for 60 s | Self | 60 |

## Escape and stealth (10)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [IHI] Invisibility | vanilla | vanilla | 100 |
| [IHI&] Breva's Averted Eyes | Invisibility for 30 s + Chameleon 30% for 60 s | Self | 120 |
| [IHC] Golnara's Eye-Maze | vanilla | vanilla | 156 |
| [IHI&] Windform | Invisibility for 10 s + Levitate 500 for 10 s + Slow Fall 10 for 20 s | Self | 150 |
| [AVL] Uth's Hand of Heaven | vanilla | vanilla | 120 |
| [AVJ] Tinur's Hoptoad | Jump 20 for 300 s | Self | 60 |
| [MVD] Divine Intervention | vanilla | vanilla | 63 |
| [MVA] Almsivi Intervention | vanilla | vanilla | 63 |
| [MVM] Mark | vanilla | vanilla | 85 |
| [MVL] Leaguestep | vanilla | vanilla | 85 |

## Protection (16)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [AS2] First Barrier | Shield 10 for 60 s | Self | 40 |
| [AS3] Second Barrier | Shield 20 for 60 s | Self | 50 |
| [AS4] Third Barrier | Shield 30 for 60 s | Self | 70 |
| [AS5] Fourth Barrier | Shield 40 for 60 s | Self | 90 |
| [AS6] Fifth Barrier | Shield 50 for 60 s | Self | 120 |
| [AS7] Sixth Barrier | Shield 60 for 60 s | Self | 150 |
| [RMF^] Flameguard | Resist Fire 95% for 30 s | Self | 80 |
| [RMI^] Frostguard | Resist Frost 95% for 30 s | Self | 80 |
| [RMS^] Shockguard | Resist Shock 95% for 30 s | Self | 80 |
| [AEF] Selis' Fiery Ward | Fire Shield 40 for 60 s | Self | 80 |
| [AEI] Radiya's Icy Mask | Frost Shield 40 for 60 s | Self | 80 |
| [AES] Stormward | Lightning Shield 40 for 60 s | Self | 80 |
| [MSF] Tranasa's Spelltrap | vanilla | vanilla | 150 |
| [MSA] Tranasa's Spellmire | vanilla | vanilla | 150 |
| [MSF&] Tranasa's Spelltwist | Reflect 30% for 30 s + Spell Absorption 30% for 30 s | Self | 150 |
| [MN] Radrene's Spellbreaker | Dispel 100% | Self | 40 |

## Damage (16)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [DHFT] Taldam's Scorcher | Fire Damage 35-60, area 5 + Fire Damage 1-2 for 5 s, area 5 | Touch | 50 |
| [DHIT] Drathis' Winter Guest | Frost Damage 35-60, area 5 + Frost Damage 1-2 for 3 s, area 5 | Touch | 50 |
| [DHST] Inas' Chastening | vanilla | vanilla | 50 |
| [DHF] Elemental Burst: Fire | Fire Damage 40-65, area 15 + Fire Damage 2-3 for 5 s, area 15 | Target | 100 |
| [DHI] Elemental Burst: Frost | Frost Damage 40-65, area 15 + Frost Damage 1-2 for 3 s, area 15 | Target | 100 |
| [DHS] Elemental Burst: Shock | vanilla | vanilla | 100 |
| [DHF&] Hellfire | Weakness To Fire 25% for 60 s, area 10 + Fire Damage 10-100, area 10 + Fire Damage 1-4 for 5 s, area 10 | Target | 120 |
| [DHS&] Black Storm | Damage Magicka 20, area 10 + Shock Damage 5-50 for 2 s, area 10 + Shock Damage 0-12 for 5 s, area 10 | Target | 120 |
| [DHI&] Illnea's Breath | Frost Damage 20-65, area 10 + Frost Damage 1-2 for 3 s, area 10 + Paralyze for 6 s, area 10 | Target | 158 |
| [DHPT&] Drathis' Soulrot | Paralyze for 5 s + Poison 3 for 60 s + Damage Endurance 25 + Damage Willpower 25 | Touch | 162 |
| [DHDT] Black Death | Damage Health 50-150 | Touch | 134 |
| [DHE] Grey Death | Drain Health 60 for 10 s | Target | 60 |
| [MBHT] Red Death | Absorb Health 25-125 | Touch | 112 |
| [DWF] Flamebane | Weakness To Fire 50% for 60 s | Target | 60 |
| [DWI] Frostbane | Weakness To Frost 50% for 60 s | Target | 60 |
| [DWS] Shockbane | Weakness To Shock 50% for 60 s | Target | 60 |

## Stopping an enemy (9)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [IP1] Sertises' Porphyry | vanilla | vanilla | 150 |
| [IP2&] Psychic Prison | vanilla | vanilla | 261 |
| [ISS] Nerusi's Lockjaw | vanilla | vanilla | 112 |
| [MBM] Manarape | Absorb Magicka 100 | Target | 120 |
| [AB] Fader's Leaden Flesh | Burden 400 for 10 s | Target | 60 |
| [IB] Elevram's Sty | Blind 5-75% for 30 s | Target | 40 |
| [IB&] Baleful Suffering | Blind 25% for 30 s, area 10 + Burden 200 for 10 s, area 10 + Demoralize Creature 85 for 10 s, area 10 + Demoralize Humanoid 85 for 10 s, area 10 + Disintegrate Armor 10-30, area 10 + Disintegrate Weapon 6-25, area 10 | Target | 150 |
| [MNR] Alvusia's Warping | Dispel 100% | Target | 60 |
| [MNR&] Corrupt Arcanix | Dispel 100%, area 10 + Damage Magicka 20, area 10 | Target | 100 |

## Minds (11)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [MP] Feldram's Trepidation | Demoralize Humanoid 85 for 10 s | Target | 60 |
| [ID&] Tendil's Trembling | Demoralize Creature 85 for 10 s, area 15 + Demoralize Humanoid 85 for 10 s, area 15 | Target | 100 |
| [ICC+] Dedres' Masterful Eye | Calm Creature 85 for 10 s, area 20 | Target | 60 |
| [ICH&] Tevil's Peace | Calm Humanoid 85 for 10 s + Calm Creature 85 for 10 s | Target | 60 |
| [IFH] Monden's Instigator | Frenzy Humanoid 55 for 10 s | Target | 40 |
| [IFC&] Gonar's Goad | Frenzy Creature 55 for 10 s + Blind 50% for 30 s | Target | 60 |
| [IRH&] Telvin's Courage | Rally Humanoid 85 for 60 s, area 15 + Rally Creature 85 for 60 s, area 15 + Fortify Attack Bonus 25 for 60 s, area 15 | Target | 60 |
| [IRCT&] Tousu's Abiding Beast | Rally Creature 85 for 60 s + Restore Health 2 for 100 s | Touch | 60 |
| [IMT1] Didala's Knack | Charm 20 for 5 s | Touch | 40 |
| [IMT2] Vaermina's Promise | Charm 40 for 5 s | Touch | 100 |
| [CCC1&] Lesser Domination | Command Creature 10 for 60 s + Command Humanoid 10 for 60 s | Target | 150 |

## Attributes: yourself (8)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [RFS] Savage Might | Fortify Strength 40 for 60 s | Self | 80 |
| [RFA] Dawn Sprite | Fortify Agility 40 for 60 s | Self | 80 |
| [RFD] Celerity | Fortify Speed 50 for 60 s | Self | 60 |
| [RFP] Heartwise | Fortify Personality 40 for 5 s | Self | 60 |
| [RFI] Insight | Fortify Intelligence 40 for 60 s | Self | 80 |
| [RFW&] Oathfast | Fortify Willpower 40 for 60 s + Resist Magicka 20% for 60 s | Self | 80 |
| [RFL?] Gambler's Prayer | Fortify Luck 5-80 for 60 s | Self | 60 |
| [REM] Mageweal | Fortify Magicka 100 for 60 s | Self | 60 |

## Attributes: enemies (20)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [DBS&] Grey Weakness | Drain Strength 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBI&] Grey Mind | Drain Intelligence 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBW&] Grey Despair | Drain Willpower 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBA&] Grey Sloth | Drain Agility 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBP&] Grey Scorn | Drain Personality 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBL&] Grey Fate | Drain Luck 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [MAST&] Red Weakness | Absorb Strength 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAIT&] Red Mind | Absorb Intelligence 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAWT&] Red Despair | Absorb Willpower 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAAT&] Red Sloth | Absorb Agility 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAPT&] Red Scorn | Absorb Personality 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MALT&] Red Fate | Absorb Luck 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [DAST&] Black Weakness | Damage Strength 50 + Damage Health 50 | Touch | 100 |
| [DAIT&] Black Mind | Damage Intelligence 50 + Damage Health 50 | Touch | 100 |
| [DAWT&] Black Despair | Damage Willpower 50 + Damage Health 50 | Touch | 100 |
| [DAAT&] Black Sloth | Damage Agility 50 + Damage Health 50 | Touch | 100 |
| [DAPT&] Black Scorn | Damage Personality 50 + Damage Health 50 | Touch | 100 |
| [DALT&] Black Fate | Damage Luck 50 + Damage Health 50 | Touch | 100 |
| [MAXT] Blood Thief | Absorb Agility 20 for 60 s + Absorb Endurance 20 for 60 s + Absorb Speed 20 for 60 s + Absorb Strength 20 for 60 s | Touch | 150 |
| [MAXT] Mind Feeder | Absorb Intelligence 20 for 60 s + Absorb Luck 20 for 60 s + Absorb Personality 20 for 60 s + Absorb Willpower 20 for 60 s | Touch | 150 |

## Summoning and bound gear (4)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [CS] Summon Skeleton | vanilla | vanilla | 25 |
| [CS] Summon Flame Atronach | vanilla | vanilla | 120 |
| [CS] Summon Frost Atronach | vanilla | vanilla | 140 |
| [CBA&] Lord Mhas' Vengeance | vanilla | vanilla | 120 |

## Everyday helpers (14)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [AOT1] Ondusi's Unhinging | vanilla | vanilla | 150 |
| [AO2] Ekash's Lock Splitter | vanilla | vanilla | 300 |
| [AK] Galmes' Seal | Lock 100, area 1 | Target | 40 |
| [MO] Fphyggi's Gem-Feeder | vanilla | vanilla | 40 |
| [AWB] Daynar's Airy Bubble | Water Breathing for 300 s | Self | 30 |
| [AWW] Selyn's Mist Slippers | Water Walking for 300 s | Self | 30 |
| [AWS&] Reynos' Fins | Swift Swim 80 for 300 s + Water Breathing for 300 s | Self | 40 |
| [AF&] Ulm Juiceda's Feather | Feather 200 for 300 s + Jump 10 for 300 s | Self | 100 |
| [ILN] Lliros' Glowing Eye | Night Eye 40 for 300 s | Self | 60 |
| [ILL] Prince Ov's Brightball | Light 50 for 300 s | Self | 60 |
| [MDE] Mage's Eye | Detect Enchantment 150 for 5 s | Self | 10 |
| [MDC] Reynos' Beast Finder | Detect Animal 150 for 5 s | Self | 10 |
| [MDK] Tevral's Hawkshaw | Detect Key 150 for 5 s | Self | 10 |
| [MT] Inasi's Mystic Finger | Telekinesis 25 for 5 s | Self | 20 |

## Exceptional (5)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [IHI&] Windwalker | vanilla | vanilla | 1,762 |
| [CS] Summon Golden Saint | vanilla | vanilla | 520 |
| [AS8&] Ninth Barrier | Shield 90 for 60 s + Resist Fire 75% for 60 s + Resist Frost 75% for 60 s + Resist Shock 75% for 60 s + Poison 1 for 60 s | Self | 662 |
| [CCC2&] Greater Domination | Command Creature 20 for 60 s + Command Humanoid 20 for 60 s | Target | 789 |
| [CCC3&] Supreme Domination | Command Creature 50 for 60 s + Command Humanoid 50 for 60 s | Target | 1,531 |
