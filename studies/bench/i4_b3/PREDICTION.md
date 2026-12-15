# I4 on B3 (CoCoPops arousal within song): the rule of record (judging research, 15 Dec 2026, 10:17 pass)

**Mantra: engine checked** (I4's page and `i4_lead.py` on main at 3ad09708, unchanged since bd84ca46, held by this window's second reading `framework/math_checks/I4_RECHECK.md`; test songs' adapter `studies/invariance/i4_b3/i4_b3.py` and its draft rule, main at bcdfe307, both unchanged at 3ad09708); **goal** (the better of two sound songs: does a title known further ahead come with more arousal at its arrival?); **mathematics first** (this file, the runner and test songs' dry count are committed and pushed before any rating is read).

Test songs' `PREDICTION_draft.md` is taken **as written**, with two things made exact for the bench's code (below). Nothing in it is changed.

## The reading
- **Bar value:** at the bar of each title arrival after the song's first (an arrival is the first title onset of its section), I4's lead in beats there (`i4_lead.song_lead`, as of record on main). Bars without such an arrival are not read. If two arrivals fall in one bar, the later one's lead is the bar's value (the adapter's dict, unchanged).
- **Notes, lines, sections, words, title:** test songs' adapter, unchanged (`bar_values(S)`), read from the read-only worktree `/home/claude/mainro` (blobs checked: `i4_b3.py` 67f114e5, `i4_lead.py` 74d064cc).
- **Predicted sign: positive** (I4's step 5: anticipation rewarded).

## B3, exactly as BENCH.md and `bench2.py` read every reading
- J6's `parse`, `words_and_stress`, `features`, unchanged; seed 20261210 (bench2's).
- Response: the mean of the within-song z-scored arousal (mean of four raters) at b, b+1, b+2 (`J6.responses`). Bars with no response are dropped.
- **A song enters with 3 or more valued bars that have responses** (bench2's rule; test songs' dry count used 2 or more, so the realised rows are fewer than its 231). Value z-scored within song (a song whose values are all equal is dropped); demeaned OLS through `J6.fit`; CR1 by song; one-sided in the predicted direction. Each rater's own slope also printed.
- **K = 1, alpha = .05.** Power from the realised rows: SE = √(3/rows), effect 0.05 sd per sd, power = Φ(0.05/SE − z(0.95)). **Counted only at power 0.2 or more.**
- Verdict (bench2's): below power → **a reading**; else killed if the slope's sign is wrong; holds if p < .05 and 3 or more raters share the sign; else unsettled.

## Said before any rating is read
**Test songs' dry count gives power 0.11 at 231 rows; the bench's 3-bar rule leaves fewer. I4 on B3 is a reading only. It can neither hold nor kill I4.** I expect the slope to be small and of either sign. I hold the positive sign weakly: within a song, later arrivals are mostly the same chorus, so lead varies chiefly with how the setup was sung, and arousal at chorus starts is driven by loudness and texture, which I4 does not read.

## What it cannot say
B3 is 100 Billboard songs rated by four listeners. Lead in beats is the notation's unit; z within song cancels it. A positive slope would say a title known further ahead goes with felt arousal at its arrival, not that the song is better. B1 is of record elsewhere (`i4_p1/`, no reading); B2 and B4 are not claimed.

## Run once
`run.py --dry` first (coverage and power only, ratings replaced by J6's seeded noise), its output committed; then `run.py` once, through the guard (this file, `run.py` and the J6 runner committed, unmodified and pushed on judging-research; `/home/claude/mainro` at a commit whose two blobs match). If the code does not do what this file says, the first run stays of record, the fault is declared in RUNS.md, the code is mended to this rule and rerun, and both are reported.

## The dry count, before any rating (`run.py --dry`, `result_dry.json`, committed with this file)
100 songs parsed; 249 bars valued; **under the bench's 3-bar rule, 166 rows in 35 songs: power 0.102.** A reading only, as said above.
