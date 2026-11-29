# peak16: a song as a peak of its own self-consistency (no outcome)

Written before the full test is run. The Inventor's 200-clip prototype showed I1 real 0.845 against engine 0.762 and I2 0.833 against 0.795 (said plainly: those gaps were seen); the residual and the 8-note-block form peak were not computed.

**Melodies:** notes16.py (as universals16): Hooktheory within-artist songs (whole song, clips in order), the engine's fresh builds (seeds 2600 + song, 150 a song), Lakh (first file's skyline) as a replication. Symbols: interval i = clip(Δpitch, ±12); rhythm r = clip(round(2 · log2(IOI / median IOI)), ±6), the last IOI = the last note's duration. A song's percentile = the share of its neighbours scoring strictly worse, ties counted half.

- **I1 self-cloze** (first 60 notes, songs with 24+): f = mean over notes k of log2 P(x_k | both neighbours) − log2 P(x_k), every count taken from the same song with note k's own occurrences left out (P(x) = (U − 1 + 0.5) / (L − 1 + 0.5 · 25); P(x | a) = (B − 1 + P(x)) / (Bc − 1 + 1); P(x | a, b) = (T − 1 + P(x | a)) / (C − 1 + 1), on interval symbols). Neighbours: every note moved ±1 or ±2 semitones.
- **I2 rhythm peak** (reading): the same objective on the joint (i, r) symbol (alphabet 325); neighbours: every swap of two adjacent unequal IOIs, pitches fixed.
- **I3 form peak** (first 80 notes cut into blocks of 8 notes, no rests, words or bars; songs with 4 to 10 blocks): f = sum over block boundaries of LZ76(future) − LZ76(future | past) on interval symbols; neighbours: every swap of two blocks.

**Predictions (verdicts):**
- P1 (seen gap made a point): I1 real median percentile minus engine median = 8 ± 3 points; killed outside 5 to 11.
- P2 (unseen): the I1 residual (percentile regressed on joint_rep4 of the same 60 notes and the note count, pooled over real and engine songs), real median minus engine median, at least +3 points; killed below +3.
- P3 (unseen): I3, real median percentile minus engine median, at least 8 points; killed below 8.
- Reading: I2 (predicted 4 ± 2 points, the seen prototype gap), Lakh beside each, the shuffled-pitch control for I1.
