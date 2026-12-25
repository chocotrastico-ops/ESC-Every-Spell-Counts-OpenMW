# Beware the Sixth House's spells with ESC's numbers

The 18 spells of the ash creatures, the Ash Vampires and Dagoth Ur, as they are in **ESC - Beware the Sixth House patch.ESP**. This list is made by `tools/build_patches.py`, so don't edit it by hand. The letters in front of each name are explained in [ESC's spell list](../../docs/SPELLS.md#how-to-read-a-name). Nobody sells these spells, so you only meet them in fights. The mod's strengths stay, unless a row says otherwise; ESC's durations go in where they fit.

## Numbers changed

| Spell | Effect | Range | Magicka | Why |
| --- | --- | --- | --- | --- |
| [DD&] Wrath of Araynys | Damage Health 50 (Target) + Damage Fatigue 40 (Target) + Damage Agility 30 (Target) + Damage Speed 20 (Target) + Dispel 50% (Self) | Mixed | 65 | The same ward as Hand of Araynys. 63 to 65 magicka. Cast by Dagoth Araynys, Dagoth Ur. |
| [DDT&] Hand of Araynys | Damage Health 50 (Touch) + Damage Fatigue 40 (Touch) + Damage Agility 30 (Touch) + Damage Speed 20 (Touch) + Dispel 50% (Self) | Mixed | 70 | The mod's readme calls Dispel his ward against your debuffs, but at 1 it works 1% of the time. 50 is ESC's first step. Cast by Dagoth Araynys. |
| [DD&] Wrath of Gilvoth | Damage Health 40 + Damage Fatigue 60 + Silence for 10 s + Weakness To Normal Weapons 40% for 10 s | Target | 65 | A weakness of 1 s did nothing. 10 s, as long as the Silence, so that he can cast it again. 63 to 65 magicka. Cast by Dagoth Gilvoth, Dagoth Ur. |
| [DH] Dagoth's Desire | Drain Health 15 for 30 s, area 5 | Target | 40 | Drains last 30 s in ESC. It still can't kill unless your health is that low. Cast by Ascended Sleeper, Dagoth Fandril, Dagoth Felmis and 10 more. |
| [DHT] Ash Feast | Drain Health 10-50 for 30 s | Touch | 5 | Remmy, 2026-12-24: the same as in ESC, 10-50 for 30 s and 5 magicka. Cast by Dagoth Aladus, Dagoth Baler, Dagoth Daynil and 19 more. |
| [DF&] Dagoth's Fury | Burden 100 for 15 s + Fire Damage 10-40 + Fire Damage 1-2 for 5 s | Target | 50 | Burden pins you, so ESC keeps it to 15 s. ESC's burn. Cast by Ascended Sleeper, Dagoth Fandril, Dagoth Felmis and 10 more. |
| [DF&] Wrath of Endus | Fire Damage 5-20 for 3 s, area 3 + Fire Damage 1-2 for 3 s, area 3 + Disintegrate Armor 300 for 3 s, area 3 + Disintegrate Weapon 300 for 3 s, area 3 | Target | 80 | ESC's burn, as short as the rest of the spell, so that they can cast it again. Cast by Dagoth Endus, Dagoth Ur. |
| [DFT&] Hand of Endus | Fire Damage 10-20 for 3 s + Fire Damage 1-2 for 3 s + Disintegrate Armor 300 for 3 s + Disintegrate Weapon 300 for 3 s | Touch | 80 | ESC's burn, as short as the rest of the spell, so that he can cast it again. Cast by Dagoth Endus. |

## Only the tag or the magicka changed

| Spell | Effect | Range | Magicka | Why |
| --- | --- | --- | --- | --- |
| [DT&] Wrath of Odros | Damage Fatigue 60 + Damage Agility 30 + Burden 150 for 50 s | Target | 60 | Tag only. Cast by Dagoth Odros, Dagoth Ur. |
| [DTT&] Hand of Odros | Damage Fatigue 60 + Damage Agility 30 + Burden 200 for 30 s | Touch | 80 | Tag only. Cast by Dagoth Odros. |
| [DT&] Wrath of Tureynul | Damage Fatigue 50 + Damage Strength 20-30 + Damage Endurance 20 + Shock Damage 10-30 for 3 s, area 3 | Target | 45 | Tag only. Cast by Dagoth Tureynul, Dagoth Ur. |
| [DTT&] Hand of Tureynul | Damage Fatigue 70 + Damage Strength 30 + Damage Endurance 30 + Shock Damage 10-30 | Touch | 60 | Tag only. Cast by Dagoth Tureynul. |
| [DD&] Wrath of Dagoth | Damage Health 10-50 for 3 s + Damage Fatigue 10-20 for 3 s + Damage Magicka 10-30 for 3 s + Damage Agility 1-10 + Damage Intelligence 1-10 + Damage Luck 1-10 + Damage Speed 1-10 + Damage Strength 1-10 | Target | 75 | Tag, and 73 to 75 magicka. Cast by Dagoth Ur. |
| [DDT&] Hand of Gilvoth | Damage Health 50 + Damage Fatigue 50 + Silence for 10 s | Touch | 70 | Tag only. Cast by Dagoth Gilvoth. |
| [IP!] Wrath of Vemyn | Paralyze for 10 s + Damage Fatigue 50 for 3 s + Absorb Strength 10-20 for 120 s | Target | 55 | Tag, and 53 to 55 magicka. Cast by Dagoth Ur, Dagoth Vemyn. |
| [IPT!] Hand of Vemyn | Paralyze for 10 s + Damage Fatigue 50-80 for 3 s + Absorb Strength 10-20 for 120 s | Touch | 60 | Tag only. Cast by Dagoth Vemyn. |
| [MHT&] Hand of Uthol | Weakness To Magicka 100% for 10 s + Absorb Agility 20-30 for 60 s + Absorb Health 40 + Absorb Magicka 40 | Touch | 50 | Tag only. Cast by Dagoth Uthol. |
| [MH&] Wrath of Uthol | Absorb Health 40 + Absorb Fatigue 40 + Absorb Magicka 40 | Target | 50 | Tag only. Cast by Dagoth Ur, Dagoth Uthol. |

## Creatures

Only what is listed here changes.

| Creature | ID | Change | Why |
| --- | --- | --- | --- |
| Dagoth Ralas | `dagoth ralas` | Intelligence 100 to 103 | His diseases drain a random amount of magicka, and some copies could not pay for Force Bolt. The smallest value that is always enough. |
| Dagoth Velos | `ash_ghoul_fgr` | also knows ash feast | He has no spell, also not in the mod. ESC gives him the one that the other ash ghouls know. |
| Dagoth Ganel | `ash_ghoul_ganel` | none | The mod's own version, which already knows Ash Feast. |
| Dagoth Mulyn | `ash_ghoul_mulyn` | none | The mod's own version, which already knows Ash Feast. |
