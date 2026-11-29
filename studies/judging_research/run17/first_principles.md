# Run 17: first principles

29 November 2026. Recommendations only.

## 1. Bedrock
**Facts.**
- Keyed on music as a universal language. K now follows the brief's definition (estimates not in K): K = 2, bar .025. Run 16 used K = 7; both readings are reported.
- **Unsettled:** rename17, repeated notes with pitch information and tempo held, +0.0174 (SE 0.0091, p .055) against +0.015. Halves, sources and logit agree; it reverses run 16's small sharper reading.
- **Killed:** peak17 within artist, −0.0155 against +0.015, wrong in both halves and sources.
- **Estimates:** all three search picks landed on their predicted side; pick 2 (less pitch information plus more shuttling a-b-a) −0.027 against −0.015.
- **The search did not beat chance:** 0 formulas at p < .001 against 1.06 expected (runs 15 and 16: 5 and 13).
- **Notes only.** Engine unchanged. Hits pull a slipped note back 79% of the time, the engine 62%. Law 3 held on hits: twice the bits a note, half the notes a second (slope −1.14 against −1 ± 0.3); the engine −0.36. Caveat: note lengths enter both measures.

**Assumptions.** Uptake marks greatness; within-artist removes fame; Lakh skylines stand for the sung line.

## 2. Question every requirement
- **Yardstick.** The cover rate agrees with pick 2, not with rename17 or pick 3; at SE about 0.03 it settles nothing. Flag.
- **Notes only.** Keep.
- **Hits only.** Universals mark realism, not uptake. Keep.
- **The grammar.** The pitch-graph operator earned its place (5 of the top 25, pick 2). Keep.
- **The splits.** The search's excess moves with the split (5, 13, 0). Flag: a pass is a lead, a kill firm.
- **Power floor.** Picks sit at power 0.10. Keep the floor; confirm the best pick with a larger prediction or more rows.

## 3. Delete
- **The attractor as a sign of uptake.** O1 is the third of the realness family to fail against uptake (run 13, run 15's peak_o3, now O1). Sounding like a hit is not being taken up.
- **"The search beats chance" as a standing claim.** It failed on this split.
- **The rhythm gate's 40% claim.** It closed 38%.
- **Law 1 as a law.** It held, but it is algebra.
- **"A phrase closes on a note twice as long" as a rule.** Only 25% of phrases sit in the 2:1 band.

## 4. Simplify
One pattern keeps returning: run 11's simpler pitch spread, run 16's lead, all three picks now. Repeated notes kept two thirds of their size, but did not pass.

**One sentence.** Among one artist's songs, those whose tunes carry less pitch information lean toward more uptake by other artists; whether repeated notes or shuttling add anything of their own is not yet shown.

## 5. The next cheapest killing experiments
Run 18 is a paper pass; both can be frozen now.

**A. Law 3 with pitch-only bits (notes, no outcome, not counted; run this pass by the orchestrator as experiments/universals17/law3b.py, written after run 17's results, so a reading).**
- **Model:** run 17's code, bits a note from pitch intervals only, reliability-corrected as before, the same 3,139 songs; engine builds 150 to 299.
- **Prediction:** hits −1 ± 0.3; the engine above −0.6. A duration-only version beside it as a control.
- **Kill:** hits above −0.7: the run 17 slope was the shared durations; retire Law 3.

**B. Pick 2's second confirmation (counted; the bar .05/K set by run 18's chair; K = 1 would give .05).**
- **Model:** the chair's pooled model, z(inf_Hpc − gr_recip), on a fresh third md5(artist + "run18") mod 3 == 0 (about 4,900 songs). Two thirds of it is pick 2's discovery.
- **Prediction:** −0.020 per SD. SE about 0.015, power about 0.25.
- **Kill:** −0.020 outside β ± 1.96 SE. Pass: p < .05, halves (md5(artist + "run18b") mod 2) and the logit the same sign.
- **Readings:** each part alone; unison_share and turn_share held; each source; the cover rate.

## 6. The obstacle and the way through
**Obstacle.** Every song has met the outcome; the leads reduce to simpler pitch; the engine already overshoots each: fewer pitch-class bits (1.93 against 2.33), more repeats (0.387 against 0.18), more shuttling (0.75 against 0.62).

**Way through (speculation).**
- New within-artist melodies with covers.
- Build to the real range first; only then lean toward simpler pitch, inside it.

## Asked every pass
1. **What did the search find that no imaginer proposed?** Shuttling as a sign of uptake. The Geometer offered it as an engine fault; the search found that, within one artist, the song that shuttles more, with less pitch information, travels further.
2. **What does the engine still lack?**
   - The six run-13 gaps.
   - Rhythm repeating more than pitch: +0.125 against 0 (gate +0.68).
   - Self-restoring pitch: 79% against 62%.
   - Lines that travel: the 1/f slope 0.94 against 0.46.
   - Law 3's trade: −1.14 against −0.36.
   - Straight-eighth bars: 4.6% against 0.1%.

*Orchestrator's note (after this file was written):* experiment 5A was run this pass (experiments/universals17/law3b.py). Pitch-only slope on hits −0.57: killed by its rule (above −0.7); duration-only −0.70; engine −0.38. Law 3 in its strong form is retired; hits trade pitch information against speed about half as much as a fixed channel would, and the engine less. Experiment 5B is left for run 18's chair to freeze.
