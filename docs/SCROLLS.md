# The scrolls

The 108 scrolls ESC changes, with the new values. This list is made by `tools/make_spell_list.py` from the plugin itself, so don't edit it by hand. The rules behind the numbers are in [DESIGN.md](DESIGN.md), section 16.

- **vanilla** means that ESC leaves that part as it is in the original game.
- **Gold** is the base price. Haggling changes it, and you sell for about half.
- The other 26 scrolls are not in the plugin and stay fully vanilla.

## Healing (9)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| Healing | Restore Health 100 | Self | 100 |
| Vitality | Restore Health 2 for 100 s | Self | 100 |
| Restoration | Restore Health 2 for 100 s + Restore Magicka 1 for 100 s + Restore Fatigue 5 for 100 s | Self | vanilla |
| Warrior's Blessing | Restore Health 40-160 + Restore Fatigue 40-160 + Fortify Attack Bonus 10-30 for 60 s | Self | vanilla |
| Purity of Body | Cure Common Disease + Cure Blight Disease + Cure Poison + Restore Health 50 + Restore Fatigue 200 | Self | vanilla |
| The Argent Glow | Restore Fatigue 2 for 100 s + Restore Health 1 for 100 s + Restore Magicka 1 for 100 s | Self | 100 |
| Salen's Vivication | Cure Poison + Cure Common Disease + Resist Poison 75% for 600 s + Resist Paralysis 75% for 60 s | Self | vanilla |
| Vigor | Restore Fatigue 5 for 300 s | Self | 50 |
| Bloodfire | Restore Fatigue 10 for 60 s + Fortify Attack Bonus 10 for 60 s | Self | 60 |

## Escape and stealth (5)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| Invisibility | vanilla | vanilla | 100 |
| Breva's Averted Eyes | Invisibility for 30 s + Chameleon 30% for 60 s | Self | 120 |
| Windform | Invisibility for 10 s + Levitate 500 for 10 s + Slow Fall 1 for 20 s | Self | 150 |
| Uth's Hand of Heaven | vanilla | vanilla | 120 |
| Tinur's Hoptoad | Jump 40 for 300 s + Slow Fall 1 for 300 s | Self | 100 |

## Protection (16)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| The First Barrier | Shield 15 for 60 s | Self | 40 |
| The Second Barrier | Shield 20 for 60 s | Self | 50 |
| The Third Barrier | Shield 30 for 60 s | Self | 70 |
| The Fourth Barrier | Shield 40 for 60 s | Self | 90 |
| The Fifth Barrier | Shield 50 for 60 s | Self | 120 |
| The Sixth Barrier | Shield 60 for 60 s | Self | 150 |
| Flameguard | Resist Fire 75% for 60 s | Self | 80 |
| Frostguard | Resist Frost 75% for 60 s | Self | 80 |
| Shockguard | Resist Shock 75% for 60 s | Self | 80 |
| Selis' Fiery Ward | Fire Shield 50 for 60 s | Self | 80 |
| Radiya's Icy Mask | Frost Shield 50 for 60 s | Self | 80 |
| Stormward | Lightning Shield 50 for 60 s | Self | 80 |
| Tranasa's Spelltrap | vanilla | vanilla | 150 |
| Tranasa's Spellmire | vanilla | vanilla | 150 |
| Tranasa's Spelltwist | Reflect 30% for 30 s + Spell Absorption 30% for 30 s | Self | 150 |
| Radrene'sSpellBreaker | Dispel 100% | Self | 40 |

