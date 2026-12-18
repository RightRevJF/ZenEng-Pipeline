# RULE for R1 of DIRECTION.md (18 Dec, 05:20 ET, before the run). The join as refrozen (7c6fc5e2), unchanged; an attack-style read, as round 2 was.
**Change:** inside each unit of the join's own cutting (`held.units`), turn round the unit's notes except its last (its close).
- **A2-first:** only in units the listener has never heard (φ = 0 at the unit).
- **A2-return:** only in units that are held (φ > 0).

**Songs:**
- test songs' `PT.songs(40)`;
- the solver's songs `equations.write(order, seed)` for A B A B and A A B A, seeds 1 to 10.

**Expected (DIRECTION.md, step 3):** on each set of songs, A2-first is lowered on more songs than A2-return, and by a larger median change in sd.

**False if:** A2-return is lowered on as many songs or more on either set. Then the max is not what hides the arrow.

One run; nothing changed after it.
