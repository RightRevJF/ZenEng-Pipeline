# Song 72, build 1: what is predicted, written 12 Dec 2026, before the build

**Mantra.**
- **Engine checked:** stage1 fdc7d0bfa:
  - 749.316: a design's fresh list;
  - 749.317: `snare_on`;
  - 749.313 and 749.286b (the summit).
- **Goal:** the writer's design met by the engine's own route.
- **Mathematics first:** the musts below were written into the check-in note before the fix landed. The maintainer's 300-build trial was seen before this build, and I say so.

**The design's musts.** The build goes back if one fails.
1. "Look" (Bridge, line 8) on 64 (E4), the one highest note.
2. "Home" on 62 (D4) in lines 1 and 5 of Choruses 1 and 2, and line 1 of Chorus 3. No other chorus note above 60.
3. Chorus 3's line 5 "home" on 45 (A2).
4. Ranges: verses 45–52, choruses 50–60 (Chorus 3 down to 45), the bridge 48–62.
5. Drums: the kick on 1 and the snare on 3 in every bar they play but the fill bars.
6. Every part reads back SAME in print.

**The checks.**
- FELT_LIFT: each chorus +4 or more.
- PROSODY_FIT ≥ 0.35.
- STRESS_BEAT ≥ 0.60.
- LINE_END_HOLD 0.35 to 0.60. There are no answers here, so 899's line ends draw freely.
- Survivors: 600 to 800 (the trial: 216 of 300).