## Damage (12)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| Taldam's Scorcher | vanilla | vanilla | 50 |
| Drathis' Winter Guest | vanilla | vanilla | 50 |
| Inas' Chastening | vanilla | vanilla | 50 |
| Elemental Burst:Fire | vanilla | vanilla | 100 |
| Elemental Burst:Frost | vanilla | vanilla | 100 |
| Elemental Burst:Shock | vanilla | vanilla | 100 |
| Hellfire | vanilla | vanilla | 120 |
| The Black Storm | vanilla | vanilla | 120 |
| Grey Death | Drain Health 60 for 10 s | Target | 60 |
| Flamebane | Weakness To Fire 75% for 60 s | Target | 60 |
| Frostbane | Weakness To Frost 75% for 60 s | Target | 60 |
| Shockbane | Weakness To Shock 75% for 60 s | Target | 60 |

## Stopping an enemy (7)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| Sertises' Porphyry | vanilla | vanilla | 150 |
| Manarape | Absorb Magicka 5-15 for 10 s | Target | 120 |
| Fader's Leaden Flesh | Burden 400 for 10 s | Target | 60 |
| Elevram's Sty | Blind 60% for 30 s | Target | 60 |
| Baleful Suffering | Blind 30% for 30 s, area 10 + Burden 200 for 10 s, area 10 + Demoralize Creature 85 for 10 s, area 10 + Demoralize Humanoid 85 for 10 s, area 10 + Disintegrate Armor 10 for 5 s, area 10 + Disintegrate Weapon 10 for 5 s, area 10 | Target | 150 |
| Alvusia's Warping | Dispel 100% | Target | 60 |
| Corrupt Arcanix | Dispel 100%, area 10 + Damage Magicka 30, area 10 | Target | 100 |

## Minds (11)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| Feldram's Trepidation | Demoralize Humanoid 100 for 10 s | Target | 60 |
| Tendil's Trembling | Demoralize Creature 85 for 10 s, area 15 + Demoralize Humanoid 85 for 10 s, area 15 | Target | 100 |
| Dedres' Masterful Eye | Calm Creature 85 for 10 s, area 20 | Target | 60 |
| Tevil's Peace | Calm Humanoid 85 for 10 s + Calm Creature 85 for 10 s | Target | 60 |
| Monden's Instigator | Frenzy Humanoid 85 for 10 s | Target | 40 |
| Gonar's Goad | Frenzy Creature 85 for 10 s + Blind 50% for 30 s | Target | 60 |
| Telvin's Courage | Rally Humanoid 85 for 60 s, area 15 + Rally Creature 85 for 60 s, area 15 + Fortify Attack Bonus 20 for 60 s, area 15 | Target | 60 |
| Tousu's Abiding Beast | Rally Creature 85 for 60 s + Restore Health 2 for 100 s | Touch | 60 |
| Didala's Knack | Charm 20 for 5 s | Touch | 40 |
| Vaermina's Promise | Charm 40 for 5 s | Touch | 100 |
| Lesser Domination | Command Creature 10 for 60 s + Command Humanoid 10 for 60 s | Target | 150 |

## Attributes: yourself (8)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| Savage Might | Fortify Strength 40 for 60 s | Self | 80 |
| The Dawn Sprite | Fortify Agility 40 for 60 s | Self | 80 |
| Celerity | Fortify Speed 100 for 60 s | Self | 80 |
| Heartwise | Fortify Personality 40 for 5 s | Self | 60 |
| Insight | Fortify Intelligence 40 for 60 s | Self | 80 |
| The Oathfast | Fortify Willpower 40 for 60 s + Resist Magicka 25% for 60 s | Self | 80 |
| The Gambler's Prayer | Fortify Luck 1-100 for 60 s | Self | 60 |
| Mageweal | Fortify Magicka 100 for 60 s | Self | 60 |

