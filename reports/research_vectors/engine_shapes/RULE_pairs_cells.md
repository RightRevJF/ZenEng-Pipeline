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
