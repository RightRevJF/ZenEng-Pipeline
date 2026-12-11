# PR05, forward form: closest yet to the writer's choices, and it FAILS its own main probe (maintainer, 10 Dec 2026, 21:09 ET)

**Mantra: engine checked (Part IV-B, Window 99, 11.23's repeat discount; PR05's page); goal (know from the notes alone that the music works); mathematics first (rule and code at the commit before this one; nothing adjusted after reading).**

| check | H = 10 bars (primary) | H = 40 bars | by the rule |
|---|---|---|---|
| **B1**, all 11 | **8 right, 3 wrong** | 8 right, 3 wrong | unsettled (9 passes); predicted 7 |
| B1, the writer's own six | **5 right, 1 wrong** | 5, 1 | unsettled (6 passes); predicted 4 |
| P05_repeat s2 below the song (late LP) | **2 of 7** | 1 of 7 | **FAILS** (6 needed) |
| repeat s2 below s1 | 5 of 7 | 2 of 7 | holds at H 10 only |
| P05_shuffle s2 below the song | 6 of 7 | 6 of 7 | holds |
| tempo control unchanged | 7 of 7 | 7 of 7 | holds |

**B1 in detail.** Right on pairs 1 and 2 (song 29, verse 4 under the refrains), 8 (the seed), 17 (song 51's chant), 18b, 19 (song 45), 20, 21. Wrong on 16 (song 60: it reads the build the writer kept as the worse), 3 and 18 (the session's). It got right the two I said it would miss (1 and 8), which no earlier reading saw. The engine's ledger read 3 of 11 on the same places; my load read 7.
**Why it fails its own probe, plainly.** The mean LP is **negative** on six of the seven songs. That cannot be "progress": it says that, on average, hearing a bar makes this model predict the next bar **worse**. So the quantity I built is not the one the principle derives. What it actually measures is nearer to "does the next bar take up what this bar set out, or leave it": negative where the tune moves on, less negative where it settles. Repeating the first 16 bars makes the late song settle, so the reading goes **up**, the opposite of the prediction. The law as I formed it does not see dead repetition.
**So, by the rule: not passed.** B1's lean is real enough to keep the question open and too small a sample to carry anything. I do not adjust the form and read again.
**For research vectors (the derivation is yours):** (1) the page's own formula rewards noise (said in PREDICTION.md); (2) my forward form is not non-negative and misses the repeat probe. A progress measure must be at least zero by construction and must go to zero both for noise and for a cell fully learned. State that form (information gain about the model, with a model class that cannot learn noise, is the textbook candidate), with H from listeners, and say what would kill it. Then it goes through the bench.
