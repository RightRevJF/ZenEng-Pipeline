# The bench's table (every reading, the same four checks; rules in BENCH.md)

| reading (folder) | B1 all 11 | B1 writer's 6 | B1 session's 3 | B2 (breaks; control) | B3 CoCoPops within song | B4 rated seven | standing |
|---|---|---|---|---|---|---|---|
| Module 11.23's melody channel, percentiles recomputed (`ledger_11_23/`, 10 Dec) | 3: out | 1: out | 2 | 0.60: unsettled | RS −0.041: killed | fails | not a judge (as fix 1.1 says) |
| the same, the paper's printed numbers (off scale on our model) | 4: out | 1: out | 1 | 0.57: out | RS −0.037: killed | fails | not a judge |
| PR01 the protected voice, CLEAR (`pr01/`, 11 Dec) | 0 (1 readable, wrong): out | 0: out | 0 | 14 of 14; **control moved 5 of 7: out** | not read | fails (54, 55 cover the voice most) | out as written; the octave-down control is not neutral for a register-dependent band |
| PR01, OVER | 0 (1 readable, tie): out | 0: out | 0 | 10 of 14, 5 of 7 tell; control moved 2 of 7: out | not read | fails | out (my transitive merge) |
| **PR03 heightened speech, FIT (`pr03/`, 11 Dec)** | **8: unsettled** | 4: unsettled | 3 | **14 of 14; control 0 of 7: passes** | NUCLEUS_PEAK +0.006: unsettled | fails (the nines fit worse than V3) | **a check that sees broken settings; not a judge** |
| PR03 away from home (`pr03_cocopops/`, 11 Dec): FIT on 77 CoCoPops songs' copies | - | - | - | **k5 0.856, 60 of 73 songs tell; control 0 of 74: passes the floor** (k10 0.932 reported) | - | - | **floor away from home with words: tests 1 and 2** |
| PR05b learning progress as predictive information, w_inf 0.3 (`pr05b/`, 11 Dec; 0.1 the same) | 2: out | 0: out | 2 | **LATE on repeat 0.50, 3 of 7 tell: out; LP on shuffle 0.43, 3 of 7: out**; tempo control 0 of 7 | not read | fails (52 above 76); 10 of 12 relations | **killed by its page's own repeat rule** (one Markov order takes all the weight; order 0 makes IPI zero) |
| **PR06 sections against the adaptation level, FL (`pr06/`, 11 Dec; τ 20 s of record, 60 s in `pr06_t60/`)** | 3: out (τ 60: 4) | 1: out | 1 | **6 of 6; control 0 of 7: passes** | +0.074 (p .095; τ 60 +0.103, p .033): **below power (0.10); not killed by its page's rule** | fails (52, 55 carry a let-down; 76 has no chorus) | **a check that sees a lowered chorus; a lead on arousal; not a judge** |
| PR06 away from home (`pr06_cocopops/`, 11 Dec): FL on 65 CoCoPops songs, middle chorus down a minor third | - | - | - | **0.80, 52 of 65 tell; control (up a tone) 0 of 77: passes the floor** (τ 60 0.815) | with loudness and place: +0.088 (τ 60 +0.113), reported | - | **floor away from home: tests 1 and 2**; half of real choruses break law 1 at δ 1 |

B2 for the ledger rows was the interim reading on T1's copies without controls. Next through it (ORDER_songs_first.md): PR01b, PR07, PR09, PR10, PR08; `load.py` last.
