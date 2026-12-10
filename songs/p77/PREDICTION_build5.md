# Song 67, build 5: predicted at 18:28 ET on 10 Dec 2026, before the build

**Mantra.**
- **Engine checked:** 870 (kept rests); 899 (line ends: the time to the next line is drawn from the kept only when the spec carries kept_rests, metre_engine.py line 856); song_from_lyric.py line 368, which sets 870's kept rests for every song on the default route. The design route never set them. **That is why song 67's lines ran into each other:** with no kept_rests, the next line may start 12 ticks after the last syllable (median G 18, kept 36; build 1).
- **Goal:** the writer's design met, with line ends a slow song can breathe in.
- **Mathematics first:** the predictions below come before the build.

**The change:** run67.py sets spec kept_rests to 870's own values, exactly as the default route does. Everything else is as in build 4.

**Predictions**
- **The design** is still met: summit 62 alone, chorus doors 61, tag 45, parts 6 of 6.
- **LINE_END_HOLD rises from 0.196 to 0.35 or more,** and the median last note is a quarter or longer. If it stays under 0.30, this was not the cause and I say so.
- **Living builds fall** (longer gaps leave less room in a two-bar slot): 200 to 600.
- STRESS_BEAT ≥ 0.58; SUPPORT ≥ 0.85; the nets ≥ 0.60.
