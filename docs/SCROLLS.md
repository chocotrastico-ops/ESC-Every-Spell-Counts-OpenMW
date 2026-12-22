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
| [RRHFM] Restoration | Restore Health 2 for 100 s + Restore Magicka 1 for 100 s + Restore Fatigue 5 for 100 s | Self | 152 |
| [RRHF] Warrior's Blessing | Restore Health 40-160 + Restore Fatigue 40-160 + Fortify Attack Bonus 10-30 for 60 s | Self | 152 |
| [RCPoDB] Purity of Body | Cure Common Disease + Cure Blight Disease + Cure Poison + Restore Health 50 + Restore Fatigue 200 | Self | 119 |
| [RRHFM] Argent Glow | Restore Fatigue 2 for 100 s + Restore Health 1 for 100 s + Restore Magicka 1 for 100 s | Self | 100 |
| [RCPoD] Salen's Vivication | Cure Poison + Cure Common Disease + Resist Poison 70% for 600 s + Resist Paralysis 50% for 60 s | Self | 101 |
| [RCD] Daydene's Panacea | vanilla | vanilla | 40 |
| [RCB] Daerir's Miracle | vanilla | vanilla | 80 |
| [RCBRA] Daerir's Blessing | vanilla | vanilla | 100 |
| [RRF] Vigor | Restore Fatigue 2 for 300 s | Self | 50 |
| [RRF] Bloodfire | Restore Fatigue 10 for 60 s + Fortify Attack Bonus 10 for 60 s | Self | 60 |

## Escape and stealth (10)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [II] Invisibility | vanilla | vanilla | 100 |
| [II] Breva's Averted Eyes | Invisibility for 30 s + Chameleon 30% for 60 s | Self | 120 |
| [ICh] Golnara's Eye-Maze | vanilla | vanilla | 156 |
| [II] Windform | Invisibility for 10 s + Levitate 500 for 10 s + Slow Fall 10 for 20 s | Self | 150 |
| [ALe] Uth's Hand of Heaven | vanilla | vanilla | 120 |
| [AJ] Tinur's Hoptoad | Jump 20 for 300 s | Self | 60 |
| [MI] Divine Intervention | vanilla | vanilla | 63 |
| [MI] Almsivi Intervention | vanilla | vanilla | 63 |
| [MM] Mark | vanilla | vanilla | 85 |
| [MRc] Leaguestep | vanilla | vanilla | 85 |

## Protection (16)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [ASh2] First Barrier | Shield 15 for 60 s | Self | 40 |
| [ASh3] Second Barrier | Shield 20 for 60 s | Self | 50 |
| [ASh4] Third Barrier | Shield 30 for 60 s | Self | 70 |
| [ASh5] Fourth Barrier | Shield 40 for 60 s | Self | 90 |
| [ASh6] Fifth Barrier | Shield 50 for 60 s | Self | 120 |
| [ASh7] Sixth Barrier | Shield 60 for 60 s | Self | 150 |
| [RRsFi] Flameguard | Resist Fire 95% for 30 s | Self | 80 |
| [RRsFr] Frostguard | Resist Frost 95% for 30 s | Self | 80 |
| [RRsS] Shockguard | Resist Shock 95% for 30 s | Self | 80 |
| [AShFi] Selis' Fiery Ward | Fire Shield 40 for 60 s | Self | 80 |
| [AShFr] Radiya's Icy Mask | Frost Shield 40 for 60 s | Self | 80 |
| [AShS] Stormward | Lightning Shield 40 for 60 s | Self | 80 |
| [MRf] Tranasa's Spelltrap | vanilla | vanilla | 150 |
| [MSa] Tranasa's Spellmire | vanilla | vanilla | 150 |
| [MRf] Tranasa's Spelltwist | Reflect 30% for 30 s + Spell Absorption 30% for 30 s | Self | 150 |
| [MDi] Radrene's Spellbreaker | Dispel 100% | Self | 40 |

