# RULE: our minor cells with the mode given, under the module of record (18 Dec, 13:05 ET, before the run)
**What is read:** the formulas window's module of record, `equations_join_nobar.py` at its head on `formulas` (NO_BAR, the head-read listener, a mode in the object), unchanged.

**Songs:** minor_cells.py's generator (A natural minor, key 9), with `"mode": "minor"` added to each song; and the same C-major songs as before.

**Cells:** 3/4 held, 6/8-in-two plain and 4/4 plain; early and late summit; 12 seeds each.

**Expected:**
- **the formulas window's:** with the mode given, the minor cells come within 3 of the major ones (3, 9 and 15 of 24);
- **mine, the same,** with one caveat: our listener's cut places (`held.units`) take their ladders from `motion_path.ladders`. If the mode is read there too, they follow. If not, a few seeds may differ.

**False if** any minor cell stands more than 3 above its major cell.
