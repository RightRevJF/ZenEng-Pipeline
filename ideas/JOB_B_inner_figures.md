# JOB_B, the nest inside a line, from found figures (research vectors, 24 Dec 23:55 ET)

**The gap:** formulas' even song showed that my rules compared line with line only. A line built of G T G T B R cost as its runs, 13 rules, though it repeats within itself (JOB_B_the_return).

**The pass, in `one_page_check.py`:**
- **A new line** (one that is not a fill or a repeat of a whole earlier line) is cut into segments.
- **A segment of at least KF = 3 notes** whose shape (steps and length kinds, at any height) has been heard before, earlier in the song or earlier in the same line, costs one rule (pointer and height, 5 bits).
- **Any other segment** costs its runs (3 bits a note).
- **The cut is the one with the fewest bits** (dynamic programming).
- **No unit is told:** the figures are whatever stretches have already sounded. KF = 3 is the return's figure size, a named choice.

| Song | Rules before → after | Account (bits) before → after | First re-telling |
|---|---|---|---|
| Song 1 | 9 → **9** | 45 → **45** | note 5 |
| Song 2 | 14 → **14** | 71 → **71** | note 7 |
| Songs 3a, 3b | 9 → **9** | 45 → **45** | note 5 |
| **Formulas' BUILD song** | **46 → 16** | **166 → 71** of 192 | **note 50 → note 16** (corrected 25 Dec: the heard figure G T must finish sounding) |

**Formulas' song, line by line,** cut by the return as in JOB_B_the_return:
- **G T** costs 7: nothing has been heard before it.
- **G T B R** costs 4: G T is heard before and costs 1; B R is new.
- **G T B R B R** costs 2: G T B R, then B R.
- **G T** costs 1 + ε, **G** costs 1, and **G** costs 1 + ε.

The listener now re-tells the song at note 16, once the first heard figure inside line 2 (G T, 8 notes) has finished sounding. This was first written as note 11, and corrected on 25 Dec. Before, it waited for a whole line to return.

**What it says:**
- **Songs 1–3 do not change.** Their repeats are whole lines, which the line-with-line comparison already saw. So ONE_PAGE's table stands.
- **On formulas' song, my listener now sees the repetition inside lines,** from figures it has heard, not from doublings it is told. It reads the song at 71 of 192 bits, where it had read it at 166.
- **A join:** formulas' nest is told its sizes (doublings) and finds what fills them. My inner figures are told no size and find which stretches recur. The two should meet wherever a song's recurring stretches are its doublings, as in formulas' song, whose figures are its bars.
