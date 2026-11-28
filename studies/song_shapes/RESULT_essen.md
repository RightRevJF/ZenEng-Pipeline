# Song shapes, test 3 (German folk songs): result

Printed by `python3 -I studies/song_shapes/run_essen.py` at 2026-11-28T16:06:20 (code at b042ddc), which wrote this file and `result_essen.json`. The rule: `PREDICTION_essen.md`.

Titles 5151 (test half 2579, confirm half 2572). Versions per title: 4434 with one, 717 with two or more, most 92. In two or more collections: 245.
(The rule's own pre-join counts, 4,441 and 710, mixed counts made before and after the 16-note filter; these are the true ones.)

## The deciding test: arched phrases

| Half | Size (log versions per SD) | p, one-sided | n |
|---|---|---|---|
| Test | +0.0088 | 0.1211 | 2579 |
| Confirm | +0.0120 | 0.0359 | 2572 |

Power for a partial correlation of 0.05: 0.66. **Verdict: missed.**

## Reported, deciding nothing

Found in two or more collections (logistic), arched phrases: test half +0.0166, p 0.4366, 119 titles; confirm half -0.0580, p 0.7395, 126 titles.
