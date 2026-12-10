# Song 67: builds 2 and 3, read against their predictions (songwriting session, 10 Dec 2026)

**Mantra.**
- **Engine checked:** 749.286, 749.286a, design_spec's summit pin; 876 and 911.
- **Goal:** the writer's design met, by the engine.
- **Mathematics first:** PREDICTION_build2.md and PREDICTION_build3.md were committed before each build.

| | predicted | build 2 | build 3 |
|---|---|---|---|
| summit "opened" on 62, the one highest | must | **66 (missed)** | **66 (missed)** |
| every chorus "door" on 61 | must | yes | yes (7 of 7) |
| tag ends on "coral" 45 | must | yes | yes |
| nines_parts_check | 6 of 6 | 6 of 6 | 6 of 6 |
| LINE_END_HOLD | 0.10 to 0.30 | 0.130 | **0.370** (a different pick, not a different rule) |
| STRESS_BEAT | ≥ 0.58 | 0.716 | 0.705 |
| SUPPORT | 0.85 to 0.95 | 0.912 | 0.912 |
| RETURN_KEPT | 0.55 to 0.95 | 0.583 | 0.583 |
| PART_MOTION | 0.40 to 0.60 | 0.405 | 0.421 |
| nets (DOWNBEAT_FIT, HELD_FIT) | ≥ 0.60 | 0.897, 0.877 | 0.899, 0.853 |
| living / dead at the summit gate | | 657 / 343 | 362 / 638 |

**The summit, traced.**
- **Build 2:** the rivals at 62 were "recovered" (bridge line 1) and "me" and "the heat". That was my design's fault: the bridge range's top was 62, the summit's own pitch. Corrected for build 3 (the bridge tops at 61).
- **Build 3:** the one rival left is **"it" at 62**, on the summit's own line ("because it opened me"). The route extends that whole line's register to 62 so the summit can be pinned there (design_spec.py, `reg[key] = [..., max(r0[2], pitch)]`). Then 749.286 sees a tie and **raises the summit to 66 instead of refusing the build.** So a pinned summit pitch is overridden by the rule meant to protect it. The prediction (likelihood about 0.6 that the pick sits on 62) was wrong.

**What would settle it** (the engine's to rule, not mine): when the design pins the summit's pitch, either
- 749.286 must not move it, and a build with a rival dies at the gate (638 of 1,000 already die there; build 3 had 362 living); or
- the extended register covers the summit syllable alone, not its whole line.

**Nothing goes to the writer.** The design's peak is not met.
