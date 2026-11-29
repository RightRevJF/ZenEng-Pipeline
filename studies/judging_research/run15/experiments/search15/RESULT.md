# search15: result (three confirmations, all estimates; all three landed on or past their predictions)

**Discovery** (two thirds of artists, both sources pooled: 9,348 songs, 9,268 in the model, 2,152 artists). 1,128 candidates from 47 universal features (key-free and metre-free) and their differences; 780 past the notes-side gates (333 failed clip stability, 6 renamed pitch-class entropy, chord repetition or length, 9 sat too near a ledger formula). **This time the search found more than chance:** 5 formulas at p < .001 where 0.8 were expected, 40 at p < .01 where 7.8 were expected (the candidates overlap, so these are not 40 independent finds). 12 of the top 25 use this pass's new information or geometry operators.

Almost every top formula is built on one plain feature: **repeated notes** (unison_share, the share of steps that stay on the same pitch), with more repeated notes going with more uptake by other artists within artist, set against how much information a note carries.

**Confirmation** (held-out third, md5(artist + "run15") mod 3 == 0: 5,085 songs, 1,112 artists; 3,102 Hooktheory, 1,983 Lakh). Prediction = half the discovery β. Power at α .0083 from SE 0.0151: 0.08 to 0.11, under the 0.2 floor, so by the rule written first every confirmation is an **estimate**.

| Formula | Predicted | Came out (SE, p) | Hooktheory alone | Lakh alone | Halves |
|---|---|---|---|---|---|
| repeated notes − information a beat (unison_share − inf_bpb) | +0.021 | **+0.027** (0.015, .071) | +0.024 | +0.032 | +0.005, +0.048 |
| steps − repeated notes (step_share − unison_share) | −0.018 | **−0.025** (0.013, .051) | −0.020 | −0.034 | +0.002, −0.045 |
| repeated notes − information a note (unison_share − inf_Hjoint) | +0.018 | **+0.034** (0.014, .014) | +0.028 | +0.044 | +0.011, +0.055 |

Said plainly: all three leaned the predicted way on the held-out artists, at or above the predicted size, on both sources separately. None clears the bar (.0083), and the power was too low to count, so this is the firmest lean the search has shown, not a confirmation. The three overlap (each is repeated notes against something). The conditional logit converged for the first (+0.087, same sign) and failed for the other two. Second outcome (the age-adjusted cover rate, 687 Hooktheory held-out songs): +0.026, −0.002, −0.001, near zero.

**What it cannot say.** These songs were all seen before (joined in earlier runs). Repeated notes have been a control in earlier runs, never a hypothesis, so this is a new lead, not a replication. It runs against the engine comparison's direction: the engine repeats notes too often (0.39 of steps against real 0.18), yet among real songs by the same artist, the ones with more repeated notes are taken up a little more.
