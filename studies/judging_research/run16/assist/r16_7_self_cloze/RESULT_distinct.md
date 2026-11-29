# R16-8 (under 749.303): result. distinct() is written and meets every mark

Rule: PREDICTION_distinct.md (76a5e489, before the code). Added to `self_cloze.py`: `line_distance`, `distinct`, `distinct_song` (nothing else in the file changed). `test_self_cloze.py` now runs both rule files' marks (usage: `python3 test_self_cloze.py <third pool> <third reading> <song32_notes> <fourth pool> <fourth reading>`).

| Mark | Came out |
|---|---|
| 1. Equal to distinct_coherent.py on the fourth pool (80 seeded others a build), first 100 builds, and song 32's lines | met: 100 of 100 equal to the script's formula; song 32's 0.6314 equal to the json |
| 2. Identity 0, symmetric, in [0, 1], a transposed line at 0 | met |
| 3. One build, 33 lines, 80 others, under 1 s | met: 0.01 s |
| 4. The self-consistency marks still hold | met (all three) |

Said plainly: the first version of the test compared the first 100 builds against `distinct_coherent.json`, which stores only its top ten, so it checked one build, not a hundred. That was the test not doing what the rule says; it was fixed to the rule (the script's own formula, copied verbatim, recomputed for each of the 100) before this result, and the first run's output was "1 of 1 equal". No function changed between the two runs.

**For the maintainer:** copy `self_cloze.py` into `lib/luthier/` under 749.303. `distinct_song(lines, pool)` with the build's lines and the same lines from the other living builds; read with `score_lines` together (distinct prices the departure, coherent keeps it singable).
