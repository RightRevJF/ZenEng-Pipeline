# BUILD_10: the under-line and the plan of the tune

Formulas window, 25 Dec 2026, under coord/ORDER_the_reading.md, by the writer's word of 25 Dec: harmony, sixth step. BUILD_9 counted one plan of lines (A B A C A B A D). This build asks whether what it found holds under other plans, and **what decides how much the under-line's telling is worth.**

Made-up tunes only: the same four kinds of line, by the rule and seeds of BUILD_8, set out in six plans, 60 tunes a plan. No song was opened. No table of chords. The check is `under_line_plans.py`, which only calls BUILD_9's listener with other plans. Nothing new was read.

## 1. The build in three plain sentences

Under six plans of the same four kinds of line, the cheapest line underneath is two notes in most tunes of every plan, and it is heard first in nearly all of them. What its telling is worth depends on the plan: most where the tune's own order leaves its returns unforetold, and almost nothing where the tune's own order already foretells them. So the two voices divide the work: what the tune's shape says, the under-line need not say; what the shape leaves unsaid, the under-line can say for a few bits.

## 2. The object

The same as BUILD_9: held pairs (held note, line) vote as they were; one voice is heard first; in all = Paid(tune) + Paid(under-line). One new reading is set beside it:

- **What the tune's returns cost alone:** the bits the tune pays, heard with no under-line, on its four lines that are returns. It is what the tune's own order leaves unforetold, and no telling can save more than this.

## 3. What the count gives

Medians over 60 made-up tunes a plan, in bits.

| Plan | Returns cost, tune alone | Returns cost, under-line telling | The votes are worth | In all: alone; with the cheapest under-line |
|---|---|---|---|---|
| A B C D A B C D | 6.26 | 4.61 | **0.47** | 127.4; 117.6 |
| A B A C A B A D | 8.87 | 2.91 | 5.26 | 133.0; 120.2 |
| A B A B C D C D | 9.26 | 4.91 | 1.94 | 130.4; 119.3 |
| A A B B C C D D | 13.28 | 6.00 | 4.39 | 134.5; 120.9 |
| A B B A C D D C | 14.51 | 6.58 | 5.37 | 135.7; 121.3 |
| A B C D D C B A | 16.35 | 7.17 | **6.86** | 137.5; 121.7 |

The order of the two columns is close but not exact: A B A B C D C D leaves 9.26 bits unforetold and the votes there are worth only 1.94.

**How many notes the cheapest under-line uses, and which voice is heard first** (tunes of 60):

| Plan | One note | Two | Three | Four | Under-line heard first |
|---|---|---|---|---|---|
| A B C D A B C D | 7 | 39 | 2 | 12 | 53 |
| A B A C A B A D | 0 | 59 | 1 | 0 | 60 |
| A B A B C D C D | 1 | 50 | 1 | 8 | 59 |
| A A B B C C D D | 0 | 50 | 4 | 6 | 60 |
| A B B A C D D C | 0 | 54 | 0 | 6 | 60 |
| A B C D D C B A | 0 | 58 | 0 | 2 | 60 |

**Where the two notes go, most often:**

- **A B A C A B A D:** one note under every A, the other under the rest (52 of 60). The line that keeps coming back gets a note of its own.
- **A A B B C C D D:** one note under the first half and another under the second (30 of 60). The under-line changes once, in the middle.
- **A B C D D C B A:** one note under A and C and the other under B and D (25), or one note under the two lines at each end and the other under the four in the middle (22).

## 4. Why it must be so

- **The pairs' votes are added to the tune's own votes.** Where the tune's own order already gives a returning line a good chance, more votes change that chance little. Where it gives none, one vote halves the cost or better.
- **A plan whose second half is its first again is foretold by its own shape:** the listener holds the first four lines as one unit and the unit says what comes next. The under-line has nothing left to tell (0.47 bits).
- **A plan that comes back by another road is not foretold by its own shape:** lines repeated at once, or in mirror order, are not what the doubling units say. There the returns cost 13 to 16 bits alone, and the under-line saves about half of that.
- **Two notes are enough in most tunes of every plan** because telling is mostly a matter of which of two cases is at hand, and a third note costs more itself than it adds.
- **The under-line is heard first in every plan** for BUILD_9's reason: it is the cheap voice.

## 5. What this would have the engine do

- **Before writing an under-line, count what the tune's returns cost alone.** That is the most a telling under-line can earn.
- **Where the tune's own order foretells its returns, keep the under-line still** and let it earn by the ratio count alone (BUILD_7, BUILD_8).
- **Where the tune comes back by a road its shape does not foretell, let the under-line change there,** between two notes, a moment ahead.
- **Put the change where the tune's plan turns:** under the line that keeps coming back, or at the middle of a plan in two halves.

**Not yet in it:** four kinds of line and eight lines only; 60 tunes a plan; the same limits as BUILD_9 (pairs vote only as they were; the best under-line by ratio for each pattern; one held note to a line).

## 6. What it says that our present equations cannot say

Our present equations read one line and cannot say when a second voice has work to do. In their words: a homecoming the tune's own shape announces needs no help, and a homecoming it does not announce can be announced from below; the going away is marked the same way. Effort, Q and fade have no part in this count.
