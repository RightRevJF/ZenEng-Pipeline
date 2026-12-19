# RULE: the formulas window's TREND candidate, wiring and our cells (18 Dec, 22:30 ET, before the run)
**Wiring, read-only:**
- Under TREND, a fall is extended through a step back up while the step stays under the last high and the next low goes under the last low. Its share is then taken at the new lowest point, and the units of the step back count as away in the store.
- The pace of foresight is handled by a branch for the step-back units (line 167, "the pace of the fall so far"), so no division by a rise.
- A fall with no step back is untouched.
- `held_head.py` is ours. **Sound.**

**Cells** (shapes.py's generator, major; early and late summit, 12 seeds each): 3/4 held, 6/8-in-two plain, 4/4 plain. Their tunes are random walks of steps of ±1 and ±2, so their falls wander.

**Read:** "backwards higher" of 24, under the module of record (`equations_join_nobar`) and under TREND (`equations_join_trend`).

**Expected:** TREND lowers "backwards higher" in every cell: the random walks' falls wander, which is exactly the fault TREND mends. In 4/4 plain, under half.

**False (for this check) if** any cell reads higher backwards on more seeds under TREND.
