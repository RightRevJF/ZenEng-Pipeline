# RULE: the formulas window's PAIRS candidate, wiring and our cells (18 Dec, 00:00 ET 19 Dec, before the run)
**Wiring, read-only (equations.py 412 to 423, formulas at e396fc31):**
- Inside each section, every r-th line start (r = 2, 4, ... while r is under the most lines in any section) makes a rung "lines by r". The last end is closed.
- **Sound.** A rung is a scale like the others: no constant, Q untouched.
- **One note, not a fault:** a section of r lines or fewer gets a unit the size of the section at that rung, so the section's span is counted twice. It is a weighting the yardstick will see.

**Cells** (shapes.py's generator, made up, 12 seeds each, early and late summit):
- the three cells (four lines in a section): 3/4 held, 6/8-in-two plain, 4/4 plain;
- and, to test the claim where it is made, the same generator with **eight lines in a section** (the engine's verse-only size): 3/4 held and 4/4 plain. These are generated in pairs_cells.py by changing the line count only; shapes.py is unchanged.

**Read:** "backwards higher" of 24, module of record (`equations_join_nobar`) against PAIRS (`equations_join_pairs`).

**Expected:**
- the four-line cells within 3 either way (one extra rung of pairs);
- the eight-line cells lower under PAIRS (the claim: a missing rung between line and section).

**False (for this check) if** a four-line cell is worse by more than 3, or an eight-line cell is not lower.

## Read (00:10 ET, one run)
| cell, "backwards higher" of 24 | record | PAIRS |
|---|---|---|
| 4 lines, 3/4 held | 3 | 5 |
| 4 lines, 6/8 plain | 9 | **13** |
| 4 lines, 4/4 plain | 15 | 17 |
| 8 lines, 3/4 held | 8 | 7 |
| 8 lines, 4/4 plain | 12 | 11 |

**False for this check by its first line:** 6/8 is worse by 4. The other four-line cells are worse by 2.
- The eight-line cells are lower, as expected, but by one song in 24 each. That is no evidence for the claim, and I claim none.
- **Read from the terms, not mended:** in a four-line section, pairs are a new rung that the reversed song can use as well as the forward one. Our random walks' reversals gain from it a little more often than not.
- **The claim stays untested here.** Eight-line made-up sections do not show the missing rung. If it is real in the engine's verse-only songs, the thirteen will show it, and the yardstick decides.
