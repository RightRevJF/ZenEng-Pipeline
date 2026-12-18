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

## Read (03:30 ET, one run; `round2_join.py`). 40 made-up songs: Q mean 2.623, sd 0.325
| | Lowered on | Median change | Median size | Median among the originals | formulas' expectation | ours |
|---|---|---|---|---|---|---|
| **F2** | **0.97** | −0.52 sd | 0.52 sd | 25th | met | met |
| **A1** | **0.70** | −0.32 sd | 0.52 sd | 35th | met, at the line | met, at the top of 0.6 to 0.7 |
| **A2** | **0.50** | −0.00 sd | 0.31 sd | 45th | **failed** (≥ 0.6 asked) | **failed** ("lowered") |
| **A3** | **0.95** | −0.17 sd | 0.19 sd | 38th | **failed** (under 0.6 asked) | half: the loss is small (0.19 sd), but it is on nearly every song |

**Verdicts:**
- **The false-if line holds:** F2 and A1 are both lowered on 0.6 or more. The join mends F2 fully: same distances with the repeats gone now read lower on 39 songs of 40. **A1 is caught on 7 songs in 10:** random matter in a song's own pattern of returns stands at the 35th percentile of the originals. That is better than a coin, and not yet a clear separation. GOOD_MATTER's h stays on offer, untested.
- **A2 is a coin.** A unit turned round inside reads no lower. The store's arrow, which reads a whole field walked backwards (0.29 of itself), does not reach inside a unit of a made-up line. Neither design expected this.
- **A3: a varied return costs a little, on nearly every song** (0.19 sd on 0.95). At three quarters agreement it is still held, but the changed note also moves the tune stream, and the agreement falls below 1. The formulas window expected no consistent loss; we expected a small one. **The size is small; that it is everywhere is a finding.** The join has no term that pays variation, so it is only charged for it.