## Damage (16)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [DFiTA] Taldam's Scorcher | Fire Damage 35-60, area 5 + Fire Damage 1-2 for 5 s, area 5 | Touch | 50 |
| [DFrTA] Drathis' Winter Guest | Frost Damage 35-60, area 5 + Frost Damage 1-2 for 3 s, area 5 | Touch | 50 |
| [DSTA] Inas' Chastening | vanilla | vanilla | 50 |
| [DFiA] Elemental Burst: Fire | Fire Damage 40-65, area 15 + Fire Damage 2-3 for 5 s, area 15 | Target | 100 |
| [DFrA] Elemental Burst: Frost | Frost Damage 40-65, area 15 + Frost Damage 1-2 for 3 s, area 15 | Target | 100 |
| [DSA] Elemental Burst: Shock | vanilla | vanilla | 100 |
| [DFiA] Hellfire | Weakness To Fire 25% for 60 s, area 10 + Fire Damage 10-100, area 10 + Fire Damage 1-4 for 5 s, area 10 | Target | 120 |
| [DSA] Black Storm | Damage Magicka 20, area 10 + Shock Damage 5-50 for 2 s, area 10 + Shock Damage 0-12 for 5 s, area 10 | Target | 120 |
| [DFrA] Illnea's Breath | Frost Damage 20-65, area 10 + Frost Damage 1-2 for 3 s, area 10 + Paralyze for 6 s, area 10 | Target | 158 |
| [DPoT] Drathis' Soulrot | Paralyze for 5 s + Poison 3 for 60 s + Damage Endurance 25 + Damage Willpower 25 | Touch | 162 |
| [DDaHT] Black Death | Damage Health 50-150 | Touch | 134 |
| [DDrH] Grey Death | Drain Health 60 for 10 s | Target | 60 |
| [MAHT] Red Death | Absorb Health 25-125 | Touch | 112 |
| [DWFi] Flamebane | Weakness To Fire 50% for 60 s | Target | 60 |
| [DWFr] Frostbane | Weakness To Frost 50% for 60 s | Target | 60 |
| [DWS] Shockbane | Weakness To Shock 50% for 60 s | Target | 60 |

## Stopping an enemy (9)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [IP1] Sertises' Porphyry | vanilla | vanilla | 150 |
| [IP2] Psychic Prison | vanilla | vanilla | 261 |
| [ISi] Nerusi's Lockjaw | vanilla | vanilla | 112 |
| [MAM] Manarape | Absorb Magicka 100 | Target | 120 |
| [AB] Fader's Leaden Flesh | Burden 400 for 10 s | Target | 60 |
| [IB] Elevram's Sty | Blind 20-60% for 30 s | Target | 40 |
| [IBA] Baleful Suffering | Blind 20% for 30 s, area 10 + Burden 200 for 10 s, area 10 + Demoralize Creature 85 for 10 s, area 10 + Demoralize Humanoid 85 for 10 s, area 10 + Disintegrate Armor 10-30, area 10 + Disintegrate Weapon 6-25, area 10 | Target | 150 |
| [MDiR] Alvusia's Warping | Dispel 100% | Target | 60 |
| [MDiRA] Corrupt Arcanix | Dispel 100%, area 10 + Damage Magicka 20, area 10 | Target | 100 |

## Minds (11)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [MDmHu] Feldram's Trepidation | Demoralize Humanoid 85 for 10 s | Target | 60 |
| [IDmHuCrA] Tendil's Trembling | Demoralize Creature 85 for 10 s, area 15 + Demoralize Humanoid 85 for 10 s, area 15 | Target | 100 |
| [ICaCrA] Dedres' Masterful Eye | Calm Creature 85 for 10 s, area 20 | Target | 60 |
| [ICaHuCr] Tevil's Peace | Calm Humanoid 85 for 10 s + Calm Creature 85 for 10 s | Target | 60 |
| [IFHu] Monden's Instigator | Frenzy Humanoid 55 for 10 s | Target | 40 |
| [IFCr] Gonar's Goad | Frenzy Creature 55 for 10 s + Blind 50% for 30 s | Target | 60 |
| [IRHuCrA] Telvin's Courage | Rally Humanoid 85 for 60 s, area 15 + Rally Creature 85 for 60 s, area 15 + Fortify Attack Bonus 25 for 60 s, area 15 | Target | 60 |
| [IRCrT] Tousu's Abiding Beast | Rally Creature 85 for 60 s + Restore Health 2 for 100 s | Touch | 60 |
| [ICmT1] Didala's Knack | Charm 20 for 5 s | Touch | 40 |
| [ICmT2] Vaermina's Promise | Charm 40 for 5 s | Touch | 100 |
| [CCHuCr1] Lesser Domination | Command Creature 10 for 60 s + Command Humanoid 10 for 60 s | Target | 150 |

## Attributes: yourself (8)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [RFStr] Savage Might | Fortify Strength 40 for 60 s | Self | 80 |
| [RFAgi] Dawn Sprite | Fortify Agility 40 for 60 s | Self | 80 |
| [RFSpd] Celerity | Fortify Speed 50 for 60 s | Self | 60 |
| [RFPer] Heartwise | Fortify Personality 40 for 5 s | Self | 60 |
| [RFInt] Insight | Fortify Intelligence 40 for 60 s | Self | 80 |
| [RFWil] Oathfast | Fortify Willpower 40 for 60 s + Resist Magicka 20% for 60 s | Self | 80 |
| [RFLuc] Gambler's Prayer | Fortify Luck 5-80 for 60 s | Self | 60 |
| [RFM] Mageweal | Fortify Magicka 100 for 60 s | Self | 60 |

