# engine_gap15: the engine's 4/4 melodies against real hit melodies, on the latest engine (notes only; no outcome)

Written before the comparison is run on this pass's builds. 4/4 only (Jason, 18:45 ET: the metre problems are solved).

Builds: the committed metre engine on main at 6285b5bd (read only, /home/claude/mainro), 1,500 builds each for songs 50, 54, 55, 58, 60, 61, 62, 66 (spent or seen specs: songs/p60/lyric50, p64/lyric54, p65/lyric55, p68/lyric58, p70/lyric60, p71/lyric61, p72/run_d/lyric62_d, p76/lyric66), seeds = song numbers; up to 150 survivors a song, every section with 12+ notes in its 8-bar window. Real: the 4/4 within-artist Hooktheory clips (features15, first 8 bars). Discriminator, folds and gap rule as run 13's gap_engine (L2 logistic; each engine song its own fold group; gap = |AUC − 0.5| ≥ 0.15 in 7 of 8 songs the same sign), on features15 (run 13's grammar + run 14's families + this pass's information and block families).

Checks (written first):
- P1: out-of-fold AUC at least 0.90.
- P2: of run 13's six headline gaps (repeated notes, commonest pitch, rhythm 3-grams heard before, phrase range, notes a phrase, distinct note lengths), at least 4 are still open by at least half of run 13's real-minus-engine median difference (is the engine closing the gap? fewer than 4 = narrowing).
- P3 (rule trial, gate B, tweak A): keeping builds with repeated notes at or below the real 75th percentile keeps at least 10% of builds in 6 of 8 songs and raises the median realness by at least 0.3 log-odds.
- Readings: the 4/4 bar-cell table (real against engine: the five commonest real cells); the universal numbers of universals15 for the engine (in universals15).
