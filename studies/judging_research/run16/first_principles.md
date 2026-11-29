# Run 16: first principles

29 November 2026. Recommendations only.

## 1. Bedrock
**Facts.**
- Keyed on music as a universal language. K = 7, bar .00714.
- **Passed:** lead16, run 15's lead (repeated notes minus information a note), +0.0385 (SE 0.014, p .005) against +0.03; halves, logit and both sources agree. Power 0.22.
- **Killed:** chant16, −0.0015 against +0.02.
- **Estimates:** search16's three picks landed almost on their predictions (+0.021, −0.017, −0.016). gap16: rhythm over pitch −0.004 (predicted +0.02); the arch −0.013 (predicted −0.02).
- **The search beat chance again:** 13 formulas at p < .001 where 1 was expected.
- **Notes only.** Engine unchanged: AUC 0.983, six run-13 gaps at the same sizes. On hits: chanted repeats failed (+0.037); figures return in seconds, not bars; phrase heads return 1.7 times as often as tails. Real melodies are self-consistent peaks (83% against the engine's 77%).

**Assumptions.** Uptake by other artists marks greatness; within-artist removes fame; Lakh skylines stand for the sung line.

## 2. Question every requirement
- **Yardstick.** The age-adjusted cover rate reads the lead at −0.003 and every pick near zero. Still disagreeing. Flag.
- **Notes only.** Keep.
- **Hits only.** Hits share rhythm repeating more than pitch, yet more of it brings no more uptake. Universals describe realism. Keep, for the engine.
- **The grammar.** It found more than chance again, but the lead leaned the wrong way in 3/4 and 6-beat songs (−0.042, SE 0.035). Flag.
- **The splits.** This pass's discovery two thirds and the run 16 third both overlap run 15's discovery (2,989 of the third's rows). A pass is weak, a kill firm.
- **Power floor.** Predicting half the discovery size keeps search picks near power 0.06: estimates forever. Flag.

## 3. Delete
- **Chant.** Failed on hits, against covers, and as a gate (+0.01). Hits time their whole rhythm evenly, not their repeats.
- **The form peak by blocks.** +2.2 against 8; real songs sit below a coin flip (0.467).
- **The combined gate's margin.** +0.16 against 0.2; the rhythm gate alone does nearly as much.
- **The 2.4 s memory value.** The typical return is 5.3 s. Only "seconds, not bars" survives.

## 4. Simplify
The lead passed, but its sharper reading, holding pitch-class entropy and tempo, went to −0.008 (SE 0.030). Its parts agree: information a note alone −0.042, repeated notes alone +0.018 (SE 0.013). That is close to run 11's passed finding, a simpler pitch spread.

**One sentence.** Among one artist's songs, those whose notes carry less information are taken up a little more by other artists; whether repeated notes add anything of their own is not shown.

**What is left.** A known lead plus a repeated-notes share too small to see. The engine already has less information a note (1.94 against 2.33) and more repeats than real songs: push only inside the real range.

## 5. The next cheapest killing experiment
**Do repeated notes add anything to pitch-class entropy?** No split is unused by both, and McGill holds chords, not the sung line. So run a renaming test on all songs with a beat time (about 12,200, both sources).
- **Model:** the chair's, with z(unison_share), z(inf_Hpc) and z(beat_sec) together. The one counted test, α .05.
- **Prediction:** unison_share +0.015 per SD. SE about 0.010, power about 0.3.
- **Kill:** +0.015 outside β ± 1.96 SE. Pass: p < .05, halves (md5(artist + "run17b") mod 2) and conditional logit the same sign.
- **Readings:** search pick 1; Hooktheory alone; the second outcome; non-4/4 songs.
- **Then the arch,** all songs, predicted −0.013.
- **Free, no outcome:** gate builds of 8 new songs on rhythm over pitch. Prediction: at least +0.5 log-odds; commonest-pitch gap at least 40% closed.

## 6. The obstacle and the way through
**Obstacle.** Every song has met the outcome; the one pass reduces to run 11's lead; the engine's gaps mark realism, not greatness.

**Way through (speculation).**
- New within-artist melodies with covers.
- Build to the real range first: gate rhythm over pitch, score pitch placement by self-consistency, return heads and figures within seconds. Only then lean toward less information a note.

## Asked every pass
1. **What did the search find that no imaginer proposed?** More repeated notes whose runs do not leave by step. The Geometer expected chant runs to step away; the search found the reverse.
2. **What does the engine still lack?**
   - The six run-13 gaps, unchanged on fresh seeds.
   - Rhythm repeating more than pitch: +0.125 against 0.000. Its strongest single gate is +0.63 log-odds.
   - The arch: real −0.11 against the engine's +0.04.
   - Self-consistency of pitch placement: the peak residual +3.2 points.
   - Heads repeating more than tails: 1.71 against 0.84.
   - Figures returning in seconds: real 5.3 s; the engine 10.9 s, copying whole lines by the bar.

*Orchestrator's note (after this file was written):* the experiment in section 5 was not run this pass. Written after this pass's results were seen, it would count in K and pass only as a lead, and by power it would be an estimate; frozen here, it can be run 17's one counted test at .05.
