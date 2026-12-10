# Song 67: builds 5 and 6, against their predictions (songwriting session, 10 Dec 2026)

**Mantra.**
- **Engine checked:** 870, 899, 911, 912, 879 to 891, 913, 847 (song_from_lyric.py lines 352 to 368).
- **Goal:** the writer's design, written with the engine's own rhythm rules.
- **Mathematics first:** PREDICTION_build5.md and PREDICTION_build6.md were committed before each build.

**The cause of the clipped line ends.** The design route builds its spec without the default route's 4/4 rhythm bundle:
- 870's kept rests, without which 899 never draws the time to the next line from the kept;
- 911, 912, 879 to 891 and 913 (word weight), and 847.

So song 67 was written without the rules every other 4/4 song gets. Builds 5 and 6 set them in the song's runner, with the engine's own constants, and nothing hand-tuned.

| | build 4 | build 5 (870) | build 6 (the whole bundle) | rated songs |
|---|---|---|---|---|
| design met (summit 62 alone, doors 61, tag 45) | yes | yes | **yes** | |
| nines_parts_check | 6 of 6 | 6 of 6 | **6 of 6** | |
| LINE_END_HOLD | 0.196 | 0.283 | **0.370** (predicted ≥ 0.35: met) | 0.39 to 0.61 (V3 0.21) |
| median last note of a line | an eighth | 7.5 ticks | **a quarter** (predicted: met) | |
| lines ending on a quarter or more | 37% | 46% | **57%** | |
| STRESS_BEAT | 0.685 | 0.704 | 0.715 | |
| SUPPORT | 0.913 | 0.908 | 0.918 | |
| RETURN_KEPT | 0.583 | 0.583 | 0.583 | |
| PART_MOTION | 0.423 | 0.385 | **0.366** (below build 4's) | |
| nets | 0.824, 0.868 | 0.750, 0.756 | 0.804, 0.801 | |
| living | 638 | 653 | 744 | |

**Build 6 is the build.** The design is met, the line ends are at the rated songs' floor (just under the Gardener original's 0.39), and the stress placement is the best yet.

**Still low:** PART_MOTION (0.366) and RETURN_KEPT (0.583). PART_MOTION reads the arrangement: how often the parts change their figure. RETURN_KEPT reads how much of a returning section's tune is kept. Both are named in the test report, not hidden.

**For the maintainer:** the design route should set this bundle itself, as song_from_lyric does. run67_b6.py shows the keys.
