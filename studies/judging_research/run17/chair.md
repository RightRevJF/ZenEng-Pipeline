# Run 17 chair (frozen before any outcome is joined; 29 Nov 2026, about 10:48 ET)

Written by the orchestrator as chair (a scheduled pass, unattended; runs 15 and 16 were chaired the same way). Every test has its PREDICTION.md in experiments/<name>/, committed and pushed with its code before its outcome is joined. Run 17 is not divisible by 3 and the inbox ("Judging research inbox" on Drive) is empty: no paper this pass. The thread holds no ask to the research since run 16 (the maintainer's 09:45 post sets the design layer; the research's own 09:36 post ended "Ask: none").

## Step 1, notes first
The engine on main 5867ab47 has the same lib tree as runs 15 and 16 (c8b590f3): it has not changed. Fresh builds (seeds 3600 + song, 1,500 each, eight spent or seen 4/4 songs) are the engine side of every test. The comparison itself is frozen as engine_gap17 (P1, P2 replications) and run once. The last search's top formulas: run16/experiments/search16/selected.json (repeated notes against runs leaving by step, steps against the information ratio, pitch information against the walk area).

## What is counted, and a change from run 16 said plainly
The brief defines K as the number of counted tests, and a test counts only at power 0.2 or more at .05/K; below that it is an estimate. Run 16 put every outcome test in K, estimates included (K = 7). This pass follows the brief's definition: **K = 2** (rename17 and peak17, the Skeptic's budget) **plus any search17 pick with power at least 0.2 at .05/5**, written into search17/selected.json before any held-out or all-song outcome is read. Powers are recomputed at the final K; a named test that falls under 0.2 becomes an estimate. Every result.json also reports whether the result would pass under run 16's convention (α .05/7), so the stricter reading is never hidden.

1. **rename17** (counted): unison_share, holding z(inf_Hpc) and z(beat_sec), all songs with a beat time (about 12,200). Prediction +0.015 (run 16's first principles). Power about 0.24 at .025.
2. **peak17** (counted): the Inventor's pitch-attractor score O1, holding z(joint_rep3), all songs with O1 (about 13,000). Prediction +0.015. Power about 0.25 at .025.
3-5. **search17**: three picks confirmed once on the run 17 third (md5(artist + "run17") mod 3 == 0); counted only by the rule above, expected to be estimates.
Estimates by the chair's choice (not counted): **estimates17**, the arch (walk_area, −0.013) and the number of note lengths (n_dur, −0.01), all songs.

Not counted (no outcome; verdict by the tolerance written first): **engine_gap17** (P1-P5, rule trials, the 4/4 bar-cell table), **universals17** (laws 3 and 1; law 2 a reading), **peak17 notes side** (N1, N2).

## Common rules
- Rows: run 16's pooled table (common16.tables(): run 04's within-artist Hooktheory songs, song means of 4/4 clips' 8-bar windows weighted by window notes; run 07's within-artist Lakh songs, skyline 8-bar windows) plus geo17 and O1 (common17.tables()).
- Pooled model (common16.pooled): OLS of z(y_foreign) on z(x) (z within source) with artist fixed effects (sources apart), each source's own controls (Hooktheory: run 04's block + z(ln_notes) + z(ch_rep); Lakh: run 07's base + LNEV, NPB, ACT, NFILES + 5-year bins + z(ch_rep)), extra controls as z-within-source columns, CR1 by artist. Halves: md5(artist + "run17b") mod 2. Second model: conditional logit of the binary outcome, sign only (blocks a pass only where it converges with the wrong sign).
- Pass: counted, p < .05/K, the predicted sign, both halves the same sign, the conditional logit not against. Killed: counted and the prediction outside β ± 1.96 SE. Otherwise unsettled (counted) or an estimate.
- Second outcome for every outcome test: the age-adjusted cover rate FIT (run 12's frozen fitness.py; rebuilt this pass, sha256 68d2688a… as run 12), Hooktheory rows with a Discogs group, the same model; a reading, never counted.
- Order of reading: search17 discovery (discovery rows only) → selected.json with K pushed → search17 confirmation, rename17, peak17, estimates17.
- Seen, said plainly: every row has met the outcome before; the discovery two thirds overlap runs 15 and 16's discovery sets; the rename test's rows all sat in sets that picked unison_share. A pass is a lead on seen songs; a kill is firm.
- Power from SE = 0.011 × √(9,588/N) (R12-4; run 16's realised held-out SE 0.0140 at N 4,864 against 0.0154 assumed, ratio 0.91, so the assumption is if anything conservative).
