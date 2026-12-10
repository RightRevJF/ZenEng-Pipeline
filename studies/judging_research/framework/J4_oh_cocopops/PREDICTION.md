# J4-cc: STRESS_BEAT, RETURN_KEPT, HELD_FIT and LINE_END_HOLD on the CoCoPops songs' damage, a test with words away from home (rule file, judging research, 10 Dec 2026)

Written and pushed before any of these measures is read on any CoCoPops record, original or copy. The maintainer, 02:40 (10 Dec): "read
STRESS_BEAT, RETURN_KEPT, HELD_FIT and LINE_END_HOLD on them, rule file first"; 08:48, item 3: "on the 770 CoCoPops copies (no need for the 16
mixed-metre songs yet)". **What this window knows before the run:** the songwriting session's floor on our seven songs (`order_harmony/`: all four
pass at home); J4-oh on the 20 Hooktheory songs (LINE_END_HOLD 0.93 passes on k5; HELD_FIT 0.70 unsettled; STRESS_BEAT and RETURN_KEPT unreadable
there, no words); test songs' counts (`studies/framework/degraded/COCOPOPS_COUNT.md`). No measure in this file has been read on a CoCoPops record.

## The pairs

Test songs' copies, rebuilt this pass outside the repository by `studies/framework/run_cocopops.py` (blob bf44b185, with `cocopops_to_record.py`
fc8b4c50 and `degrade.py` e46fc2f3, the same on main and luthier-v8-stage1) from the CoCoPops clone (commit 0958afa6; CC BY-NC 4.0); the counts
file it wrote is identical to the one on main. 77 songs, 770 manifest entries, 695 copies made (clean or partly); kinds k5, k10, k6, k7, k13 at
strengths 1 and 2. Every made copy is paired with its own song's record.

## The measures (the code read as is)

`studies/framework/order_harmony/oh_measures.py`, blob cf55fd62 (the same on main and luthier-v8-stage1), imported read-only from the worktree of
luthier-v8-stage1; `run.py` refuses if the blob differs. Each record is read with `oh_measures.Rec(record, key, turns)`, key = the record's
`key.key` (e.g. "D major"), turns = its `key.turns` with the bar numbers as integers (they matter to none of these four measures).

## Counted tests (K = 4, alpha = .05/4 = .0125)

The songwriting session's declared scopes (`order_harmony/PREDICTION.md`), less the kinds not made here:

| Measure | Scope on these pairs | Direction |
|---|---|---|
| STRESS_BEAT | k5, k10 | higher in the song |
| RETURN_KEPT | k6, k7, k13 | higher |
| HELD_FIT | k5, k6, k10, k13 | higher |
| LINE_END_HOLD | k5, k10 | higher |

## The verdict rule (J4-oh's, unchanged but for K)

A pair reads right when the song reads strictly above its copy (beyond 1e-12); **a tie reads wrong**. A pair where the measure is undefined on either
record is left out and counted. A song **tells** when more than half its in-scope pairs read right; N = songs with a defined in-scope pair. The
counted test: a one-sided exact binomial on the songs that tell, against 0.5, at alpha .0125. Power: exact binomial at alpha against a true telling
rate of 0.8, from the realised N; counted only at 0.2 or more.
- **Passes the floor (test 2, away from home, with words):** counted, p below alpha, and the pooled share of in-scope pairs read right 0.75 or more.
- **Out:** pooled share below 0.60, or half or fewer of the songs tell.
- **Unsettled:** neither.
Also reported, not verdicts: share by kind and strength; ties; the pairs binomial; each measure's readings on the 77 originals.

## Predictions

- STRESS_BEAT passes, about 0.80: k5 strong (even rhythm takes stress off the beats as often as on), k10 weaker (one syllable a line moves).
- RETURN_KEPT passes on k6 and k7 (about 0.85) but k13 ties often (a return re-contoured may not be a repeated word line); pooled about 0.75,
  a narrow pass or unsettled.
- HELD_FIT unsettled, about 0.65, as on Hooktheory: k6 strong, k5, k10 and k13 weak.
- LINE_END_HOLD passes, about 0.85: k5 near 0.9, k10 lower.

## What a pass can and cannot say

A pass is test 2 of the plan's three: the measure sees damage on real songs it was not built on, with words. It ranks nothing; these measures fail
test 3 on our rated songs. CoCoPops' transcriptions are of 77 Billboard hits, all seen songs. Run once; if the code does not do what this file says,
the first run stays of record, the fault is declared, and both runs are reported.
