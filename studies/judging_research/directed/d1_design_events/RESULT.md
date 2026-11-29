# d1_design_events: result. None of the five design events marks the songs other artists take up

Rule: PREDICTION.md, committed and pushed (9dea5dae, 12:08 ET; its text says "about 12:20 ET", a slip in the time stamp only) before the outcome was joined. Run once. K = 5, α .01. Every number in result.json.

| Design event (notes only) | Predicted | Came out (SE, p) | Halves | Logit | Second outcome (FIT) | Verdict |
|---|---|---|---|---|---|---|
| The top note sung once (share of clips) | +0.02 | **−0.008** (0.007, .28) | −0.015, 0.000 | −0.06 | +0.012 | **killed** (counted, 9,585 songs) |
| The top note sung late | +0.02 | **−0.000** (0.007, .96) | +0.006, −0.008 | +0.002 | −0.051 | **killed** (counted) |
| A rest of a bar or more before the top note | +0.02 | **−0.002** (0.010, .85) | 0.000, −0.004 | −0.002 | −0.011 | **killed** (counted; rare, about 1% of clips) |
| The chorus's lift over the verse | +0.02 | +0.008 (0.017, .63) | +0.005, +0.024 | failed | −0.001 | estimate (1,490 songs) |
| The chorus's opening figure at the head of its other lines | +0.02 | +0.001 (0.013, .93) | −0.004, +0.004 | −0.003 | +0.014 | estimate (4,268 songs) |

**Said plainly.** Among one artist's songs, those whose top note is sung once, or late, or after a silence, are not taken up more by other artists; the counted three are killed cleanly (their realised SEs, 0.007 to 0.010, were smaller than the 0.011 the power rule assumed, so the tests were sharper than planned). The chorus's lift and a returning chorus head lean nowhere, on too few songs to say more.

**What it means for the design layer.** These events are not what separates hits that travel from hits that do not, at least as they show in a user-chosen section's notes. That does not make them wrong for a song: run 13 to 16 found the same for every mark of realism (phrase length, the information value, the peak score, rhythm over pitch). They are craft that all hits share in some measure, not a lever on uptake. The design layer's case rests on making the engine's songs hold together like song 32, which is a different question from what this outcome measures.

**What it cannot say.** Clips are sections a Hooktheory user chose, not whole songs; "the top note" is per section, not per song; F4 rests on about a hundred songs' clips; all songs were seen before (these features never were); nothing here is about ears.
