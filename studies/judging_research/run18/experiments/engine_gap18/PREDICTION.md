# engine_gap18: the engine's 4/4 melodies against real hit melodies, fresh builds, rule trials (no outcome; written before the comparison is run)

**Builds.** The committed metre engine, read only (/home/claude/mainro at main 344ef437; lib/luthier/metre_engine.py blob 5037d14a, the same as runs 15-17; only design.py, harmony.py and parts.py were added, not wired into the metre engine). 1,500 builds each for songs 50, 54, 55, 58, 60, 61, 62, 66, seeds 4600 + song (survivors 349 to 651 a song). Up to 150 survivors a song after a seeded shuffle. The Geometer, Inventor and Skeptic read some of these builds for their pilots, so P4 and P5 are partly seen.
**Real.** 14,747 4/4 within-artist Hooktheory clips (features15, first 8 bars) with geo16, geo17 and geo18 on the same windows. Discriminator, folds, gap rule, rule trials and sorting rule: run 17's engine_gap17 (copied in run.py).

**Checks (written first):**
- P1 (replication): out-of-fold AUC at least 0.90.
- P2 (replication): at least 4 of run 13's six headline gaps still open by half (the engine has not changed: no narrowing expected).
- P3 (replication): the gate on rhythm repeating more than pitch gains at least +0.5 log-odds of realness.
- P4 (new, partly seen): near misses (nm_near) separate real from engine with AUC at most 0.35 (the Geometer: 0.29).
- P5 (new): a gate on nm_near (at or below the real 75th percentile) gains at least +0.3 log-odds.
- Every gap item gets a rule trial, sorted "a gate can fix now" (keeps 10%+ of builds in 6 of 8 songs and gains 0.3+) or "only a change to the generator can fix it". Readings: the 4/4 bar-cell table (tweak C); the gap list beside run 17's.
