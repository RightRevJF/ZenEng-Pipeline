# BUILD_7: the note underneath

Formulas window, 25 Dec 2026, under coord/ORDER_the_reading.md, by the writer's word of 25 Dec: harmony, third step. It takes IDEA_two_as_one from one bar to a whole tune and asks one thing: **which single note, held under a whole tune, makes the tune cheapest, and is that note the tune's rest?**

Made-up tunes only, drawn by a stated rule and seed. No song was opened. No table of chords or of intervals. The check is `held_note_under.py`; every figure below is printed by it. Nothing new was read for this build.

## 1. The build in three plain sentences

With one note held under a tune, each note of the tune can be said by its place or by its ratio to the held note, whichever is cheaper. The held note that saves most is the one that is one thing with the most notes above it: the notes of its own place, and the notes one link on in the chain the frame was built from. In made-up tunes whose lines end on one place, that note is the tune's rest in six or seven tunes of ten, where chance would give one in seven.

## 2. The object

- **The frame:** one relation, 3 : 2, repeated six times and folded into the octave. Seven notes: 1, 9/8, 81/64, 729/512, 3/2, 27/16, 243/128. Place 0 is where the chain starts; place 4 is one link on; place 1 is two links on.
- **A tune:** eight lines of seven notes, a stepwise walk on ten places of the frame. It uses n pitches, so a note said by its place costs log₂ n bits.
- **A held note u:** one note of the frame, an octave below the tune's lowest octave, sounding under all of it.
- **The price of a tune note x with u sounding:** the least of log₂ n and log₂ a + log₂ b, where a : b is the ratio of x to u (IDEA_two_as_one).
- **SAVED(u):** what u saves, summed over the tune's notes. **The cheapest held note** is the u that saves most.

In the ledger only a line heard for the first time pays for its notes by place, so only there is the saving real. Both figures are given below.

## 3. One line, worked by hand

The line: places 6 7 8 9 8 7 7. The tune it comes from uses 9 pitches, so a place costs log₂ 9 = 3.17 bits and the line costs 22.19 by place alone.

**Held note: place 0, an octave below.**

| Tune note | Ratio to the held note | As one | By place | Pays |
|---|---|---|---|---|
| place 6 | 19 : 5 (as the ear takes it) | 6.57 | 3.17 | 3.17 |
| place 7 | 4 : 1 | 2.00 | 3.17 | **2.00** |
| place 8 | 9 : 2 | 4.17 | 3.17 | 3.17 |
| place 9 | 46 : 9 | 8.69 | 3.17 | 3.17 |
| place 8 | 9 : 2 | 4.17 | 3.17 | 3.17 |
| place 7 | 4 : 1 | 2.00 | 3.17 | **2.00** |
| place 7 | 4 : 1 | 2.00 | 3.17 | **2.00** |

The line costs 18.68 with the held note. It saves 3.51 bits: three notes at 1.17 each.

**Held note: place 4** (one link on), an octave below. Now the two notes at place 8 are 3 : 1 with it (1.58 bits each) and nothing else is one thing with it. The line costs 19.02; it saves 3.17.

**Which notes a held note can be one thing with** (ten pitches in play, a place costing 3.32):

| Tune note above a held note at place 0 | Ratio | Bits | |
|---|---|---|---|
| place 0 (its own place, an octave up) | 2 : 1 | 1.00 | one thing |
| place 4 (one link on) | 3 : 1 | 1.58 | one thing |
| place 7 (its own place, two octaves up) | 4 : 1 | 2.00 | one thing |
| every other place | 9:4, 9:2 and larger | 4.17 and more | two things |

So a held note saves on exactly two kinds of note: its own place, and the place one link on.

## 4. What the count gives

210 made-up tunes of each kind (seven end places, thirty seeds each). In every tune the rest, as `read_lines.rest_of` gives it, is the place the lines end on.

| Kind of tune | Cheapest held note is the rest | is one link back from the rest | is the most-sounded place | It saves (median) | On first-heard lines alone |
|---|---|---|---|---|---|
| A B A C A B A D; lines end long on one place | 127 of 210 | 21 | 162 | 35.9 bits, 22% | 17.2 |
| eight fresh lines; the same ends | 162 of 210 | 21 | 170 | 39.0 bits, 22% | 39.0 |
| a long note mid-line four places above the end; the end short | 140 of 210 | 6 | 147 | 39.1 bits, 24% | 19.0 |

