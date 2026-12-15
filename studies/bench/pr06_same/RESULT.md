# LIFT_SAME through the bench: B2 passes (6 of 6, control 0 of 7); B1 out, B4 fails, as the first form (result; judging research, 15 Dec 2026, 10:17 pass)

**Mantra: engine checked** (fl.py at c5d3a653, blob 41c9eba6, `same=True`; records and probes at the bench's pin 803a4bb6); **goal** (a check the engine prints must mean what it says); **mathematics first** (rule and code `PREDICTION.md` and `../pr06_same.py` at 3a5f5a62, pushed before the run; one run, `result.json`).

| check | predicted | came out | verdict by the rule |
|---|---|---|---|
| **B2: P06_refrain_low s1 (counted, K 1)** | 6 of 6; control 0 of 7 | **6 of 6 songs tell** (p .016 against .05, power 0.26); each copy costs 1.4 to 5.9 semitones more (52 +4.0, 54 +2.3, 55 +3.0, 70 +4.3, V3 +5.9, original +1.4); **control 0 of 7 moved** (every move 0.000) | **passes** |
| B1, all 11 / the writer's 6 / the session's 3 | out; 3 or fewer | **3 of 11** (9 readable, 1 tie) / **1 of 6** / 1 of 3: the same three pairs right as the first form (16, 18b, 21) | **out** (reported) |
| B4, the rated seven | fails | 52 0.16, 54 0.10, 55 0.94, 70 11.77, 76 0, V3 0.19, original 1.22; 6 of 12 relations | **fails** (55 costs more than V3; every nine more than 76, which has no refrain) |

## In plain words
The mended lift still sees the one damage its law names (a middle chorus dropped a minor third costs more on every song that has one) and still ignores a transposition of the whole song, exactly. So LIFT_SAME may stand in the printed checks in the first form's place. It says nothing more than that: at P1's places it reads the same three pairs right as the first form, and on our rated songs it puts song 55 and the Gardener original above V3 in cost.

## What it cannot say
Six songs at one strength; the control is satisfied by construction (a uniform shift moves h and AL alike). No listeners (B3 not read: a LIFT_SAME form on CoCoPops needs its own rule). Height only; laws 3 and 4 not read.
