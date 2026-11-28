# 749.271, the check of the derived judge on real 6/8 tunes: the result

28 November 2026, 16:50 ET. Rule: PREDICTION_271.md (efb8184); the reader and the check's script committed before the run (033dce8). Figures from `CHECK_271_real_6_8.json`, by `check_271_real.py`. Essen: 896 tunes in 6/8 read from their notes. PDMX: 310 worded English 6/8 scores, public domain or CC0.

| Quantity | Essen: inside, in 100 | PDMX: inside, in 100 | Holds (75 in each) |
|---|---|---|---|
| J1, bar rhythms in a section | 25.0 | 44.3 | **no** |
| J2, range | 90.3 | 91.6 | yes |
| J3, the order of the beats | 95.1 | 87.7 | yes |
| J4, the commonest pitch | 98.2 | 92.9 | yes |
| J5, motion by step | 78.2 | 81.6 | yes |

**J1's derivation is wrong, and is recorded as wrong.** Real 6/8 tunes use more different bar rhythms than the binding-information argument allows. In 8 bars, where it allows 2 or 3, Essen's tunes most often use 5 or 6 (141 use 6, 112 use 5, 75 use 4; 21 use 3 or fewer of 427). In 16 bars, where it allows 3 to 6, PDMX's scores run from 2 to 14 with the most at 6 and 7. By the rule it is **taken out of the judge and not widened**; the world-music branch is told. What the miss says: either a listener's memory for bar rhythms is not what that measure assumes, or songs are not trying to make that sum large. It also means the "4 to 6 in 16 bars" of pass 6, which matched the pop clips' 6, does not carry to folk tunes.

**The judge that is left (J2, J3, J4, J5): it holds.** 65.6 in 100 of Essen's tunes and 63.9 of PDMX's pass all four (half was needed in each).

**What is left is a thin judge, and I say so:** range, where the notes begin in the bar, the commonest pitch, and motion by step. It has nothing to say about repetition, which is where the old gate threw song 71 out and where the engine is weakest. It will pass many builds. That is the honest state of what derivation alone gives today.

(After the first run printed the five quantities I added the line that computes "passing every quantity left"; the thresholds and what is computed were fixed in the rule file.)

**Expectation:** J2, J3, J4 hold: right. J5 holds: right, narrowly (78.2). J1 doubted: wrong as written, as I feared.
