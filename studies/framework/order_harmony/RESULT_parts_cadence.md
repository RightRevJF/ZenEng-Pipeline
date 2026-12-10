# PART_MOTION and CADENCE_IN: result (songwriting session, 9 Dec 2026)

Rule and code pushed in `a79013ff` before any reading. Run of record: `result_parts_cadence.json`. This is the second and last try at each measure on these pairs (PREDICTION_parts_cadence.md).

| measure | pairs | right / wrong / tie | share | p | verdict | by kind | predicted |
|---|---|---|---|---|---|---|---|
| **PART_MOTION** | 28 | 24 / 4 / 0 | **0.86** | 9e-5 | **PASS** | k8a 14/14, k8b 10/14 | pass (k8b 12/14) |
| CADENCE_IN | 56 | 41 / 5 / 10 | 0.73 | 3e-4 | unsettled | k9a 13/14, k6 12/14, k1 8/14, k9b 8/14 | ~0.75 |

**PART_MOTION's four misses** are all k8b on songs 70 and 76. Their own accompaniment is already one figure all through (the "bare records" of OUTSIDE_MARKS.md), so a copy that plays its first figure on each bar's root reads a little more varied, not less.

**PART_MOTION on the originals: every nine above every lower song.**

| song | mark | PART_MOTION |
|---|---|---|
| song55 | 9+ | 0.563 |
| song54 | 9+ | 0.553 |
| song52 | 9+ | 0.482 |
| gardener_original | the writer's bar | 0.481 |
| gardener_V3 | 5.5 | 0.466 |
| song76 | 6.4 | 0.378 |
| song70 | 6.6 | 0.366 |

- **Nines against the lower three: 9 of 9 right.**
- **Original against V3: right.**
- **Among the lower three: 0 of 3.** V3 reads above 76 and 70, and 76 above 70. The three low marks are 6.6, 6.4 and 5.5, from prompts that may not share a scale (OUTSIDE_MARKS.md, point 3).

**What it can and cannot say.**
- **It is the first measure to pass the floor and also put the nines on top.** J3's "instruments entering and leaving" ordered the nines on top but failed the floor (0.54).
- **The same confound J3 named:** the nines were full productions, with an arrangement written song by song, so PART_MOTION may be reading how they were made rather than anything a listener rewards. It can be tested only on new songs whose arrangement varies independently of the tune. Hooktheory has no parts.
- **The margin is small** at the top of the lower group: song 52 is 0.482 and V3 0.466.
- It ranks nothing yet, by Window 90 and by the plan's test 2.

**CADENCE_IN** stays out of the build checks; no third try on these pairs. Its test away from home is the Hooktheory copies (judging research).