- **Chance would be 30 of 210.** The cheapest held note is the rest four to five times as often as that.
- **It is the rest because the rest is sounded most.** Every line ends there, and a held note is one thing with its own place above it more cheaply than with anything else (1 or 2 bits against 3.3).
- **When it is not the rest, it is most often the most-sounded place,** or the place one link back from the rest, under which the rest is 3 : 1.
- **In the third kind the long notes sit one link on from the line ends** (for six of the seven end places). A held note on the ends' place is one thing with both the ends and the long notes. So it still wins, 140 times in 210, though the long notes are sounded for longer.
- **The saving is about a fifth of what the tune's notes cost by place.** The held note itself costs one place, about 3.3 bits, and then repeats.

## 5. Why it must be so

- **A held note is one thing only with notes whose ratio to it is small.** In a frame made by repeating one relation, the small ratios from any note are to its own place in other octaves, and to the place one link on. Everything else in the frame is two or more links away, and its ratio is large.
- **So the held note that saves most is fixed by what the tune sounds most,** with a second pull toward the place one link back from that.
- **A tune sounds its rest most** whenever its lines end there. The rest was defined with no ratio in it (the place that leaves least open). The cheapest held note was defined with no nest in it (two whole numbers). They are two different counts, and they pick the same note more often than not.
- **The argument does not use the number seven or the ratio 3 : 2,** only that the frame is made by repeating one relation, which is the frame in which one ratio joins the most pairs (IDEA_two_as_one, section 5). I have counted it for this frame alone.

## 6. What this would have the engine do

- **To put one note under a tune, take the place the tune sounds most.** That is its rest when the lines end there. No table of chords is consulted.
- **Second choice: the place one link back from the rest.** The rest is then 3 : 1 above the held note.
- **To move the held note during the tune, count again over the lines in hand.** The same count over a part of the tune gives the cheapest note under that part.
- **Expect about a fifth off the price of new lines,** and nothing off lines that return, which are already cheap.

**Not yet in it:** the count is beside the two-voice listener of BUILD_6 and not yet inside it. (The other two things first listed here are counted in section 6a.)

## 6a. Added 25 Dec, late: by how long a pair sounds, and how far below

Section 6 said two things were not yet in it. Both are now counted (`held_note_more.py`, the same 210 tunes of each kind).

**By note, or by time.** The saving can be counted with each note of the tune counted once (what is paid to name it), or with each note counted by its length (what is held while it sounds).

| Kind of tune | Counted | Cheapest held note is the lines' end place (the rest) | is the long notes' place |
|---|---|---|---|
| lines end long on one place | by note | 127 of 210 | |
| | by time | 181 | |
| a long note mid-line four places above the end; the end short | by note | 140 | 48 |
| | by time | 105 | 103 |
| a long note mid-line two places above the end; the end short | by note | 94 | 65 |
| | by time | 28 | 161 |

- **Where the lines end on a long note, the two counts agree,** and by time the held note is the rest in 181 tunes of 210.
- **Where the long notes and the line ends sit on different places, the two counts part:** by note the held note follows the ends; by time it follows the long notes.
- **These are the two rests the windows hold.** Mine follows where the lines end; research vectors' is weighed by length. The note underneath finds both, one on each side of the ledger: what is paid, and what is held while it sounds.

**How far below.** The held note in the tune's own lowest octave, one octave below it, and two below (by note; lines ending long on one place):

| Distance | Saves (median) | Is the rest in |
|---|---|---|
| in the tune's lowest octave | 50.2 bits | 145 of 210 |
| one octave below | 35.9 | 127 |
| two octaves below | 22.4 | 68 |

- **The nearer the held note, the more it saves.** Each octave further down doubles one of the two whole numbers of every pair, which costs a bit a pair, and fewer pairs stay one thing.

## 7. What it says that our present equations cannot say

Our present equations read one line and have no note under it. They cannot say which note belongs under a tune, nor why. In their words: the tune's homecoming is a place it returns to along the line, and its going away is counted from that place; here the same place is found a second way, as the note that costs least to hold under everything else, so a homecoming is also the note the whole tune is cheapest against. Effort has no part in this count, and neither do Q or fade.
