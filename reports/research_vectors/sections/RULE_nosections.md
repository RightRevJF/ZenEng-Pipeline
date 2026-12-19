# RULE: Q with no given sections (research vectors, DRAFT 19 Dec 01:35 ET; composed, NOT run on any score by its author)
**Why:** grouped_4, the nursery's own notes regrouped, moves Q by a third. Given section ends are not the notes, and a writer could choose them to raise Q.

**The object** (`equations_join_nosections.py`, a wrapper; equations.py and the listener unchanged):
- Section keys are first folded by equations._one_key, as now. Then all lines are put in one section, in order.
- PAIRS = 1, so the rungs above the line are the lines in twos, fours and so on from the first line, up to the song.
- The section scale (one unit) is dropped by Q's own rule: a scale needs two units.
- The listener (held_head) then ends its units only at our closes, since there are no section ends to force a cut.
- Everything else is as the module of record: CLOCK, KNOWN, NO_BAR, the mode, LISTENER = held_head.phi. No constant is added.

**Coding check only (sections_nosec_check.py, no Q):** the object passed to Q is the same for the nursery and grouped_4, and for any regrouping of any made-up song's lines. So their Q is equal by construction.

**Expected at its reading (test songs first):**
- grouped_4 reads equal to the nursery (by construction);
- damage 0.85 or more; T1 to T9; four clone marks; the nursery above its reverse.
- **At risk:** form spread and the clone test. Form is now read only through held matter, and the listener loses its forced cut at section ends, which mended returning sections on 18 Dec 01:50.

**False if** damage falls under 0.85, a clone mark is lost, or the nursery's reverse reads above it.

**Not adopted:** the formulas window owns the join and decides whether this is read at all.
