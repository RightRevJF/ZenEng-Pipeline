# BUILD_8: the line underneath

Formulas window, 25 Dec 2026, under coord/ORDER_the_reading.md, by the writer's word of 25 Dec: harmony, fourth step. BUILD_7 put one note under a whole tune. This build lets the note change from line to line and **pays for both voices in the one ledger**: the under-line costs what any line costs, and it saves on the notes above it.

Made-up tunes only, drawn by a stated rule and seed. No song was opened. No table of chords or of intervals. The check is `bass_line_count.py`; every figure below is printed by it. Nothing new was read for this build.

## 1. The build in three plain sentences

A line of held notes under a tune is paid for twice in the same ledger: it costs what any line costs, and it saves on the notes above it. The cheapest such line in all is not the note that suits each line best; it is one note held, or two notes turn about, because a loop underneath is nearly free and every further new note costs more than it saves. So least cost alone gives an under-voice that moves little and repeats, under a tune that moves much.

## 2. The object

- **The tune:** eight lines, A B A C A B A D. Each kind is a stepwise walk of seven notes on the frame of BUILD_7 (one relation, 3 : 2, repeated), ending on a place of its own drawn by chance.
- **The under-line:** one held note of the frame under each line, an octave below. One note for each kind of line, so 7 × 7 × 7 × 7 = 2,401 under-lines.
- **The plain listener pays for both** (four changes; no moves, no likeness in part):
  - **The tune, given the under-line.** A line heard for the first time pays, for each note, the least of its place and its ratio to the held note under it (IDEA_two_as_one). A line that returns is paid by its votes, as always.
  - **The under-line.** Eight one-note lines heard by the same listener. A new note costs log₂ 7 = 2.81 bits, a place of the frame.
- **In all** = Paid(tune, given the under-line) + Paid(under-line). The cheapest under-line is the one that makes this least.

The saving on the tune adds up exactly, kind by kind (checked: 111.86 both ways on the tune below). So the tune's side of the bill is four numbers, and the under-line's side depends only on its own pattern.

## 3. One tune, worked by hand

The tune (seed 11) uses 9 pitches, so a place costs 3.17 bits. Alone it costs **137.73 bits**.

| Kind | Its places | Ends on |
|---|---|---|
| A | 1 1 3 2 3 4 3 | 3 |
| B | 8 9 9 9 9 8 6 | 6 |
| C | 4 5 6 6 4 6 4 | 4 |
| D | 4 6 7 8 6 5 6 | 6 |

**What a held note saves on each kind when the kind is new** (bits; the held note's place across the top):

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| A | 1.58 | 4.34 | 2.17 | **6.51** | 3.34 | 0.58 | 1.75 |
| B | 0.00 | 2.34 | 6.26 | 0.00 | 3.17 | **6.34** | 2.17 |
| C | 4.75 | 1.58 | 4.75 | 0.00 | **6.51** | 2.17 | **6.51** |
| D | 2.75 | 2.75 | 4.75 | 0.00 | 3.75 | 2.17 | **6.51** |

**What an under-line costs by itself** (the pattern A B A C A B A D):

| Under-line | Bits |
|---|---|
| one note held throughout | 8.54 |
| two notes turn about (one under every A, the other under B, C and D) | 10.30 |
| one other note under B alone, or under C alone | 12.88 |
| one other note under D alone | 13.30 |
| three notes (B and C differ, apart) | 19.01 |
| four notes, one for each kind | 20.75 |

**Four ways to put a line under this tune:**

| Under-line | Saves on the tune | Costs itself | In all |
|---|---|---|---|
| none | 0 | 0 | 137.73 |
| the best note for each line alone (3 under A, 5 under B, 4 under C, 6 under D) | 25.87 | 20.75 | 132.61 |
| the cheapest single note (place 2) | 17.93 | 8.54 | 128.33 |
| **the cheapest in all: 3 under every A, 2 under B, C and D** | 22.27 | 10.30 | **125.75** |

- **The best note for each line saves most and still loses,** because four different notes underneath cost 20.75.
- **The cheapest in all gives up 3.6 bits of saving and pays 10.5 less for itself.** It is two notes turn about: a loop.

## 4. What the count gives

120 made-up tunes. The tune alone costs a median 133.0 bits.

| Under-line | In all (median) | Saves on the tune | Costs itself |
|---|---|---|---|
| none | 133.0 | | |
| the best note for each line alone | 129.4 | | |
| the cheapest single note | 125.6 | 17.5 | 8.5 |
| the cheapest in all | 124.4 | 20.0 | 10.3 |

- **A held note always pays.** The cheapest under-line beats none in 120 tunes of 120.
- **The cheapest under-line uses one note in 40 tunes, two in 79, three in 1, four in none.**
- **Its shape:** one note held, 40 tunes; two notes turn about, 46; some other two-note line, 33; three notes, 1.
- **Under each line it is the line's most-sounded place** in 225 of 480 lines, the line's end place in 144, and the same note as under A in 291.

## 5. Why it must be so

- **A new note underneath costs a place, and then costs again each time the listener's votes are wrong about it.** A second note used once adds about 4.3 bits; a third adds about 6.
- **What a held note can save on one new line is small:** it is one thing only with the notes of its own place and the place one link on (BUILD_7), so at most about 6.5 bits here.
- **A line that returns saves nothing,** because it is already cheap. So half of this tune's lines give the under-line nothing to earn.
- **A loop underneath is nearly free.** One note held costs 8.54 over eight lines; two notes turn about cost 10.30. The listener foretells a loop, whatever it is made of.
- **So the under-voice that costs least in all is a loop,** fitted as well as a loop can be to what the tune sounds most. None of this was told to the listener. It is the same room, the same votes and the same rule as for one voice.

## 6. What this would have the engine do

- **Choose the under-line by the whole bill, not line by line.** The note that suits each line best is the dearer choice.
- **Begin with one note held: the place the tune sounds most** (BUILD_7).
- **Move it only where the move pays for itself:** about 1.8 bits if the two notes turn about in step with the tune's lines, about 4.3 if the second note comes once.
- **Give the under-line a pattern the tune's lines already have** (here, every other line). Then its second note costs little.

**Not yet in it:** one held note to a line, with no movement inside a line; the saving is counted by note and not by how long a pair sounds; the listener is the plain one (no moved figure, no likeness in part); one distance below the tune.

## 7. What it says that our present equations cannot say

Our present equations read one line of melody and have no second line under it. They cannot say why a line underneath should move less than the tune above it, nor what a movement underneath has to earn. In their words: effort is charged to every note of the one line alike, with nothing to set a going away in the upper voice against a line below that stays; here the two are on one bill, and a homecoming underneath is simply the note the bill is least under. Q and fade have no part here.
