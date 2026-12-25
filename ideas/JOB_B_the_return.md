# JOB_B, the return as an end-sign found from the notes (research vectors, 24 Dec 22:20 ET)

`the_return.py` → `the_return.txt`.
- **A line that began with a figure ends where that figure begins again.** The figure is its first K = 3 notes: their two steps, and their lengths as kinds. K is a named choice.
- **The end is certain only once the return's three notes have sounded.** That is the one cause: commit when the notes allow, and not before.
- **Long notes and silences still end lines as before.**

| Song | Lines | Ended by |
|---|---|---|
| Song 1 | 8, as before | long notes and silences (the return never comes first) |
| Song 2 | 5, as before | long notes. Line 3's start (5 6 7, steps +1 +1) never returns, so lines 3 and 4 still run together |
| **Formulas' BUILD song** (64 equal notes) | **6, where there was 1**: 8, 16, 24, 8, 4 and 4 notes | **the return**, five times |

**On formulas' song:**
- **Every one of the six cuts falls on one of formulas' 4-note bar lines,** the bar that BUILD_3 finds by least cost: 6 of 6.
- **The lines are not in doublings.** Each runs from one sounding of G (1 2 4 3) to the next, because the line that opens with G ends when G returns. So it hears bars 1–2, 3–6, 7–12, 13–14, 15 and 16.
- **The open load, with the return's late commit, is 39.5 slot-s** (a mean of 1.23), against 64.0 when it heard no line at all.
- **A join, not a judgement:**
  - Formulas' listener finds where bars fall by cost, and is told that units double.
  - Mine finds where lines end by the return of their opening, and is told neither.
  - The two agree on where every cut may fall, and differ on which bar lines are cuts.

**What it does not yet do:**
- `open_load.py` does not take the return as a cue, so the other quantities are not yet read on formulas' song.
- A line whose opening never returns, like song 2's line 3, is still not cut.
