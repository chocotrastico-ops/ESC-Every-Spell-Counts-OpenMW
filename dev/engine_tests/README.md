# Engine tests

These tests start the real OpenMW 0.51 without a screen, load ESC and check what happens.

```sh
python3 dev/engine_tests/run.py --openmw OPENMW --data DATA --models MODELS          # all tests
python3 dev/engine_tests/run.py --openmw OPENMW --data DATA --models MODELS npcs     # one test
```

| Test | What it checks |
| --- | --- |
| `npcs` | All 1,939 auto-stat NPCs, with and without ESC: whoever sells spells may not lose a vanilla spell. With ESC, all 3,040 NPCs. The test works out from class, skill and magicka what `enemy_spells.lua` gives each auto-stat enemy, and they must know exactly that. They get a curse and five other spells before ESC sees them, as in an older save, and must lose them. Vampires and people whom a script hides at once are checked less strictly, because the test sees other stats than the script did. Everyone with Destruction as a class skill has a poison, enemies with hand-written lists know none of the spells that `enemy_spells.lua` takes away, creatures that know a spell of `enemyVersion` swap it too, only non-vendors with Restoration 20 or more know Bandit's Cure, the merchants of `merchant_spells.lua` have every spell of their lists, and somebody sells every spell of `docs/SPELLS.md`. With `--mods DIR --with Tamriel_Data.esm --with TR_Mainland.esm` it does the same for Tamriel Rebuilt. |
| `spells` | Every spell with a hand-set cost is applied to an NPC without an error, and the game shows ESC's names and which spells always succeed. Eight copies of each creature that ESC changes have the magicka for every spell they know. |
| `effects` | On people: Demoralize scares some fighters for its duration, Frenzy makes calm people attack, Crushing Burden pins and lets go, enemies cast Blind on a player with a weapon in hand, Vitality doesn't kill, Powerwell is a loan. |
| `scrolls` | The game shows ESC.json's names, prices and effects, and all 134 scrolls can be applied. It also shows ESC's price and weight for the antidotes. On people: Healing heals 63 to 108 in 3 seconds, Grey Death finishes the weak, Monden's Instigator provokes, Tevil's Peace stops fights, Feldram's Trepidation scares, Fader's Leaden Flesh pins, Tinur's Hoptoad jumps high. |
| `patches` | The patches for other mods with those mods' real plugins, one by one, the merged ones, and the separate ones together: the game shows their names, costs and effects, every spell can be applied, the changed creatures have the magicka for their spells, and the game doesn't start if a parent is missing. Needs `--mods`, a folder with those plugins; a patch whose mod isn't there is skipped. |

All tests take about three minutes on four cores. They are not part of CI, because they need the game's master files.

## What you need

- Linux with `xvfb` and Python 3.10+.
- `OPENMW`: the unpacked [OpenMW 0.51.0 Linux build](https://github.com/OpenMW/openmw/releases/tag/openmw-0.51.0).
- `DATA`: a folder with your own `Morrowind.esm`, `Tribunal.esm` and `Bloodmoon.esm`. Models and textures are not needed.
- `MODELS`: the `game_template/data` folder of the [OpenMW example suite](https://gitlab.com/OpenMW/example-suite). It gives people a body, so that they can walk.

## Limits

- With the example models, creatures don't move, so only people can be tested in action.
- The tests show that ESC works in the engine. They don't show that it is fun or fair.
- Rarely, a run crashes inside OpenMW (seen twice while making these tests, once without ESC loaded). The test then says that the game stopped. Run it again.
