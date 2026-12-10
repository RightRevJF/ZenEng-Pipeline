# The bench's first reading: Module 11.23's melody channel, rebuilt from the paper (rule file; judging research, 10 Dec 2026)

**Mantra: engine checked** (Module 11.23 at L16628, amended v52 fix 1.1 at L16630 and v53 fix 2.2 at L16632, its four flags at L16634, Window 46's melody model at L3737, the glossary at L22074 and L22080: all quoted in `PAPER_11_23.md`; 11.23's code and calibrations are not held, `studies/ears/EARS.md`); **goal** (know from the notes alone that the music works: this puts the engine's own attentional ledger through the bench's four checks first, as the maintainer ruled at 17:17, so every later principle has the paper's own answer to beat); **mathematics first** (the ledger's formulas are the paper's, written below before any record is read by this code; the predictions are at the end).

Written, committed and pushed before `ledger_11_23.py` or `bench.py` has read any record, place, copy, rating or mark. The checks and their verdict rules are `../BENCH.md`, fixed for every reading.

## The reading, exactly (every number cited to the paper)

**Notes in form order; the context crosses section boundaries** (L16628: "the ledger runs in form order and its context crosses section boundaries").

- **The expectation model.** Window 46's melody model as this repository holds it: `lib/pop/pop_ppm.pkl`, `measures.PPM`, orders 0 to 3, Witten–Bell blending, symbols (scale degree against the key in force, interval to the previous note clipped to ±12; the first note's interval 0). **Departure, said now:** the paper's model (L3737) combines an interval viewpoint and a scale-degree viewpoint as a product of experts over the pitches within an octave; ours is one joint (degree, interval) viewpoint. Its training set is not documented in the repository. Two consequences are declared: our IC and entropy sit on a different scale from the app's, and every CoCoPops song may be inside our model's training set (the paper's model was trained on CoCoPops at triple weight too).
- **Each note's surprise:** IC = −log2 P(note | the previous three symbols), P as `measures.PPM.prob` gives it (the engine's composite reads it the same way).
- **Each note's entropy:** H = the Shannon entropy of the model's probabilities over its alphabet (265 symbols) in that context, normalised to sum to 1.
- **A bar** is read when it holds a sung onset and at least one note precedes its first onset. The bar's **largest melodic surprise** is the largest IC among its onsets (L16628: "the largest melodic surprise"). Its **trailing entropy** TE is the mean H of the 8 notes before its first onset (fewer when fewer exist) (L16628: "the trailing entropy of the previous 8 notes"; Window 67 §1: "entropy from a variable-order model").
- **Precision** = 1.0 at the corpus p10 of TE, 0.4 at its p90, linear between, held to [0.4, 1.0] (L16628, L22074).
- **Registered surprise** RS = the bar's largest IC × its precision (L16628).
- **Nominal DU** (L16628): melodic, 1 when the bar's largest IC is at or above the corpus p75, 2 at or above p90; rhythmic, 1 when half or more of the bar's onsets are off the beat (an onset off the beat: its place in the bar is not a whole number of beats; the beat is a quarter, or a dotted quarter in x/8). **Harmonic DU: absent** (the chord model is not held; the maintainer's 17:17 ruling).
- **Registered DU** = melodic DU × precision + rhythmic DU. The paper multiplies "each channel's spend by its precision" (L16628) and defines precision only for the melody and chord channels, so the rhythmic DU is carried unweighted (declared).
- **Flags** (L16634): **wasted** when the bar's nominal DU is above 0 and its precision is at or below the corpus p25 of precision ("the quarter of real bars with the least precision"); **ceiling** when RS is above the corpus p90 of RS. **Not built:** *unheard* (needs the load index's streams on Fairnie's gradient, not defined for a two-stream record); *unspent* (needs the hook and the type's per-moment ceiling); the two harmonic ledgers and the capture events (no chord model; capture needs a demo). Said now, so no one reads this as a test of those.
- **A bar's flag** = 1 when wasted or ceiling, else 0.

**The corpus percentiles.** Two versions, both run, both counted:
- **LEDGER (of record):** every percentile recomputed with our model on a corpus, as the paper defines them (fix 2.2 at L16632 says the thresholds must come from real songs, not from the song's own percentiles; the printed numbers are the app's model's percentiles and need not hold on ours). The corpus is CoCoPops' 100 `.varms.hum` melodies, read by J6's `parse` (notes and bars only; no rating is read to calibrate): p10 and p90 of TE; p75 and p90 of the bar's largest IC; then, with that precision, p25 of precision and p90 of RS. numpy's default percentile.
- **LEDGER_PRINTED:** the paper's numbers verbatim: TE p10 1.549, p90 2.067; IC p75 7.248, p90 9.005; wasted at precision 0.543 or below; ceiling RS 6.913.
Reported beside, deciding nothing: the shares of CoCoPops bars past each printed number under our model (a check of scale: the paper's own shares are 10%, 10%, 25%, 10%, 25%, 10%), and the recomputed percentiles.

## Through the bench

- **B1:** the place's cost = the mean bar flag over the read bars at the place, each side at its own bars.
- **B2 (interim, T1's copies of our seven songs):** the song's cost = the mean bar flag over its read bars. Scope, the kinds that change the voice's pitches or onsets: k1_lines, k2_sections, k5_even_rhythm, k6_random_pitch, k7_title_returns, k10_keyword_passing, k12_line_flat, k13_return_removed.
- **B3:** the bar value is **RS**, predicted **higher arousal** (Table AX, L16634: "melodic registered surprise points the right way (0.267, p 0.0605)"). Also reported, not counted: the bar's largest raw IC.
- **B4:** the song's cost, as B2.
- Keys: each record's own key; the two Gardener records (which carry none) are read in D minor with the turn to D major at bar 55, as the maintainer's V1 run read them.

**Counted alpha-tests:** B2 and B3 for each of the two versions, **K = 4, alpha = .05/4 = .0125.** B1 and B4 are the bench's count rules.

## Predictions (before any record is read by this code)

- **B1: out**, about 3 to 5 of 11 right; of the writer's 6, about 2. The writer's set-aside sides are mostly too little (the chants of 51 and 49, the talky one-note verses of 60's option): a chant spends no DU, so it raises no flag, and the flag the paper has for too little (*unspent*) is not built. Ties go against.
- **B2 (interim): out**, a share near 0.35 to 0.45. Random pitch (k6) raises ceiling flags (right); flat lines (k12) and even rhythm (k5) lower the DU and so the flags (wrong); shuffles move little (ties).
- **B3: RS positive and small** (about +0.02 to +0.05 sd per sd), **unsettled**; the paper's own test was p .06 on 214 songs with its model, and Window 46 found melodic IC flat.
- **B4: fails** more likely than not; no confident direction (the ledger is information by fix 1.1, and the nines' melodies are not plainer than V3's).
- The two versions agree in sign on every check.

## What it can and cannot say

It can say whether the paper's own ledger, as far as we can rebuild it (the melody channel and the rhythmic DU), puts the writer's set-aside side worse at his named places, sees T1's damage, follows CoCoPops listeners' arousal within song, and keeps the nines above V3 and 76. It cannot speak for the chord channel (Window 46's finding lives there), the two ledgers, the capture events, *unheard* or *unspent*. By fix 1.1 the paper itself already calls the ledger information that moves no rank; a failure here agrees with the paper, and a pass would be the first evidence that it should judge. Every CoCoPops song may be inside our model's training data; P1 is one ear and about twenty choices; the rated songs are seven. Run once; if the code does not do what this file says, the first run stays of record, the fault is declared, and both runs are reported.
