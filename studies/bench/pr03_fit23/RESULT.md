# FIT_NO_PITCH and FIT3 through the bench: both pass B2 (7 of 7, 14 of 14, control 0 of 7); FIT_NO_PITCH reads P1's places 10 of 11 and the writer's 6 of 6, against my prediction (result; judging research, 15 Dec 2026, 10:17 pass)

**Mantra: engine checked** (pr03.py at c5d3a653, blob 2ed263c9, channels FIT2 and FIT3; records, T1's copies and P03_ctrl at the bench's pin 803a4bb6); **goal** (a check the engine prints must mean what it says); **mathematics first** (rule and code `PREDICTION.md` and `../pr03_fit23.py` at 3a5f5a62, pushed before the run; one run, `result.json`).

| check | predicted | FIT2 (FIT_NO_PITCH) | FIT3 (residual pitch) | verdict by the rule |
|---|---|---|---|---|
| **B2: k5_even_rhythm s1, s2 (counted, K 2, alpha .025)** | 7 of 7, 14 of 14; control 0 of 7 | **7 of 7 songs, 14 of 14 copies** (+0.08 to +0.47); control 0 of 7 | **7 of 7, 14 of 14** (+0.06 to +0.41); control 0 of 7 | **both pass** (p .008, power 0.21) |
| B1, all 11 / the writer's 6 / the session's 3 | unsettled or out | **10 of 11 / 6 of 6 / 3 of 3** (only pair 21 wrong) | 7 of 11 / 3 of 6 / 3 of 3 | FIT2: **passes the count rule** (reported); FIT3: unsettled (the writer's 6: out) |
| B4, the rated seven | fails | 5 of 12 relations | 4 of 12 | **both fail** (song 70 and the Gardener original read best) |

## B1, pair by pair (cost set aside / kept; higher is worse)
First form of record (`../pr03/`): 8 of 11, wrong on 1, 17 and 21. FIT2 turns 1 (−0.692 against −0.752) and 17 (−0.365 against −0.401) right; 21 stays wrong. FIT3 is wrong on 1, 16, 17 and 21.

## In plain words
Both mended forms still see even rhythm and ignore a transposed line, so either may be printed. The surprise is P1: with the pitch term left out, the words' fit to the beat and to note length picks the side the writer kept at 10 of P1's 11 places, all six of his own. I predicted unsettled or out. The residual-pitch form, which its author calls the faithful one, does worse there (7 of 11) than either.

## How firm, and what it cannot say
- **B1 was reported, not counted, in this rule.** Its pass line guards against a coin (9 of 11: 0.033; 6 of 6: 0.016), but about twenty readings have now been taken through B1, so one crossing that line by chance is not unlikely.
- **The eleven places are about seven decisions** (pairs 1 and 2 share song 29's kept side; 18 and 18b are song 49; 20 and 21 share song 43's kept side).
- FIT2 was built after the first form's B1 was known (8 of 11, wrong on 1, 17, 21), though to mend a fault on made-up lines, not to fit P1.
- The set-aside sides differ in more than setting, and the stress marks are the scansion's, not a listener's.
- **So it is a lead, not a pass of the plan's test 3.** Its check is out of sample: places not seen by any PROSODY_FIT form, under a rule posted first (the design-route places, once they carry bars, are the nearest; only 2 of those are the writer's).
