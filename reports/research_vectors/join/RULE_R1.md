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

## Read (05:30 ET, one run)
| Songs | A2-first | A2-return |
|---|---|---|
| made-up, 40 | lowered on 0.93; −0.86 sd | lowered on **0.95**; −0.91 sd |
| solver, 20 | lowered on 0.70; −0.26 sd | lowered on 0.65; −0.24 sd |

**Verdict, as the rule set it: R1 is false.** On the made-up songs, held units turned round are lowered as often as new ones (0.95 against 0.93). **The max is not what hides the arrow, and DIRECTION.md's step 3 is withdrawn. Its "or" has no reason left to be tried.**

**What the reading shows instead (said once, not acted on):** turned round in the join's own units, all but the close, a unit's direction **is** read. On made-up songs it is read strongly: 0.93 to 0.95 of songs lowered, by almost a whole spread.
- The coin of A2 (0.50, formulas' `variant`) and of C1 (0.60) came from the probe. It turned only the *free* notes of the *first* module's units, keeping every note that could close (lengthened notes on strong places). Those notes carry most of the path's shape, so turning round the rest left the path nearly as it was.
- **So direction inside a unit is not a gap of the join on made-up songs, as A2 asked it.** It is weaker on the solver's songs (0.65 to 0.70, a quarter of a spread). It is there in both.
