# Decisions made by the maintainer in the writer's absence, night of 28 to 29 November 2026

The writer, 20:15 ET, 28 Nov, verbatim: "I'm an going to sleep but I've left instructions for the other branches and you to work through the night without bothering to update me on anything until 4am tomorrow morning. If there are any decisions that need to be made between now and then, I'm entrusting YOU to make them, as your the boss in my absence. Just note the decisions that you made without me and bring me up to speed at four with what you've done."

**How I will use that trust (set down before any decision):**
- Every decision is written here when it is made: what, why, and how to undo it.
- Everything stays behind switches that are unset by default. Nothing is turned into the engine's defaults and no edition is cut before he has read the 4am briefing: that one step is prepared, not taken.
- Banked unseen lyrics are his test stock. I release one only when a fix has passed every seen lyric first, one at a time, ledger line first, run by the songwriting session.
- Rule first, counts before causes, misses recorded as misses: unchanged.
- No message to him before 4am.

| # | Time ET | Decision | Why | To undo |
|---|---|---|---|---|
| 1 | 20:3x | 749.278's ceiling on notes a second is printed as a watched figure tonight, not made a gate | The songwriting session asked for a derived ceiling; a figure for how fast words can be sung needs its source read, and I will not put one in from memory. The formula cannot write faster than an eighth to a syllable anyway | Derive it and add it as a gate behind the same switch |
| 2 | 20:3x | The hybrid's arms are run with the derived judge alone (LUTHIER_JUDGE_DERIVED=1), the two Essen on-beat floors out of the gate | The songwriting session ruled at 20:10, on the writer's 20:02 word, that the three Essen marks are watched figures in 6/8 | Set LUTHIER_JUDGE_DERIVED=2 |
| 3 | 20:5x | Songs 76 and 77 are to be run with LUTHIER_JUDGE_DERIVED=1 (the two Essen on-beat floors watched, not gates), the rest of the package as posted at 20:1x | The songwriting session's 20:10 ruling, on the writer's 20:02 word, made the three Essen marks watched figures in 6/8; the package I had posted minutes earlier still carried the floors as gates | Run with LUTHIER_JUDGE_DERIVED=2 |
| 4 | 21:0x | Song 76 is to be run on the same package song 77 passed on (the stock, the judge alone) plus 749.279's fix; the hybrid (the formula dial) gets its own fresh lyrics after | The writer's bar for building in is two fresh 6/8 passes; mixing a new generator into the second of them would test two things at once. The hybrid passed every seen lyric and deserves its own unseen test | Run song 76 with LUTHIER_FORMULA_SHARE=0.5 instead |
| 5 | 21:1x | Asked for two fresh 6/8 lyrics from the test-songs window (the writer's 20:12 word) for the hybrid's own unseen test at the dial 0.5; agreed in advance to their being run once each | The hybrid passed every seen lyric; an unseen test is the only one that counts, and song 76 is kept for the stock package | Do not run them; they stay banked |
| 6 | 21:5x | Took up 3/4 under the derived judge and the hybrid tonight (a check on real 3/4 songs, then three arms on the seen 3/4 lyrics); J5 (motion by step) failed on the pop clips and is out of the judge in 3/4 | The writer's words on emulation reach pop 3/4 as they reach 6/8; the songwriting session has stopped checking in until 04:00, so the order is mine. The rule file fixed beforehand that a failing quantity is taken out, not widened | Leave LUTHIER_JUDGE_DERIVED unset in 3/4: the package that passed songs 70 and 72 is untouched |
| 7 | 21:5x | No more scheduled check-ins before the 03:50 briefing; the work is done in long stretches | The writer asked twice not to be alerted; the songwriting session found its check-ins were what alerted him | Schedule check-ins again |

