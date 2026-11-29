# Run 15: first principles

28 November 2026. Recommendations only.

## 1. Bedrock
**Facts.**
- Re-keyed live by Jason ("Key on music is a universal language"). Six counted tests, bar .0083. Nothing passed.
- **Killed:** info_band (+0.003 against +0.10); gap_phrase (−0.005 against +0.02).
- **The search beat chance for the first time:** 5 formulas at p < .001 where 0.8 were expected. All three picks leaned the predicted way on held-out artists, at or above size, on both sources; best, repeated notes minus information a note, +0.034 (p .014). Power 0.08 to 0.11: estimates.
- **Universal laws on hits:** held: about 100 bits a melody (105), few note lengths, small intervals, a slight arch. Killed: phrase length (2.3 s, not 5), information rate (8.9 bits a second, not 6), pitch variety narrowly.
- **Engine (4/4):** told from real songs at AUC 0.984; the six run-13 gaps unchanged to the digit; the repeated-notes gate adds about 0.5 log-odds of realness.

**Assumptions.** Uptake by other artists marks greatness; within-artist removes fame; a Lakh skyline stands for the sung line.

## 2. Question every requirement
- **Yardstick.** The age-adjusted cover rate reads the search leads near zero: the two outcomes disagree. Flag.
- **Notes only.** Keep.
- **Hits only.** Universals say what all hits are, not what lifts one above its neighbours (info_band). Keep.
- **Universal grammar.** Keep: dropping key and metre found more than chance.
- **The splits.** Held-out halves +0.011 and +0.055: one half carries the lead. A third buys a clean test, not the power to count it. Flag.
- **Power floor 0.2.** It ruled out the best result. Predicting half the discovery size, a third cannot reach 0.2 near 0.02. Flag: predict from the last confirmation, or hold out half.
- **Pooling.** Lakh skylines break most laws (177 bits; 0.49 small intervals): they follow the band's top line. Yet Lakh shows the lead larger (+0.044); a repeated top note may be a strummed chord. Let Hooktheory judge.

## 3. Delete
- **Breath law's value.** Hit phrases last 2.3 s: no 5-second target. Only "counted in seconds, not beats" survives.
- **Information rate.** Hits pour 8.9 bits a second: no 6-bit rule.
- **Information sweet spot.** Songs sit near 100 bits, but nearness brings no covers and there is no inverted U. A realness check only.
- **gap_phrase.** Long phrases sound real, not great. Fix them for realism; expect no covers.

## 4. Simplify
**One sentence.** Among one artist's songs, those that sit on the same note more, while each note carries less news, are taken up a little more by other artists.

**Against the engine.** The lead is a slope inside the real range (median 0.18 of steps, 75th percentile 0.34); the engine sits at 0.39, past the edge. And real songs repeat rhythm more than pitch (+0.125); the engine repeats both alike. Speculation: a hit's repeats chant on a steady rhythm; the engine's are filler. Rule: bring repeats into the real range, then prefer more of them there, on a repeating rhythm.

## 5. The next cheapest killing experiment
Confirm "repeated notes minus information a note" on artists with md5(artist + "run16") mod 3 == 0, both sources, the chair's model. It is in the ledger: a confirmation, not a re-selection.
- **Prediction:** +0.03 per SD. About 5,000 songs, SE about 0.015, power about 0.5 at α .05 as the only counted test.
- **Kill:** +0.03 outside β ± 1.96 SE. Pass: p < .05, halves (md5(artist + "run16b") mod 2) and conditional logit the same sign.
- **Readings:** Hooktheory verse and chorus sections apart; repeated notes alone.
- **Caveat:** two thirds of the new third were in discovery. That favours a pass, so a pass is weak and a kill firm.

## 6. The obstacle and the way through
**Obstacle.** Every song has met the outcome; effects near 0.03 need triple the held-out songs; the best lead seems to point away from the engine's biggest gap.

**Way through (speculation).**
- New within-artist melodies with covers.
- On builds, gate repeats to the real range and require rhythm to repeat more than pitch. Prediction: realness rises past the plain gate's 0.5 log-odds.

## Asked every pass
1. **What did the search find that no imaginer proposed?** Repeated notes as a positive mark. The Listener's numbers were about time and information; repeated notes had only been a control.
2. **What does the engine still lack?** The six run-13 gaps, unchanged; rhythm repeating more than pitch; the arch (median area +0.04 against −0.11).

## Peaks (added after the peak test)
The song-as-a-peak test ran and gave a clean answer in two parts. On the notes alone, real melodies beat about 82% of their one-note neighbours under a model of other artists' melodies, about 17 points more than shuffled copies with the same repeats; the engine's melodies sit about 7 points lower than real ones on that score, and real melodies are much more often better forwards than backwards (77%) than the engine's (53%). So "every note is where it has to be" is measurable, and real hits have more of it than the engine. Against covers it was killed (+0.007, SE 0.007, against +0.03): well-formedness is what hits share, not what marks the covered ones. Delete it as a mark of greatness; keep it as a yardstick for the engine.
