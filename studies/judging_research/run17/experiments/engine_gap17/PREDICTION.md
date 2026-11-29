# engine_gap17: the engine's 4/4 melodies against real hit melodies, fresh builds, rule trials (no outcome)

Written before the comparison is run on these builds. This is also step 1 (notes first): the engine on main is unchanged since run 15 (lib tree c8b590f3 at main 5867ab47), so P1 and P2 are replications. The Geometer (gr_recip, gr_cyc, sp_beta) and the Listener read builds 0-149 of songs 50-61 of the same files; the run uses up to 150 survivors a song after a seeded shuffle, as run 16, so some builds were seen by them; P4 and P5 are partly seen.

**Builds:** the committed metre engine, read only (/home/claude/mainro), 1,500 builds each for songs 50, 54, 55, 58, 60, 61, 62, 66, seeds 3600 + song. Real: 14,747 4/4 within-artist Hooktheory clips (features15, first 8 bars) with geo16 and geo17 on the same windows. Discriminator, folds, gap rule, rule trials and sorting rule: run 16's engine_gap16 (copied in run.py).

**Checks (written first):**
- P1 (replication): out-of-fold AUC at least 0.90.
- P2 (replication): at least 4 of run 13's six headline gaps still open by half.
- P3 (run 16's first principles): the gate on rhythm repeating more than pitch (inf_nr_rmp on the real side of the real 25th percentile) raises realness by at least +0.5 log-odds (P3a) and closes at least 40% of the commonest-pitch gap (P3b).
- P4 (new): a gate on the pitch graph's shuttling (gr_recip at or below the real 75th percentile; gr_recip is not in the realness model) raises realness by at least +0.3 log-odds.
- P5 (partly seen): gr_recip separates real from engine with AUC at most 0.40 (the engine shuttles more).
- Every gap item gets a rule trial and is sorted "a gate can fix now" or "only a change to the generator can fix it" (keeps 10%+ of builds in 6 of 8 songs and gains 0.3+). Readings: the 4/4 bar-cell table (tweak C); the gap list beside run 16's.
