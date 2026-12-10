# Song 67, build 6: predicted at 18:33 ET on 10 Dec 2026, before the build

**Mantra.**
- **Engine checked:** song_from_lyric.py lines 352 to 366 and 368. The default route sets this 4/4 bundle for every song: 911 (the stressed-on-the-beat floor), 912 (every kept two-bar rhythm on offer), 879 to 891 and 913 (word weight: place, the time a syllable is given, its last note, short stresses), and 847 (word pitch). The design route sets none of it. Build 5 added 870 alone.
- **Goal:** the writer's design, written with all the engine's own rhythm rules.
- **Mathematics first:** the predictions below come before the build.

**The change:** run67_b6.py adds that bundle, with the engine's own constants. Everything else is as in build 5.

**Predictions**
- **The design** is still met.
- **LINE_END_HOLD ≥ 0.35** (build 5: 0.283), and the median last note a quarter or longer. If it does not rise, the bundle is not the cause and I say so.
- STRESS_BEAT ≥ 0.65; the nets ≥ 0.60.
- **It may not run:** the design route was not written with these keys. If it errors, I report the error and keep build 5.
