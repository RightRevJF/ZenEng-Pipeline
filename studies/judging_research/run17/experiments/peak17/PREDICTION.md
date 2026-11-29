# peak17: the song as an attractor of singing by ear (O1), notes side and one counted test

Written before any outcome is read this pass, from the Inventor's rounds 1 and 2 (round1_inventor.md, round2_inventor.md) and the Skeptic's budget. The Inventor's pilot (300 clips, engine builds 0-59 of songs 50-61) was seen; nothing below reuses those engine builds.

**Objective (o1.py, the pilot's arithmetic copied).** p = the pitches of the first 60 notes (24 or more needed). A(p) = mean over notes of [the note's own bits, −log2 P(x_k) under a leave-one-out unigram] × [1 if a leave-one-out cloze from its two neighbours ranks the true note above every ±1 and ±2 semitone substitute, ½ if tied, 0 otherwise]. A drone scores 0, the floor against blandness. Neighbourhood: every one-note edit ±1, ±2 that changes the interval sequence. O1 = the share of edits that score strictly lower (ties half). Unchanged by transposition and by metre.

**Notes side (no outcome; build.py engine, notes.py).** 1,500 random 4/4 within-artist Hooktheory clips against 1,500 engine sections (run 17 builds 150-299 of all eight songs; no imaginer read these).
- N1: real minus engine median O1 = +16 ± 5 points (killed outside 11 to 21).
- N2: after a least-squares fit of O1 on joint_rep4, note count and peak16's I1 (pooled), the residual gap is at least +3 points.

**Counted test (within artist, test.py).** Song O1: Hooktheory, the mean over the song's scored 4/4 clips (first 60 notes each); Lakh, the first loadable file's skyline, consecutive 32-beat windows from the first note's bar with 24+ notes, first 60 notes each, at most 8 windows, mean (build.py). Model: chair.md's pooled model with z(joint_rep3) as an extra control (log note count is already among the controls; source enters by the dataset fixed effect and z within source).
- **Prediction: +0.015 per SD** (positive). SE expected about 0.0092 at N ≈ 13,000; power about 0.25 at α .025, recomputed at the final K.
- Pass: p < α, positive, both halves positive, conditional logit not converging negative. Killed: +0.015 outside β ± 1.96 SE.
- Readings: each source alone; FIT; with inf_Hpc and unison_share also held; with no extra control.
Notes-only, not tested against uptake this pass: O2 (rhythm attractor) and O3 (two arrangers' files), both demoted in round 2.
