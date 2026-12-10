# The bench's first reading, Module 11.23's melody channel: result (judging research, 10 Dec 2026, the 18:17 pass)

**Mantra: engine checked** (Module 11.23 and its amendments, Window 46, Table AX: `PAPER_11_23.md`); **goal** (know from the notes alone that the music works: the engine's own ledger is the first thing every new principle must beat); **mathematics first** (rule `PREDICTION.md` and `../BENCH.md` at f34e716d; code at b34b4bb2, both pushed before anything was joined; run once; `result.json`).

## The table

| reading | B1, all 11 | B1, the writer's 6 | B1, the session's 3 | B2 (interim: T1's copies, no controls) | B3, CoCoPops arousal within song | B4, the rated seven |
|---|---|---|---|---|---|---|
| **LEDGER** (of record: percentiles recomputed with our model) | **3 of 11: out** | 1 of 6: out | 2 of 3 | 0.60 of 108 pairs, 6 of 7 songs tell, p .06: **unsettled** | RS **−0.041** sd per sd (t −2.41), all 4 raters negative: **killed** | **fails** (76 reads cheapest of all; the original dearest); 5 of 12 relations |
| **LEDGER_PRINTED** (the paper's numbers verbatim) | 4 of 11: out | 1 of 6: out | 1 of 3 | 0.57: **out** | RS −0.037 (t −2.35), 4 of 4 negative: **killed** | **fails**; 4 of 12 |

K = 4 (B2 and B3 for each version), alpha .0125. B3 rows 6,705 bars in 97 songs, power 0.55. B2 power 0.21 (7 songs).

## Predicted, and what came out

- **B1: predicted out, 3 to 5 of 11; came out 3 (LEDGER) and 4 (PRINTED).** As predicted, the set-aside sides that were too little read as no worse: song 51's chant (pair 17) and 60's one-note verses (pair 16) carry *fewer* flags than the kept sides, because a chant spends no surprise, and the paper's flag for too little (*unspent*) is not built. The writer's 6: 1 right (pair 1 under LEDGER; pair 19 under PRINTED).
- **B2: predicted out near 0.40; came 0.60 (unsettled) and 0.57 (out).** Better than predicted, and partly for a reason not foreseen: even rhythm (k5) reads right 14 of 14 under LEDGER, though it removes off-beat onsets. Flattened lines (k12) read wrong, as predicted (4 of 12; PRINTED 1 of 12). Random pitch (k6) only 9 of 14.
- **B3: predicted a small positive, unsettled; came negative and killed.** Within song, bars with more registered surprise draw *lower* arousal (−0.041 sd per within-song sd), and raw surprise points the same way (−0.023, t −1.59, not counted). The paper's Table AX (+0.267, p .06, its own model, 214 songs) does not reproduce here.
- **B4: predicted fails; it fails.** The ledger flags the plainest song (76) least and the Gardener original most; any nine costs more than 76.
- **The two versions agree in sign on every check, as predicted.**

## How firm, and what it cannot say

- **The scale check settles which version to believe.** Under our model the printed numbers are far off: 75% of CoCoPops bars sit above the printed p90 of trailing entropy (the paper's share is 10%), 85% are "wasted" (25%), 37% and 31% pass the surprise thresholds (25%, 10%). Recomputed on CoCoPops with our model: entropy p10 1.856, p90 2.547; surprise p75 10.95, p90 18.93; wasted at precision 0.515; ceiling 13.41. So LEDGER is the ledger as the paper defines it, on the model we hold; LEDGER_PRINTED mixes two scales and is reported only because the rule counted it.
- **This is the melody channel and the rhythmic DU only.** Window 46's finding lives in the chord channel, and the two ledgers, capture, *unheard* and *unspent* are not built. Our model is one joint viewpoint, not the paper's product of experts, and every CoCoPops song may be in its training set. B3 is arousal, not liking; 100 songs, not 214.
- **What it does say:** the engine's own ledger, as far as we hold it, is not a judge on any check, which is what the paper's fix 1.1 already says ("information ... none of it moves a candidate's rank"). Its one measured claim, that registered melodic surprise raises arousal, reverses on our model. Every later principle on the bench has this row to beat.
- **Found while building B1, against V1 (not this reading):** PLACES.json's bars are 1-based (make_places.py), but `studies/information/run_v1.py` matches them against 0-based bar indices first, so V1 read each place one bar late. The bench converts them (b − 1).

Run once; nothing was changed after the join.
