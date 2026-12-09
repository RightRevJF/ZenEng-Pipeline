# Measures that read order and chords: result (songwriting session, 9 Dec 2026, 19:20 ET)

The rule and the code (`PREDICTION.md`, `oh_measures.py`, `run_floor.py`) were pushed in `eb1c280d` (merged as `4de0b876`) before any damaged copy was read. The run of record: `result.json` and `table.md` (197 pairs, our seven songs' T1 copies, clean and partly made).

## What came out

| measure | pairs | share read right | verdict | predicted |
|---|---|---|---|---|
| **OH_COMPOSITE** | 197 | **0.87** (172 right, 18 wrong, 7 ties) | **PASS** | pass |
| DOWNBEAT_FIT | 110 | 0.85 | PASS | pass |
| HELD_FIT | 110 | 0.88 | PASS | pass |
| LINE_END_HOLD | 28 | 0.89 | PASS | pass |
| STRESS_BEAT | 28 | 1.00 | PASS | pass |
| RETURN_KEPT | 36 | 0.86 | PASS | pass |
| TOP_ON_STRESS | 37 | 0.65 | unsettled | unsettled |
| PART_CELLS | 28 | 0.71 | unsettled | pass (wrong) |
| REFRAIN_CLIMB | 34 | 0.59 | out | out |
| CADENCE | 56 | 0.23 | out | pass (wrong) |

For comparison, the best of J4's 45 measures read 0.57, and the chord-damage pairs read 0 of 108. Here the chord damage reads 52 of 56 on held notes (k9a 14/14, k9b 12/14) and 26 of 28 on the downbeat.

## What the misses teach (readings, not new rules)

- **CADENCE read backwards.** As written, it gives credit for ending on the home chord. A copy with the tonic throughout ends there every time, so the rule rewards the damage. A cadence rule has to reward **motion into** home (a different chord, then home, with the tune arriving at the same moment), not the presence of home. Our songs' sections also seldom close on home: most verses end open, on V (song 52's Asus4) or on IV (song 76's F). So "every section closes home" is not even a fact about our own songs. Rewrite before any further use.
- **PART_CELLS rewards any change, even a lurch.** At strength 2 (a held chord in every section) it caught 7 of 7. At strength 1 (a held chord in every other section) it read the copy as **more** varied every time, because a figure alternating with a dead held chord counts as change. Variety needs a floor of motion inside each section (research vectors' INNER_MOTION) alongside change at the boundaries.
- **The order of sections (k2) is still almost unseen:** 5 of 14 on the composite. Sections move whole with their own chords, so nothing inside a section changes. The one measure that reads across sections, REFRAIN_CLIMB, mostly ties. This is the remaining gap.
- **TOP_ON_STRESS** sees k4 (10 of 11), the damage it was built for, but not k12 (5 of 12).

## How firm, and what it cannot say

- **It was built knowing T1's kinds,** so this is the floor and nothing more. The tests away from where it was built are judging research's: the 20 Hooktheory songs' copies, where DOWNBEAT_FIT, HELD_FIT, CADENCE, LINE_END_HOLD and REFRAIN_CLIMB can be read (no words or parts there), and J5.
- **It ranks nothing.** On the originals the composite does not order the six rated songs (PREDICTION.md). Song 55, a nine, reads 0.70, V3 reads 0.66, and song 52, a nine, reads 0.60. Window 90 holds.
- **What it changes:** the engine's pick has been made by measures that cannot tell a song from its scrambled copy. These five measures (downbeat fit, held-note fit, line-end hold, stress on the beat, the return kept) can, on our songs. Until something ranks, they are fit to serve as **gates on any build** (a build must not read below its own design on them), and not as a judge.
