# Engine tests

These tests start the real OpenMW 0.51 without a screen, load ESC and check what happens.

```sh
python3 dev/engine_tests/run.py --openmw OPENMW --data DATA --models MODELS          # all tests
python3 dev/engine_tests/run.py --openmw OPENMW --data DATA --models MODELS npcs     # one test
```

| Test | What it checks |
| --- | --- |
| `npcs` | All 1,939 auto-stat NPCs, with and without ESC: no NPC may lose a vanilla spell. |
| `spells` | Every spell with a hand-set cost is applied to an NPC without an error, and the game shows ESC's names. |
| `effects` | On people: Demoralize scares some fighters for its duration, Frenzy makes calm people attack, Crushing Burden pins and lets go, Vitality doesn't kill, Powerwell is a loan. |
| `scrolls` | The game shows ESC.json's names, prices and effects, and all 134 scrolls can be applied. On people: Healing heals 75 within a second, Grey Death finishes the weak, Monden's Instigator provokes, Tevil's Peace stops fights, Feldram's Trepidation scares, Fader's Leaden Flesh pins, Tinur's Hoptoad jumps high. |
| `devilish` | ESC, Devilish Elemental Spells and the patch between them: the spells have the names and magicka they should, hurt people at most as much as in ESC, burn on or linger once, and lightning jumps. Needs `--devilish`, the folder with that mod (3.6.8); skipped without it. |

All tests take about four minutes on four cores. They are not part of CI, because they need the game's master files.

## What you need

- Linux with `xvfb` and Python 3.10+.
- `OPENMW`: the unpacked [OpenMW 0.51.0 Linux build](https://github.com/OpenMW/openmw/releases/tag/openmw-0.51.0).
- `DATA`: a folder with your own `Morrowind.esm`, `Tribunal.esm` and `Bloodmoon.esm`. Models and textures are not needed.
- `MODELS`: the `game_template/data` folder of the [OpenMW example suite](https://gitlab.com/OpenMW/example-suite). It gives people a body, so that they can walk.

## Limits

- With the example models, creatures don't move, so only people can be tested in action.
- The tests show that ESC works in the engine. They don't show that it is fun or fair.
- Rarely, a run crashes inside OpenMW (seen twice while making these tests, once without ESC loaded). The test then says that the game stopped. Run it again.
