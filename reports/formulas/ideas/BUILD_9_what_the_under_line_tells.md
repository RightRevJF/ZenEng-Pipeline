# BUILD_9: what the under-line tells

Formulas window, 25 Dec 2026, under coord/ORDER_the_reading.md, by the writer's word of 25 Dec: harmony, fifth step ("what it foretells of the tune and the tune of it"). BUILD_8 let a line of held notes save on the tune in one way only: the ratio of two notes sounding at once. Here the under-line is also a second voice in the sense of BUILD_6. **The listener holds which line of the tune sounded over which held note, and those held pairs vote.**

Made-up tunes only (the 120 tunes of BUILD_8). No song was opened. No table of chords or of intervals. The check is `under_line_votes.py`; every figure below is printed by it. Nothing new was read for this build.

## 1. The build in three plain sentences

A held note that changes when the tune's line changes tells the listener which line is coming, and one note held throughout cannot tell one line from another. With that telling counted, the cheapest line underneath is never one note: it is two notes turn about in 119 made-up tunes of 120, and it is still never a note for each kind of line. The listener hears the under-line first in every tune, because it is cheaper to pay for the cheap voice and let it foretell the dear one; so the lower voice leads.

## 2. The object

- **The pairs.** After each line the listener holds the pair (held note, tune line) that sounded together, and the pairs (last line, this held note) and (last held note, this line).
- **A pair votes only as it was.** The two voices have different spans, so no change is shared between them. When the held note now is the held note of a held pair, the pair votes its line; and the same the other way.
- **Within a line one voice is heard first.** The listener takes whichever order costs less over the song:
  - **Under first:** the held note is paid, then the tune's line. The held note tells of the line over it; the line before tells of the held note.
  - **Tune first:** the line is paid, then the held note. The line tells of the note under it; the held note before tells of the line.
- **In all** = Paid(tune) + Paid(under-line), each voice's new things priced as in BUILD_8 (a new note of the tune by place or by ratio; a new held note log₂ 7).
- **Under-lines tried:** each of the 15 ways of giving the four kinds of line the same or different notes, with the notes that save most by ratio; then the cheapest of the 15 in all.

## 3. One tune, worked by hand

The tune of BUILD_8 (seed 11; A B A C A B A D; 137.73 bits alone). The under-line: place 3 under every A, place 2 under B, C and D.

**The tune's four returning lines, under first** (the held note has just been heard):

| Line | The tune's own votes | The pairs' votes | Chance | Cost | With the pairs silent |
|---|---|---|---|---|---|
| 3 (A) | none; 8 known forms | "over note 3 came A": 1 | 1/2 | 1.00 | 1/9: 3.17 |
| 5 (A) | none; 12 known forms | A: 2 | 2/3 | 0.58 | 1/13: 3.70 |
| 6 (B) | B: 2, C: 1 | B: 1, C: 1 (note 2 was under both) | 3/6 | 1.00 | 2/4: 1.00 |
| 7 (A) | A: 1 | A: 3 | 4/5 | 0.32 | 1/2: 1.00 |

- **The three returns of A cost 1.90 bits and not 7.87.** The held note under them said which line was coming.
- **The return of B gains nothing,** because its held note is also C's.
- **The lines that are new pay a little more** (C: 29.02 for 28.43; D: 30.89 for 30.22), because votes were cast that did not come true.

**The whole bill for this tune:**

| Under-line | Hearing | The tune | The under-line | In all |
|---|---|---|---|---|
| none | | 137.73 | | 137.73 |
| one note held (place 2) | pairs silent | 119.79 | 8.54 | 128.33 |
| one note held (place 2) | under first | 119.34 | 7.43 | 126.77 |
| two notes turn about | pairs silent (BUILD_8) | 115.45 | 10.30 | 125.75 |
| two notes turn about | tune first | 113.42 | 7.94 | 121.37 |
| **two notes turn about** | **under first** | 110.75 | 9.19 | **119.93** |
| four notes, one for each kind | under first | | | 127.23 |

## 4. What the count gives

120 made-up tunes.

| | In all (median) |
|---|---|
| the tune alone | 133.0 |
| the cheapest under-line, pairs silent (BUILD_8) | 124.4 |
| the cheapest under-line, pairs voting | **119.3** |

- **The votes are worth a median 5.3 bits** (5.8 at most).
- **Notes in the cheapest under-line:** one note in 0 tunes (it was 39 with the pairs silent); two in 119; three in 1; four in none.
- **The cheapest hearing is under first in 120 tunes of 120.**
- **A note for each kind of line still loses:** 128.9 in all with its pairs voting (40 tunes), though its votes are worth as much (5.4 bits). Four notes underneath cost too much themselves.

## 5. Why it must be so

- **A held note that never changes was over every line,** so its pairs vote for every line alike and tell little. A held note that changes with the line was over one kind of line, and votes for it.
- **Two notes are enough here because the tune has one line that keeps coming back** (A, four times in eight). A note of its own under A marks every return; what lies under the rest matters less. (I have counted this one plan of lines only.)
- **More notes buy little more telling and cost more themselves.** So the count stops at two.
- **The cheap voice is heard first.** A held note costs at most 2.81 bits and a line about 25. To pay 3 bits and be told which 25-bit thing comes next is a better bargain than the other way about. That is true of any two voices of unequal cost, of music not yet written.
- **So the voice that leads is the plain one.** BUILD_6 read who leads as a sign; here least cost chooses it.

## 6. What this would have the engine do

- **Under a tune with a line that keeps coming back, give that line a held note of its own,** and one other note under everything else.
- **Let the under-line change with the line, a moment ahead of it or at its start,** so that it is heard first.
- **Do not give every kind of line its own note.** The telling is no better and the under-line costs twice as much.
- **Choose the two notes by the ratio count of BUILD_7 and BUILD_8.**

**Not yet in it:** pairs vote only as they were, with no change shared between the voices; the 15 under-lines tried are the best by ratio for each pattern, not every under-line; one held note to a line; the plain listener.

## 7. What it says that our present equations cannot say

Our present equations read one line and have nothing that tells of another. They cannot say that a plain voice underneath can announce what the tune will do, nor that the voice which leads should be the cheaper one. In their words: a tune's homecoming is known only when the tune arrives; here a change in the line underneath announces the homecoming before the tune sounds it, and a going away is marked the same way. Effort, Q and fade have no part in this count.