## Attributes: enemies (20)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| Grey Weakness | Drain Strength 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| Grey Mind | Drain Intelligence 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| Grey Despair | Drain Willpower 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| Grey Sloth | Drain Agility 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| Grey Scorn | Drain Personality 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| Grey Fate | Drain Luck 30 for 60 s + Drain Fatigue 100 for 60 s | Target | 60 |
| Red Weakness | Absorb Strength 30 for 60 s + Absorb Health 5 for 5 s | Touch | 100 |
| Red Mind | Absorb Intelligence 30 for 60 s + Absorb Health 5 for 5 s | Touch | 100 |
| Red Despair | Absorb Willpower 30 for 60 s + Absorb Health 5 for 5 s | Touch | 100 |
| Red Sloth | Absorb Agility 30 for 60 s + Absorb Health 5 for 5 s | Touch | 100 |
| Red Scorn | Absorb Personality 30 for 60 s + Absorb Health 5 for 5 s | Touch | 100 |
| Red Fate | Absorb Luck 30 for 60 s + Absorb Health 5 for 5 s | Touch | 100 |
| Black Weakness | Damage Strength 5 for 10 s + Damage Health 5 for 10 s | Touch | 100 |
| Black Mind | Damage Intelligence 5 for 10 s + Damage Health 5 for 10 s | Touch | 100 |
| Black Despair | Damage Willpower 5 for 10 s + Damage Health 5 for 10 s | Touch | 100 |
| Black Sloth | Damage Agility 5 for 10 s + Damage Health 5 for 10 s | Touch | 100 |
| Black Scorn | Damage Personality 5 for 10 s + Damage Health 5 for 10 s | Touch | 100 |
| Black Fate | Damage Luck 5 for 10 s + Damage Health 5 for 10 s | Touch | 100 |
| The Blood Thief | Absorb Agility 10-20 for 60 s + Absorb Endurance 10-20 for 60 s + Absorb Speed 10-20 for 60 s + Absorb Strength 10-20 for 60 s | Touch | 150 |
| The Mind Feeder | Absorb Intelligence 10-20 for 60 s + Absorb Luck 10-20 for 60 s + Absorb Personality 10-20 for 60 s + Absorb Willpower 10-20 for 60 s | Touch | 150 |

## Summoning and bound gear (4)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| Summon Skeleton | vanilla | vanilla | 60 |
| Summon Flame Atronach | vanilla | vanilla | 120 |
| Summon Frost Atronach | vanilla | vanilla | 140 |
| Lord Mhas' Vengeance | vanilla | vanilla | 120 |

## Everyday helpers (13)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| Ekash's Lock Splitter | vanilla | vanilla | 150 |
| Galmes' Seal | Lock 100, area 1 | Target | 40 |
| Fphyggi's Gem-Feeder | vanilla | vanilla | 40 |
| Daynar's Airy Bubble | Water Breathing for 300 s | Self | 60 |
| Selyn's Mist Slippers | Water Walking for 300 s | Self | 60 |
| Reynos' Fins | Swift Swim 50 for 300 s + Water Breathing for 300 s | Self | 80 |
| Ulm Juiceda's Feather | Feather 250 for 300 s | Self | 100 |
| Lliros' Glowing Eye | Night Eye 50 for 300 s | Self | 60 |
| Prince Ov's Brightbal | Light 50 for 300 s | Self | 60 |
| The Mage's Eye | Detect Enchantment 200 for 5 s | Self | 40 |
| Reynos' Beast Finder | Detect Animal 200 for 5 s | Self | 40 |
| Tevral's Hawkshaw | Detect Key 200 for 5 s | Self | 40 |
| Inasi's Mystic Finger | Telekinesis 50 for 5 s | Self | 40 |

## Exceptional (3)

| Scroll of | Effect | Range | Gold |
| --- | --- | --- | --- |
| The Ninth Barrier | Shield 100 for 60 s + Resist Fire 75% for 60 s + Resist Frost 75% for 60 s + Resist Shock 75% for 60 s + Poison 0-5 for 20 s | Self | vanilla |
| Greater Domination | Command Creature 20 for 60 s + Command Humanoid 20 for 60 s | Target | vanilla |
| Supreme Domination | Command Creature 50 for 60 s + Command Humanoid 50 for 60 s | Target | vanilla |
