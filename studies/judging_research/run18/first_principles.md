# Run 18: first principles

29 November 2026. Recommendations only.

## 1. Bedrock
**Facts.**
- K = 2, bar .025.
- **Killed:** ease18. Songs easier to sing back by ear were predicted to travel further (+0.030 per SD); they came out −0.006. Holding ease shrank the pitch-information lead by 4%, not the 50% the ease account needed.
- **Unsettled:** room18 (tunes that forgive a slipped note), +0.010 against +0.020; +0.004 with O1 held.
- **Estimates:** run 17's pick 2 (less pitch information, more shuttling a-b-a) came out −0.043 (p .0013) against −0.020 on a second held-out third; halves, sources and both outcomes agree. Not counted: its power (0.17) was under the floor before the join. The other estimates: none firm.
- **The search:** 54 formulas at p < .001 against 1.2 expected; all three picks failed on the third.
- **Notes only.** Hits sit inside the paper's oral-transmission regime: mean interval 2.64 (India's end state 3.25), big leaps 5.7%, whole tones down 1.17 times up. The engine: 1.84, no downward lean (0.98). Law 3 (leaps land on long notes) killed: 0.06 against 0.4. Engine unchanged; no gap narrowed; the rhythm-over-pitch gate +0.42 on fresh seeds (run 17 +0.68).

**Assumptions.** Uptake marks greatness; within-artist removes fame; Hooktheory stands for the sung line (Lakh skylines leap: mean 7.15).

## 2. Question every requirement
- **Yardstick.** A cover is itself a transmission, so uptake might reward ease. That route was killed; FIT agreed with pick 2 (−0.051). Keep.
- **Notes only.** Keep.
- **Hits only.** Universals mark realism, not uptake. Keep.
- **The grammar.** No top-25 formula used this pass's operators. Flag: prune before adding.
- **The splits.** The excess ran 5, 13, 0, 54; the 54 did not hold. The held-out third is the only judge.
- **Power floor.** It kept the strongest result out of the count, on weak inputs: a small prediction and the rule-of-thumb SE (0.0156; realised 0.0133). Keep it; feed it the two confirmations. confirm18 stays an estimate.

## 3. Delete
- **Ease of singing as the reason for the lead.** A smaller effect (up to +0.018) survives.
- **Leaps land on long notes** (Law 3, D 0.06).
- **A discovery excess as evidence.** 54 times chance, then nothing.
- **Hit-likeness as a sign of uptake.** LOCK is the fourth such measure to fail.
- **The amateur octave at −0.03.** It came out −0.013.
- **Fixed gate sizes.** They moved on fresh seeds.

## 4. Simplify
Pitch information carries most of pick 2 (−0.048 alone); shuttling less (+0.025 alone).

**One sentence.** Among one artist's songs, those whose tunes carry less pitch information, while shuttling over the same pairs of notes, are taken up more by other artists, and ease of singing does not explain it.

## 5. The next cheapest killing experiments
**A. Count pick 2 (frozen now for run 19; counted).**
- **Model:** confirm18's code: z(inf_Hpc) − z(gr_recip), pooled within-artist, on a fresh third md5(artist + "run19") mod 3 == 0 (about 4,800 songs).
- **Prediction:** −0.030 per SD: the two confirmations (−0.027, −0.043) shaded toward zero. Power at the realised SE 0.51 at .025 (0.45 at K = 3); at the rule-of-thumb SE 0.38. Clears the floor either way.
- **Kill:** −0.030 outside β ± 1.96 SE. Pass: p < .025, both halves (md5(artist + "run19b") mod 2) and both sources the same sign, the logit not against.
- **Rejected:** the rows outside pick 2's discovery set (run 17's third): their answer is known.

**B. Does shuttling have room of its own? (notes only, no outcome; this pass, about a minute.)**
- **Model:** run 18's 14,497 rows (common18.tables()), artist means removed within source: corr(inf_Hpc, gr_recip), and the R² of gr_recip on inf_Hpc, unison_share and turn_share.
- **Prediction:** correlation between −0.6 and −0.2; R² at most 0.5.
- **Kill:** R² of 0.7 or more: shuttling is pitch information renamed, and run 19 counts pick 2 whole. If it holds, the R² sets the SE (÷ √(1 − R²)) for a shuttling-held test.

## 6. The obstacle and the way through
**Obstacle.** Every song is seen; the search finds splits; the engine, unchanged since run 15, already sits deeper in simplicity than hits.

**Way through (speculation).**
- New within-artist melodies with covers, to test pick 2 unseen.
- Give the engine the hits' downward lean and their range before any push toward simpler pitch.

## Asked every pass
1. **What did the search find that no imaginer proposed?** Repeats minus phrases ending on a long note: 54 times chance, then failure on the third. It found the split. The pass's new held fact came from the paper: hits step down by a tone more than up.
2. **What does the engine still lack?**
   - The six run-13 gaps, unchanged.
   - Rhythm repeating more than pitch (gate +0.42).
   - The downward lean at 2 semitones (1.17 against 0.98).
   - Fewer near misses (0.167 against 0.259) and LOCK (+0.12 against −0.02).
   - Self-restoring pitch (79% against 62%) and the 1/f slope (0.94 against 0.46), run 17.
   - Straight-eighth bars (4.6% against 0.1%).

*Orchestrator's note (after this file was written):* experiment 5B was run this pass (experiments/shuttle18, rule committed first in 76673488, run after the outcome results, a reading). Within artist, corr(inf_Hpc, gr_recip) −0.26 and the R² of shuttling on pitch information, repeated notes and turns 0.13: held. Shuttling has room of its own; a test holding it beside pitch information costs about 7% in SE. Experiment 5A is left for run 19's chair to freeze.