## Attributes: enemies (20)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [DDrStrF] Grey Weakness | Drain Strength 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| [DDrIntF] Grey Mind | Drain Intelligence 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| [DDrWilF] Grey Despair | Drain Willpower 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| [DDrAgiF] Grey Sloth | Drain Agility 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| [DDrPerF] Grey Scorn | Drain Personality 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| [DDrLucF] Grey Fate | Drain Luck 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| [MAStrHT] Red Weakness | Absorb Strength 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAIntHT] Red Mind | Absorb Intelligence 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAWilHT] Red Despair | Absorb Willpower 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAAgiHT] Red Sloth | Absorb Agility 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MAPerHT] Red Scorn | Absorb Personality 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [MALucHT] Red Fate | Absorb Luck 30 for 60 s + Absorb Health 25 | Touch | 100 |
| [DDaStrHT] Black Weakness | Damage Strength 50 + Damage Health 50 | Touch | 100 |
| [DDaIntHT] Black Mind | Damage Intelligence 50 + Damage Health 50 | Touch | 100 |
| [DDaWilHT] Black Despair | Damage Willpower 50 + Damage Health 50 | Touch | 100 |
| [DDaAgiHT] Black Sloth | Damage Agility 50 + Damage Health 50 | Touch | 100 |
| [DDaPerHT] Black Scorn | Damage Personality 50 + Damage Health 50 | Touch | 100 |
| [DDaLucHT] Black Fate | Damage Luck 50 + Damage Health 50 | Touch | 100 |
| [MAAtrT] Blood Thief | Absorb Agility 20 for 60 s + Absorb Endurance 20 for 60 s + Absorb Speed 20 for 60 s + Absorb Strength 20 for 60 s | Touch | 150 |
| [MAAtrT] Mind Feeder | Absorb Intelligence 20 for 60 s + Absorb Luck 20 for 60 s + Absorb Personality 20 for 60 s + Absorb Willpower 20 for 60 s | Touch | 150 |

## Summoning and bound gear (4)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [CS] Summon Skeleton | vanilla | vanilla | 25 |
| [CS] Summon Flame Atronach | vanilla | vanilla | 120 |
| [CS] Summon Frost Atronach | vanilla | vanilla | 140 |
| [CBArWe] Lord Mhas' Vengeance | vanilla | vanilla | 120 |

## Everyday helpers (14)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [AOT1] Ondusi's Unhinging | vanilla | vanilla | 150 |
| [AO2] Ekash's Lock Splitter | vanilla | vanilla | 300 |
| [ALoA] Galmes' Seal | Lock 100, area 1 | Target | 40 |
| [MSo] Fphyggi's Gem-Feeder | vanilla | vanilla | 40 |
| [AWb] Daynar's Airy Bubble | Water Breathing for 300 s | Self | 30 |
| [AWw] Selyn's Mist Slippers | Water Walking for 300 s | Self | 30 |
| [ASw] Reynos' Fins | Swift Swim 80 for 300 s + Water Breathing for 300 s | Self | 40 |
| [AF] Ulm Juiceda's Feather | Feather 200 for 300 s + Jump 10 for 300 s | Self | 100 |
| [IN] Lliros' Glowing Eye | Night Eye 40 for 300 s | Self | 60 |
| [IL] Prince Ov's Brightball | Light 50 for 300 s | Self | 60 |
| [MDeE] Mage's Eye | Detect Enchantment 150 for 5 s | Self | 10 |
| [MDeCr] Reynos' Beast Finder | Detect Animal 150 for 5 s | Self | 10 |
| [MDeK] Tevral's Hawkshaw | Detect Key 150 for 5 s | Self | 10 |
| [MTe] Inasi's Mystic Finger | Telekinesis 25 for 5 s | Self | 20 |

## Exceptional (5)

| Scroll | Effect | Range | Gold |
| --- | --- | --- | --- |
| [II] Windwalker | vanilla | vanilla | 1,762 |
| [CS] Summon Golden Saint | vanilla | vanilla | 520 |
| [ASh8] Ninth Barrier | Shield 90 for 60 s + Resist Fire 75% for 60 s + Resist Frost 75% for 60 s + Resist Shock 75% for 60 s + Poison 1 for 60 s | Self | 662 |
| [CCHuCr2] Greater Domination | Command Creature 20 for 60 s + Command Humanoid 20 for 60 s | Target | 789 |
| [CCHuCr3] Supreme Domination | Command Creature 50 for 60 s + Command Humanoid 50 for 60 s | Target | 1,531 |
