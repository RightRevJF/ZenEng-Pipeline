# RULE, round 2 on the join (18 Dec, 03:20 ET, before the run). Test songs read the join first (EQUATIONS_CHECK 02:5x); the authors' own counterexamples follow.
**What is read:** the join as test songs composed it, unchanged: formulas 911f5ab2's `equations.py` with CLOCK = 1, KNOWN = 1, and LISTENER = research vectors' mended `held.phi` (0bb48b43 / 1e00d738).

**Songs:** test songs' `PT.songs(40)`, as in the formulas window's `attack_jj.py`.

**The changes:**
- **A1, A2, A3:** the formulas window's own `variant()` (`attack_jj.py`, unchanged), with seed 1717 as theirs.
- **F2:** research vectors' `substitute()` (`attack_round1_runs.py`, unchanged), with seed 5 as before.

**Expected, as written on the two design pages before anything was built:**

| | formulas' design | research vectors (JOIN_compare.md) |
|---|---|---|
| F2 (same distances, the repeats gone) | lowered on 0.8 or more, by over 0.3 sd at the median | lowered on 0.9 or more |
| A1 (any matter in the song's pattern of returns) | lowered on 0.7 or more | 0.6 to 0.7, at risk |
| A2 (each unit turned round inside) | lowered on 0.6 or more | lowered |
| A3 (every second hearing varied by one note) | lowered on under 0.6 | a small loss |

**False-if, as both pages had it:** F2 or A1 lowered on under 0.6. One run; nothing changed after it.
