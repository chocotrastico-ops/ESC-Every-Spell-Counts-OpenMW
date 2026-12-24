# The scrolls

The 125 scrolls in the plugin, with the new values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md), section 16.

- **vanilla** means that ESC leaves that part as it is in the original game.
- **Gold** is the base price. Haggling changes it, and you sell for about half.
- The letters in front of each name are explained in [SPELLS.md](SPELLS.md#how-to-read-a-name). A number on a scroll means there is a weaker or stronger version.
- The other 9 scrolls are quest items and special finds. They are not in the plugin and stay fully vanilla, name included.

## Healing (12)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [RR] Healing | Restore Health 75 | Self | 50 |
| [RR] Vitality | Restore Health 2 for 100 s | Self | 100 |
| [RR&] Restoration | Restore Health 2 for 100 s + Restore Magicka 1 for 100 s + Restore Fatigue 5 for 100 s | Self | 152 |
| [RR&] Warrior's Blessing | Restore Health 40-160 + Restore Fatigue 40-160 + Fortify Attack Bonus 10-30 for 60 s | Self | 152 |
| [RC&] Purity of Body | Cure Common Disease + Cure Blight Disease + Cure Poison + Restore Health 50 + Restore Fatigue 200 | Self | 119 |
| [RE&] Argent Glow | Restore Fatigue 2 for 100 s + Restore Health 1 for 100 s + Restore Magicka 1 for 100 s | Self | 100 |
| [RP&] Salen's Vivication | Cure Poison + Cure Common Disease + Resist Poison 70% for 600 s + Resist Paralysis 50% for 60 s | Self | 101 |
| [RC] Daydene's Panacea | vanilla | vanilla | 40 |
| [RB] Daerir's Miracle | vanilla | vanilla | 80 |
| [RBR] Daerir's Blessing | vanilla | vanilla | 100 |
| [RE] Vigor | Restore Fatigue 2 for 300 s | Self | 50 |
| [RE&] Bloodfire | Restore Fatigue 10 for 60 s + Fortify Attack Bonus 10 for 60 s | Self | 60 |

## Escape and stealth (10)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [II] Invisibility | vanilla | vanilla | 100 |
| [II&] Breva's Averted Eyes | Invisibility for 30 s + Chameleon 30% for 60 s | Self | 120 |
| [IC] Golnara's Eye-Maze | vanilla | vanilla | 156 |
| [II&] Windform | Invisibility for 10 s + Levitate 500 for 10 s + Slow Fall 10 for 20 s | Self | 150 |
| [AL] Uth's Hand of Heaven | vanilla | vanilla | 120 |
| [AJ] Tinur's Hoptoad | Jump 20 for 300 s | Self | 60 |
| [MV] Divine Intervention | vanilla | vanilla | 63 |
| [MI] Almsivi Intervention | vanilla | vanilla | 63 |
| [MM] Mark | vanilla | vanilla | 85 |
| [ML] Leaguestep | vanilla | vanilla | 85 |

## Protection (16)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [AS2] First Barrier | Shield 15 for 60 s | Self | 40 |
| [AS3] Second Barrier | Shield 20 for 60 s | Self | 50 |
| [AS4] Third Barrier | Shield 30 for 60 s | Self | 70 |
| [AS5] Fourth Barrier | Shield 40 for 60 s | Self | 90 |
| [AS6] Fifth Barrier | Shield 50 for 60 s | Self | 120 |
| [AS7] Sixth Barrier | Shield 60 for 60 s | Self | 150 |
| [RH^] Flameguard | Resist Fire 95% for 30 s | Self | 80 |
| [RW^] Frostguard | Resist Frost 95% for 30 s | Self | 80 |
| [RZ^] Shockguard | Resist Shock 95% for 30 s | Self | 80 |
| [AH] Selis' Fiery Ward | Fire Shield 40 for 60 s | Self | 80 |
| [AC] Radiya's Icy Mask | Frost Shield 40 for 60 s | Self | 80 |
| [AZ] Stormward | Lightning Shield 40 for 60 s | Self | 80 |
| [MR] Tranasa's Spelltrap | vanilla | vanilla | 150 |
| [MS] Tranasa's Spellmire | vanilla | vanilla | 150 |
| [MR&] Tranasa's Spelltwist | Reflect 30% for 30 s + Spell Absorption 30% for 30 s | Self | 150 |
| [MD] Radrene's Spellbreaker | Dispel 100% | Self | 40 |

## Damage (16)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [DFT] Taldam's Scorcher | Fire Damage 35-60, area 5 + Fire Damage 1-2 for 5 s, area 5 | Touch | 50 |
| [DCT] Drathis' Winter Guest | Frost Damage 35-60, area 5 + Frost Damage 1-2 for 3 s, area 5 | Touch | 50 |
| [DST] Inas' Chastening | vanilla | vanilla | 50 |
| [DF] Elemental Burst: Fire | Fire Damage 40-65, area 15 + Fire Damage 2-3 for 5 s, area 15 | Target | 100 |
| [DC] Elemental Burst: Frost | Frost Damage 40-65, area 15 + Frost Damage 1-2 for 3 s, area 15 | Target | 100 |
| [DS] Elemental Burst: Shock | vanilla | vanilla | 100 |
| [DF&] Hellfire | Weakness To Fire 25% for 60 s, area 10 + Fire Damage 10-100, area 10 + Fire Damage 1-4 for 5 s, area 10 | Target | 120 |
| [DS&] Black Storm | Damage Magicka 20, area 10 + Shock Damage 5-50 for 2 s, area 10 + Shock Damage 0-12 for 5 s, area 10 | Target | 120 |
| [DC&] Illnea's Breath | Frost Damage 20-65, area 10 + Frost Damage 1-2 for 3 s, area 10 + Paralyze for 6 s, area 10 | Target | 158 |
| [DPT&] Drathis' Soulrot | Paralyze for 5 s + Poison 3 for 60 s + Damage Endurance 25 + Damage Willpower 25 | Touch | 162 |
| [DDT] Black Death | Damage Health 50-150 | Touch | 134 |
| [DH] Grey Death | Drain Health 60 for 10 s | Target | 60 |
| [MHT] Red Death | Absorb Health 25-125 | Touch | 112 |
| [DI] Flamebane | Weakness To Fire 50% for 60 s | Target | 60 |
| [DY] Frostbane | Weakness To Frost 50% for 60 s | Target | 60 |
| [DV] Shockbane | Weakness To Shock 50% for 60 s | Target | 60 |

## Stopping an enemy (9)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [IP1] Sertises' Porphyry | vanilla | vanilla | 150 |
| [IP2&] Psychic Prison | vanilla | vanilla | 261 |
| [IQ] Nerusi's Lockjaw | vanilla | vanilla | 112 |
| [MN] Manarape | Absorb Magicka 100 | Target | 120 |
| [AB] Fader's Leaden Flesh | Burden 400 for 10 s | Target | 60 |
| [IB] Elevram's Sty | Blind 20-60% for 30 s | Target | 40 |
| [IB&] Baleful Suffering | Blind 20% for 30 s, area 10 + Burden 200 for 10 s, area 10 + Demoralize Creature 85 for 10 s, area 10 + Demoralize Humanoid 85 for 10 s, area 10 + Disintegrate Armor 10-30, area 10 + Disintegrate Weapon 6-25, area 10 | Target | 150 |
| [MDR] Alvusia's Warping | Dispel 100% | Target | 60 |
| [MDR&] Corrupt Arcanix | Dispel 100%, area 10 + Damage Magicka 20, area 10 | Target | 100 |

## Minds (11)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [MP] Feldram's Trepidation | Demoralize Humanoid 85 for 10 s | Target | 60 |
| [ID&] Tendil's Trembling | Demoralize Creature 85 for 10 s, area 15 + Demoralize Humanoid 85 for 10 s, area 15 | Target | 100 |
| [IE+] Dedres' Masterful Eye | Calm Creature 85 for 10 s, area 20 | Target | 60 |
| [IK&] Tevil's Peace | Calm Humanoid 85 for 10 s + Calm Creature 85 for 10 s | Target | 60 |
| [IG] Monden's Instigator | Frenzy Humanoid 55 for 10 s | Target | 40 |
| [IF&] Gonar's Goad | Frenzy Creature 55 for 10 s + Blind 50% for 30 s | Target | 60 |
| [IR&] Telvin's Courage | Rally Humanoid 85 for 60 s, area 15 + Rally Creature 85 for 60 s, area 15 + Fortify Attack Bonus 25 for 60 s, area 15 | Target | 60 |
| [IYT&] Tousu's Abiding Beast | Rally Creature 85 for 60 s + Restore Health 2 for 100 s | Touch | 60 |
| [IMT1] Didala's Knack | Charm 20 for 5 s | Touch | 40 |
| [IMT2] Vaermina's Promise | Charm 40 for 5 s | Touch | 100 |
| [CC1&] Lesser Domination | Command Creature 10 for 60 s + Command Humanoid 10 for 60 s | Target | 150 |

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
| [RN] Mageweal | Fortify Magicka 100 for 60 s | Self | 60 |

## Attributes: enemies (20)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [DRS&] Grey Weakness | Drain Strength 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DRI&] Grey Mind | Drain Intelligence 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DRW&] Grey Despair | Drain Willpower 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DRA&] Grey Sloth | Drain Agility 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DRP&] Grey Scorn | Drain Personality 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
| [DRL&] Grey Fate | Drain Luck 30 for 60 s + Drain Fatigue 50 for 60 s | Target | 60 |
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
| [CB&] Lord Mhas' Vengeance | vanilla | vanilla | 120 |

## Everyday helpers (14)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [AOT1] Ondusi's Unhinging | vanilla | vanilla | 150 |
| [AO2] Ekash's Lock Splitter | vanilla | vanilla | 300 |
| [AK] Galmes' Seal | Lock 100, area 1 | Target | 40 |
| [MO] Fphyggi's Gem-Feeder | vanilla | vanilla | 40 |
| [AW] Daynar's Airy Bubble | Water Breathing for 300 s | Self | 30 |
| [AA] Selyn's Mist Slippers | Water Walking for 300 s | Self | 30 |
| [AM&] Reynos' Fins | Swift Swim 80 for 300 s + Water Breathing for 300 s | Self | 40 |
| [AF&] Ulm Juiceda's Feather | Feather 200 for 300 s + Jump 10 for 300 s | Self | 100 |
| [IN] Lliros' Glowing Eye | Night Eye 40 for 300 s | Self | 60 |
| [IL] Prince Ov's Brightball | Light 50 for 300 s | Self | 60 |
| [ME] Mage's Eye | Detect Enchantment 150 for 5 s | Self | 10 |
| [MC] Reynos' Beast Finder | Detect Animal 150 for 5 s | Self | 10 |
| [MK] Tevral's Hawkshaw | Detect Key 150 for 5 s | Self | 10 |
| [MT] Inasi's Mystic Finger | Telekinesis 25 for 5 s | Self | 20 |

## Exceptional (5)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [II&] Windwalker | vanilla | vanilla | 1,762 |
| [CS] Summon Golden Saint | vanilla | vanilla | 520 |
| [AS8&] Ninth Barrier | Shield 90 for 60 s + Resist Fire 75% for 60 s + Resist Frost 75% for 60 s + Resist Shock 75% for 60 s + Poison 1 for 60 s | Self | 662 |
| [CC2&] Greater Domination | Command Creature 20 for 60 s + Command Humanoid 20 for 60 s | Target | 789 |
| [CC3&] Supreme Domination | Command Creature 50 for 60 s + Command Humanoid 50 for 60 s | Target | 1,531 |
