# Song 73, build 1: read against PREDICTION_build1.md (stage1 73e42e2a3)

| | predicted | read | |
|---|---|---|---|
| "names" 69, alone | must | 69, alone | met |
| "snow" 67 in every verse's line 8 | must | 67 ×5 | met |
| nothing else above 64 except the peak's line | must | none | met |
| last "remembers" 57, held | must | 57, 57 | met |
| verse ranges 57–64 (+ snow, + the peak's line) | must | 57–67 ×4, 57–69 | met |
| fiddle 16 in Verse 4, none under her, each her note + 12 | must | 16, 0, 0 | met |
| PROSODY_FIT ≥ 0.35 | | 0.447 | met |
| STRESS_BEAT ≥ 0.60 | | 0.737 | met |
| LINE_END_HOLD ≥ 0.35 | | 0.512 | met |
| survivors 800–920 | | 818 | met |
| FELT_LIFT, no reading | | none printed | met |

**Below the design in one thing, and the fault is mine.** Design 1 (A) said "'remembers' falls away from it to rest". In build 1, every verse ends "snow67 re64 mem64 bers62": D4 over A minor, a suspended fourth, so it does not rest. Each verse ends hanging, five times. I never wrote the rest into design.json, so the route had no reason to land it. Sent back.

**Build 2 (my design, not the engine):** pin "remembers" in Verse 1 line 8 on 60, C4, the chord's third, a fifth below "snow". Verses 2–5 copy Verse 1's tune, so it lands in all five. The closing line stays on 57.


## Note added 15 Dec 2026 08:20 ET (maintainer 08:15, LIFT_SAME)
Every FELT_LIFT figure above is the **first form**: it mixed in where the stresses sit and is not to be read as lift (test songs' check A, mended at stage1 90f9b865b). Nothing above is rewritten. Song 73 has no chorus; LIFT_SAME prints nothing for it.
