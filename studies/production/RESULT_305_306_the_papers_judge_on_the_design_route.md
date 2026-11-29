# 749.305 and 749.306, results (29 Nov): the paper's invariants and the original's composite on the design route

All under `DESIGN_PAPER=1 DESIGN_DIRECTED=0 DESIGN_TURNS=0`; nothing changes without the switch. Rule files: `PREDICTION_305_the_invariants_in_the_design_route.md`, `PREDICTION_306_the_composite_that_chose_song_32.md` (each run's marks are recorded there as they came in, misses as misses).

## What the route now is
1. Lines are drawn by the engine's stock draw under the design's pins, seed, shapes, silences and summit (the directed line of 749.301 on is off).
2. Where a line is drawn, the old search's per-line deaths: no leap over a fifth, no tritone, the peak not on an unstressed syllable, not within a tone (749.306c).
3. On the finished build: the design's ranges; the old search's deaths (`design_judge.old_deaths`); the composite's five gates (`old_composite.py`: spectral, CMP, memory, surprise, realness, each against the pop calibration's 5th percentile).
4. Module 0.4's four bands are read; the builds inside the most bands are kept.
5. The pick is the top of the composite that chose song 32's own searched lines.

## The readings
| reading | route | steps | leaps | gap-fill | composite |
|---|---|---|---|---|---|
| the paper's band | | 0.394 to 0.578 | 0.087 to 0.195 | 0.43 to 0.73 | |
| the original (test_report.md, after its two hand edits) | by hand and the old search | 0.51* | 0.085* | | **0.880** |
| third (V2) | stock draw, my judge | 0.336 | 0.152 | | dropped (memory 0.23) |
| eighth | my directed line and figure | 0.714 | 0.037 | | dropped (beta 1.67) |
| ninth | bands, most distinct | 0.442 | 0.120 | 0.45 | dropped (CMP 0.28) |
| tenth | bands, rule 730 | 0.424 | 0.134 | 0.44 | 0.859 |
| eleventh | 749.306, 1,000 builds | 0.396 | 0.166 | 0.593 | 0.850 |
| twelfth | 749.306, 4,000 builds | 0.415 | 0.115 | 0.476 | 0.855 |
| **thirteenth** | 749.306c, 4,000 builds | 0.406 | 0.124 | 0.435 | **0.868** |
*the original's shares are read on its fifteen designed lines only.

Thirteenth: 109 builds pass everything and sit inside three bands; tessitura 0.368 on every build, which the songwriting session traced to the single A5 summit, not the verses. Every design row honoured (63 of 63). Beta 1.12, realness 0.70, surprise 0.75, CMP 0.55, memory 0.62, fit 0.875.

## Read plainly
By the scorer that chose the original's own free lines, the thirteenth reading is level with the original (0.868 against 0.880) and not above it. It was written with no hand edit and no hand-designed line; the original needed fifteen designed lines and two hand edits. That is the engine restored to what it could do, on this song. It is not "clearly improved over the original", and I do not say it is.

What my eye still catches in the thirteenth: pairs of repeated notes through verse 1 (G G D D E E), which is the kept middle for repeats (0.30) but heavier than the original's designed lines (0.16); and the last refrain's line 4, which rocks between B and C-sharp under its pin.

## Fourteenth reading (749.306c, 16,000 builds): the record named for tonight's V3
379 builds pass everything inside three bands. The pick: composite **0.896** (the original after its hand edits: 0.880; its first pick 0.878). Beta 1.27, spectral 0.98, realness 0.50 (the original's 0.50), surprise 0.875 (0.70), CMP 0.56 (0.57), memory 0.54 (0.76), fit 1.0 (0.875), lift 4 (2). Steps 0.419, leaps 0.134, gap-fill 0.476, repeats 0.318; tessitura 0.368. 63 of 63 design rows. Unset byte for byte on songs 54, 55, 52, 53, 76 and 77.

Two cautions, said plainly. The top of 16,000 is compared with the top of the original's 500: a larger pool lifts the top by itself, so 0.896 against 0.880 is "at least level by the scorer", not proof of better. And the scorer reads the first verse and the first refrain only, as it did for the original.

My reading: the refrain is the best yet. Line 3 leaps a fourth onto "sir", then walks down a sixth by step; line 4 rises to an open A on "gone", as the original's does. The verses read as tunes, with the kept middle's share of repeated notes. What I like less: the title cell repeats its second note (F G G A B-flat D), plainer than the design's own contour asks; and refrain line 2 dips a fourth and back at its end.
