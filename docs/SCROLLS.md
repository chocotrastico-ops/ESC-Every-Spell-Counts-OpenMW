# The scrolls

The 125 scrolls in the plugin, with the new values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md), section 16.

- **vanilla** means that ESC leaves that part as it is in the original game.
- **Gold** is the base price. Haggling changes it, and you sell for about half.
- The letters in front of each name are explained in [SPELLS.md](SPELLS.md#how-to-read-a-name). The number on a scroll is the tier of the spell it follows. Most scrolls are 10 to 25% stronger than that spell.
- The other 9 scrolls are quest items and special finds. They are not in the plugin and stay fully vanilla, name included.

## Healing (12)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [RRH2] Healing | Restore Health 21-36 for 3 s | Self | 25 |
| [RRH3] Vitality | Restore Health 2 for 100 s | Self | 100 |
| [RRH3&] Restoration | Restore Health 2 for 100 s + Restore Magicka 1 for 100 s + Restore Fatigue 5 for 100 s | Self | 150 |
| [RRH3&] Warrior's Blessing | Restore Health 40-160 + Restore Fatigue 40-160 + Fortify Attack Bonus 10-30 for 60 s | Self | 150 |
| [RCC&] Purity of Body | Cure Common Disease + Cure Blight Disease + Cure Poison + Restore Health 50 + Restore Fatigue 200 | Self | 120 |
| [RRF2&] Argent Glow | Restore Fatigue 2 for 100 s + Restore Health 1 for 100 s + Restore Magicka 1 for 100 s | Self | 100 |
| [RCP3&] Salen's Vivication | Cure Poison + Cure Common Disease + Resist Poison 70% for 600 s + Resist Paralysis 100% for 60 s | Self | 25 |
| [RCC2&] Daydene's Panacea | Cure Common Disease + Resist Common Disease 60% for 600 s | Self | 40 |
| [RCB2&] Daerir's Miracle | Cure Blight Disease + Resist Blight Disease 80% for 600 s | Self | 80 |
| [RCBR] Daerir's Blessing | vanilla | vanilla | 100 |
| [RRF2] Vigor | Restore Fatigue 2 for 300 s | Self | 50 |
| [RRF4&] Bloodfire | Restore Fatigue 10 for 60 s + Fortify Attack Bonus 10 for 60 s | Self | 60 |

## Escape and stealth (10)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [IHI2] Invisibility | vanilla | vanilla | 100 |
| [IHI2&] Breva's Averted Eyes | Invisibility for 30 s + Chameleon 30% for 60 s | Self | 120 |
| [IHC?] Golnara's Eye-Maze | vanilla | vanilla | 150 |
| [IHI1&] Windform | Invisibility for 10 s + Levitate 500 for 10 s + Slow Fall 10 for 20 s | Self | 150 |
| [AVL~] Uth's Hand of Heaven | Levitate 60 for 30 s | Self | 120 |
| [AVJ] Tinur's Hoptoad | Jump 10 for 300 s | Self | 60 |
| [MVD] Divine Intervention | vanilla | vanilla | 50 |
| [MVA] Almsivi Intervention | vanilla | vanilla | 50 |
| [MVM] Mark | vanilla | vanilla | 50 |
| [MVL] Leaguestep | vanilla | vanilla | 50 |

## Protection (16)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [AS2] First Barrier | Shield 11 for 60 s | Self | 6 |
| [AS3] Second Barrier | Shield 20 for 60 s | Self | 12 |
| [AS4] Third Barrier | Shield 30 for 60 s | Self | 18 |
| [AS5] Fourth Barrier | Shield 40 for 60 s | Self | 24 |
| [AS6] Fifth Barrier | Shield 50 for 60 s | Self | 35 |
| [AS7] Sixth Barrier | Shield 60 for 60 s | Self | 41 |
| [RMF^] Flameguard | Resist Fire 95% for 25 s | Self | 65 |
| [RMI^] Frostguard | Resist Frost 95% for 25 s | Self | 65 |
| [RMS^] Shockguard | Resist Shock 95% for 25 s | Self | 65 |
| [AEF3] Selis' Fiery Ward | Fire Shield 35 for 60 s | Self | 80 |
| [AEI3] Radiya's Icy Mask | Frost Shield 35 for 60 s | Self | 80 |
| [AES3] Stormward | Lightning Shield 35 for 60 s | Self | 80 |
| [MSF] Tranasa's Spelltrap | vanilla | vanilla | 150 |
| [MSA] Tranasa's Spellmire | vanilla | vanilla | 150 |
| [MSF&] Tranasa's Spelltwist | Reflect 30% for 30 s + Spell Absorption 30% for 30 s | Self | 150 |
| [MN2] Radrene's Spellbreaker | Dispel 100% | Self | 10 |

## Damage (16)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [DHFT2] Taldam's Scorcher | Fire Damage 30-60, area 5 + Fire Damage 1-2 for 5 s, area 5 | Touch | 25 |
| [DHIT2] Drathis' Winter Guest | Frost Damage 30-60, area 5 + Frost Damage 1-2 for 3 s, area 5 | Touch | 25 |
| [DHST2] Inas' Chastening | Shock Damage 25-50, area 5 | Touch | 25 |
| [DHF3+] Elemental Burst: Fire | Fire Damage 40-65, area 20 + Fire Damage 2-3 for 5 s, area 20 | Target | 100 |
| [DHI3+] Elemental Burst: Frost | Frost Damage 40-65, area 20 + Frost Damage 1-2 for 3 s, area 20 | Target | 100 |
| [DHS3+] Elemental Burst: Shock | Shock Damage 40-70, area 20 | Target | 100 |
| [DHF3&+] Hellfire | Weakness To Fire 25% for 60 s, area 20 + Fire Damage 10-100, area 20 + Fire Damage 1-4 for 5 s, area 20 | Target | 120 |
| [DHS3&] Black Storm | Damage Magicka 25-50, area 10 + Shock Damage 5-50 for 2 s, area 10 + Shock Damage 0-12 for 5 s, area 10 | Target | 150 |
| [DHI3&] Illnea's Breath | Frost Damage 20-65, area 10 + Frost Damage 1-2 for 3 s, area 10 + Paralyze for 6 s, area 10 | Target | 160 |
| [DHPT2&] Drathis' Soulrot | Paralyze for 5 s + Poison 3 for 60 s + Damage Endurance 25 + Damage Willpower 25 | Touch | 160 |
| [DHDT4] Black Death | Damage Health 85-170 | Touch | 140 |
| [DHE] Grey Death | Drain Health 60 for 10 s | Target | 60 |
| [MBHT2] Red Death | Absorb Health 25-125 | Touch | 120 |
| [DWF3] Flamebane | Weakness To Fire 200% for 30 s | Target | 50 |
| [DWI3] Frostbane | Weakness To Frost 200% for 30 s | Target | 50 |
| [DWS3] Shockbane | Weakness To Shock 200% for 30 s | Target | 50 |

## Stopping an enemy (9)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [IP2] Sertises' Porphyry | vanilla | vanilla | 150 |
| [IP2&] Psychic Prison | vanilla | vanilla | 260 |
| [ISS2] Nerusi's Lockjaw | vanilla | vanilla | 120 |
| [MBM] Manarape | Absorb Magicka 100 | Target | 120 |
| [AB3] Fader's Leaden Flesh | Burden 500 for 10 s | Target | 60 |
| [IB?] Elevram's Sty | Blind 10-90% for 30 s | Target | 40 |
| [IB&] Baleful Suffering | Blind 30% for 30 s, area 10 + Burden 250 for 10 s, area 10 + Demoralize Creature 85 for 10 s, area 10 + Demoralize Humanoid 85 for 10 s, area 10 + Disintegrate Armor 10-30, area 10 + Disintegrate Weapon 6-25, area 10 | Target | 150 |
| [MNR2] Alvusia's Warping | Dispel 100% | Target | 60 |
| [MNR2&] Corrupt Arcanix | Dispel 100%, area 10 + Damage Magicka 20, area 10 | Target | 100 |

## Minds (11)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [MP] Feldram's Trepidation | Demoralize Humanoid 85 for 10 s | Target | 60 |
| [ID&] Tendil's Trembling | Demoralize Creature 85 for 10 s, area 15 + Demoralize Humanoid 85 for 10 s, area 15 | Target | 100 |
| [ICC+] Dedres' Masterful Eye | Calm Creature 85 for 10 s, area 20 | Target | 60 |
| [ICH&] Tevil's Peace | Calm Humanoid 85 for 10 s + Calm Creature 85 for 10 s | Target | 60 |
| [IFH] Monden's Instigator | Frenzy Humanoid 55 for 10 s | Target | 40 |
| [IFC&] Gonar's Goad | Frenzy Creature 55 for 10 s + Blind 60% for 30 s | Target | 60 |
| [IRH&] Telvin's Courage | Rally Humanoid 85 for 60 s, area 15 + Rally Creature 85 for 60 s, area 15 + Fortify Attack Bonus 25 for 60 s, area 15 | Target | 60 |
| [IRCT&] Tousu's Abiding Beast | Rally Creature 85 for 60 s + Restore Health 2 for 100 s | Touch | 60 |
| [IMT2] Didala's Knack | Charm 25 for 5 s | Touch | 60 |
| [IMT3] Vaermina's Promise | Charm 40 for 5 s | Touch | 120 |
| [CCC1&] Lesser Domination | Command Creature 12 for 60 s + Command Humanoid 12 for 60 s | Target | 200 |

## Attributes: yourself (8)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [RFS2] Savage Might | Fortify Strength 40 for 60 s | Self | 80 |
| [RFA] Dawn Sprite | Fortify Agility 40 for 60 s | Self | 80 |
| [RFD1] Celerity | Fortify Speed 40 for 300 s | Self | 25 |
| [RFP2] Heartwise | Fortify Personality 40 for 5 s | Self | 60 |
| [RFI] Insight | Fortify Intelligence 40 for 60 s | Self | 80 |
| [RFW3&] Oathfast | Fortify Willpower 40 for 60 s + Resist Magicka 25% for 60 s | Self | 80 |
| [RFL?] Gambler's Prayer | Fortify Luck 5-80 for 60 s | Self | 60 |
| [REM] Mageweal | Fortify Magicka 100 for 60 s | Self | 60 |

## Attributes: enemies (20)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [DBS&] Grey Weakness | Drain Strength 35 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBI&] Grey Mind | Drain Intelligence 25 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBW1&] Grey Despair | Drain Willpower 50 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBA&] Grey Sloth | Drain Agility 50 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBP&] Grey Scorn | Drain Personality 25 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DBL&] Grey Fate | Drain Luck 50 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [MAST&] Red Weakness | Absorb Strength 25 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAIT&] Red Mind | Absorb Intelligence 25 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAWT&] Red Despair | Absorb Willpower 25 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAAT&] Red Sloth | Absorb Agility 25 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAPT&] Red Scorn | Absorb Personality 25 for 60 s + Absorb Health 25 | Touch | 100 |
| [MALT&] Red Fate | Absorb Luck 25 for 60 s + Absorb Health 25 | Touch | 100 |
| [DAST&] Black Weakness | Damage Strength 50 + Damage Health 50 | Touch | 100 |
| [DAIT&] Black Mind | Damage Intelligence 50 + Damage Health 50 | Touch | 100 |
| [DAWT&] Black Despair | Damage Willpower 50 + Damage Health 50 | Touch | 100 |
| [DAAT&] Black Sloth | Damage Agility 50 + Damage Health 50 | Touch | 100 |
| [DAPT&] Black Scorn | Damage Personality 50 + Damage Health 50 | Touch | 100 |
| [DALT&] Black Fate | Damage Luck 50 + Damage Health 50 | Touch | 100 |
| [MAXT] Blood Thief | Absorb Agility 25 for 60 s + Absorb Endurance 25 for 60 s + Absorb Speed 25 for 60 s + Absorb Strength 25 for 60 s | Touch | 150 |
| [MAXT] Mind Feeder | Absorb Intelligence 25 for 60 s + Absorb Luck 25 for 60 s + Absorb Personality 25 for 60 s + Absorb Willpower 25 for 60 s | Touch | 150 |

## Summoning and bound gear (4)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [CS] Summon Skeleton | vanilla | vanilla | 20 |
| [CS] Summon Flame Atronach | vanilla | vanilla | 120 |
| [CS] Summon Frost Atronach | vanilla | vanilla | 140 |
| [CBA&] Lord Mhas' Vengeance | vanilla | vanilla | 120 |

## Everyday helpers (14)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [AOT1] Ondusi's Unhinging | Open 25 | Touch | 18 |
| [AO3] Ekash's Lock Splitter | vanilla | vanilla | 300 |
| [AK] Galmes' Seal | Lock 5, area 1 | Target | 8 |
| [MO] Fphyggi's Gem-Feeder | vanilla | vanilla | 5 |
| [AWB2] Daynar's Airy Bubble | Water Breathing for 300 s | Self | 30 |
| [AWW] Selyn's Mist Slippers | Water Walking for 300 s | Self | 30 |
| [AWS2&] Reynos' Fins | Swift Swim 100 for 300 s + Water Breathing for 300 s | Self | 40 |
| [AF3&] Ulm Juiceda's Feather | Feather 350 for 300 s + Jump 10 for 300 s | Self | 150 |
| [ILN] Lliros' Glowing Eye | Night Eye 25 for 300 s | Self | 12 |
| [ILL] Prince Ov's Brightball | Light 25 for 300 s | Self | 8 |
| [MDE] Mage's Eye | Detect Enchantment 180 for 5 s | Self | 10 |
| [MDC] Reynos' Beast Finder | Detect Animal 180 for 5 s | Self | 10 |
| [MDK2] Tevral's Hawkshaw | Detect Key 180 for 5 s | Self | 10 |
| [MT] Inasi's Mystic Finger | Telekinesis 30 for 5 s | Self | 20 |

## Exceptional (5)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [IHI2&] Windwalker | vanilla | vanilla | 1,762 |
| [CS] Summon Golden Saint | vanilla | vanilla | 520 |
| [AS8&] Ninth Barrier | Shield 90 for 60 s + Resist Fire 75% for 60 s + Resist Frost 75% for 60 s + Resist Shock 75% for 60 s + Poison 1 for 60 s | Self | 662 |
| [CCC2&] Greater Domination | Command Creature 20 for 60 s + Command Humanoid 20 for 60 s | Target | 789 |
| [CCC3&] Supreme Domination | Command Creature 50 for 60 s + Command Humanoid 50 for 60 s | Target | 1,531 |
