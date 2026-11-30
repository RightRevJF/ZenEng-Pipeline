# Run 18 chair (frozen before any outcome is joined; 29 Nov 2026, about 19:04 ET)

Written by the orchestrator as chair (a scheduled pass, unattended; runs 15-17 were chaired the same way). Every test has its PREDICTION.md in experiments/<name>/, committed and pushed with its code before its outcome is joined.

## Step 1, notes first
The metre engine on main 344ef437 is unchanged since run 15: lib/luthier/metre_engine.py has the same blob (5037d14a) as at run 17's 5867ab47; the only lib changes are three new modules (design.py, harmony.py, parts.py, 749.288 and after) that nothing in the metre engine calls. Fresh builds: seeds 4600 + song, 1,500 each, eight spent or seen 4/4 songs (survivors 349-651). The comparison is frozen as engine_gap18 (P1-P3 replications) and run once. The last search's top formulas: run17/experiments/search17/selected.json (repeated notes minus voice-leading distance; pitch information minus shuttling; phrases minus pitch information).

## The paper (18 is divisible by 3; the inbox is empty)
Anglada-Tort, Harrison, Lee & Jacoby 2023 (card_1.md), chosen for run 17's named need: counter-evidence that simpler pitch may be taken up for being easy to sing and pass on, not for being better.

## What is counted (K = 2, α .025)
The brief: a test counts only at power 0.2 or more at .05/K.
1. **ease18** (counted): EaseL3, the paper's ease of reproduction with repeated notes left out, Hooktheory within artist, pitch information, repeated notes, shuttling and tempo held. Prediction +0.030 (the ease route). Power 0.50.
2. **room18** (counted): the Inventor's ROOM (part 4), all songs, inf_Hpc, unison_share and pitch_rep3 held. Prediction +0.020. Power 0.49.
3. Plus any **search18** pick with power ≥ 0.2 at .05/5, written into selected.json before the held-out third is read (none expected).

**Estimates:** confirm18 (run 17's pick 2, −0.020 on the run 18 third; power 0.17 at .025, so an estimate by the floor though run 17 had hoped to count it; it would be 0.25 alone), estimates18 (nm_near −0.010, LOCK +0.010, the amateur octave −0.03; by the chair's choice: the Skeptic called them underpowered or range reshaped), search18 picks.

**Not counted (no outcome; verdict by the tolerance written first):** engine_gap18 (P1-P5, rule trials, the 4/4 bar-cell table), universals18 (the paper's T1, the Listener's Law 3, the peak scores' notes side).

**Not run, with reasons:** the Listener's E (by-ear reproduction; the Skeptic: repetition plus length, R² 0.62; its notes values 0.681 against the engine's 0.783 are reported as a reading); the card's T3 (a re-singing simulation whose parameters the reader set without the paper's fits; deferred); tp_h0 and go_xform (held back by the Geometer); R2 (withdrawn by the Inventor in favour of EaseL3); BIG within artist (repeats minus shuttling).

## Common rules
- Rows: run 17's pooled table (common17.tables()) plus geo18 and EaseL3 (common18.tables()); 14,497 rows (8,678 Hooktheory, 5,819 Lakh).
- Pooled model, halves (md5(artist + "run18b") mod 2), conditional logit (blocks a pass only where it converges with the wrong sign), verdicts: common18.full_test, as run 17's.
- Second outcome for every outcome test: FIT (run 12's frozen fitness.py, rebuilt this pass, sha256 68d2688a… as run 12), Hooktheory rows; a reading, never counted.
- Order of reading: search18 discovery (discovery rows only) → selected.json with K pushed → search18 confirmation, ease18, room18, confirm18, estimates18.
- Seen, said plainly: every row has met the outcome before; the discovery two thirds overlap runs 15-17's; a pass is a lead on seen songs, a kill is firm.
- Power from SE = 0.011 × √(9,588/N) (R12-4).
