# IDEA: where it rests (formulas window, 24 Dec 2026)

Third field: pitch itself. Third page. It takes up what IDEA_one_relation_repeated left untold: the frame favours no note, so which note a song rests on has to be taught.

## 1. The source, and how much of it I read

- **Bharucha, "Melodic anchoring."** The abstract only, through the fetch tool's account of a page that shows nothing else. I take two things from it: an unsteady note is tied to a steady one near it in pitch, and **the steady one always comes after.** The abstract's own evidence is a count made on one existing piece. I do not use that piece or the count; the second of the two things is what this page tries to derive.
- **Bartlett and Dowling (1988) on the one-way likeness of melodies.** Not read: the page asked for a permission that was not answered, and I did not go round it.
- **Krumhansl's work on which notes sound steady.** Not read; search summaries only. I use none of its figures, since they describe listeners raised on music that exists.
- The object in section 3 and every sum in section 4 are mine, done by hand and checked by a few lines of arithmetic. The quantities come from BUILD_the_ledger.

## 2. The idea in three plain sentences

A frame gives every note a place and favours none, so the note a song rests on is not in the scale: the song has to teach it, and the listener has to learn it from the notes. The only thing a listener has to learn it from is its own state: at every note it is holding some number of things open, and a place that keeps sounding when little is left open becomes the place it knows as rest. Because that link can only be made to what is left after a note has sounded, rest is taught by endings and not by beginnings, a move onto the rest closes something and a move off it opens something and never the other way about, and a song that stops off the place it has taught leaves its listener holding the difference.

## 3. The mathematical object

The plain listener of BUILD_the_ledger, with its sizes carried down to the single note: units of 2, 4, 8, 16, 32 and 64 notes.

| Quantity | Formula | Units |
|---|---|---|
| left open after note n | o(n) = the number of sizes at which a unit is unfinished once note n has sounded | slots |
| what a place leaves open | ρ(y) = the mean of o(n) over the notes n that sound the place y, each weighted by how long it lasts | slots |
| **the rest** | r = the place y with the least ρ(y) | a place of the frame |
| how clearly it is taught | κ = (the mean of o over all notes) − ρ(r) | slots |
| stopping on it | the last note is r, or it is not | yes or no |
| distance from rest | the count of frame steps from the sounding note to r | steps |

- **It is found, not told.** The listener is told the notes and the units, as in the build. It is told nothing of key or scale degree.
- **It is one-way by its making.** o(n) is what is left after the note. A note that begins a unit leaves everything open; a note that ends one leaves less. So only endings can teach rest.
- **A long note teaches more than a short one,** through the weights.
- **It costs log₂ d bits to know,** for a frame of d notes, and κ says how fast the song pays them out.

## 4. A made-up example, worked by hand

The song of BUILD_the_ledger: four pitches, G = 1 2 4 3, T = 4 3 1 2, B = 3 4 2 1, R = 2 1 3 4; bars G T G T B R G T B R B R G T G G; 64 equal notes.

**What each note leaves open.** With six sizes, a note in the 1st or 3rd place of its bar leaves all 6 open. A note in the 2nd place closes a pair: 5. A bar's last note closes the bar and whatever larger units end there: 4 after most bars, 3 after bars 2, 6, 10, 14, 2 after bars 4 and 12, 1 after bar 8, **0 after bar 16.** Over all 64 notes the mean is 321/64 = 5.02.

**Pitch 3.** It ends the six G bars (bars 1, 3, 7, 13, 15, 16): 4 + 4 + 4 + 4 + 4 + 0 = 20. It is second in the four T bars: 4 × 5 = 20. It is first in the three B bars and third in the three R bars: 6 × 6 = 36. Total 76 over 16 soundings: **ρ(3) = 4.75.**

**Pitch 2.** Second in the six G bars: 30. It ends the four T bars (bars 2, 4, 8, 14): 3 + 2 + 1 + 3 = 9. Third in B, first in R: 36. Total 75: **ρ(2) = 4.69.**

**Pitch 4:** 83/16 = 5.19. **Pitch 1:** 87/16 = 5.44. (The four totals add to 321.)

| Tune | ρ(1) | ρ(2) | ρ(3) | ρ(4) | The rest it teaches | How clearly, κ | Stops on |
|---|---|---|---|---|---|---|---|
| the song, ending G G | 5.44 | **4.69** | 4.75 | 5.19 | 2, by a hair | 0.33 | 3: **off its rest** |
| ending on line A (G T) | 5.44 | **4.38** | 5.06 | 5.19 | 2 | 0.64 | 2: on it |
| ending on line C (B R) | 5.25 | 4.81 | 5.25 | **4.75** | 4, by a hair | 0.27 | 4 |
| the A ending, each line's last note twice as long | 5.44 | **3.76** | 5.06 | 4.79 | 2 | 0.93 | 2: on it |
| a loop, G sixteen times | 6.00 | 5.00 | **3.06** | 6.00 | 3 | 1.95 | 3: on it |

What the table shows, plainly.
- **The song teaches pitch 2 and stops on pitch 3.** Pitch 2 ends the first half and both of its quarters; pitch 3 ends only single bars until the very last note. One step lies between what was taught and where it stopped.
- **The A ending stops where it taught,** and teaches it twice as clearly. Lengthening the last note of each line makes it nearly three times as clear as the song: research vectors' long last note is here a teacher of rest as well as a sign of an ending.
- **The C ending, which BUILD_the_ledger found to be the clean one, barely teaches a rest at all** (0.27), and until its final note the rest it had taught was pitch 2 (without that note, ρ(4) is 76/15 = 5.07). So an ending can be clean in what it lets the listener put down and still unsettled in where it leaves the voice. These are two different readings of one ending, both computable.
- **A loop teaches its rest most clearly of all.**

## 5. Why it must be so

- **The frame cannot choose.** A frame with no symmetry gives each note a different view of the others, and none is first. Whatever marks one note out must come from the song.
- **A listener always knows one thing about itself: how much it is holding.** That is the state every quantity on the ledger is read from. A learner that keeps any tally at all of what goes with what will come to link a place with the state that follows it, with no notion of music.
- **The link runs one way because hearing does.** A place can only be joined to what came of it. So beginnings teach nothing about rest, and "away, then back" is a closing while "back, then away" is an opening. This is the one-way tie of the source, derived from the ledger and not taken from the piece it was counted on.
- **So every song teaches some rest, whether its writer meant one or not,** and the listener will hear the last note against it. None of this uses any song that exists, or any note's name.

## 6. What it says that our present equations cannot say

- **Our present equations are told where home is.** The key and mode are passed in as readings, and the homecoming term measures every note against the place those readings name. They cannot say that a song has taught a different place from the one its key names, or taught none, or stopped a step away from what it taught.
- **It gives going away and homecoming a meaning that is found from the notes:** distance from the taught rest, in steps of the frame the listener has itself found (IDEA_the_place). Q could be read against that place and not against a told one.
- **It adds a reading of the ending that the ledger did not have.** BUILD_the_ledger reads an ending by what the listener can put down. This reads it by where the voice is left. The made-up song's three endings come out differently on the two, and a song is at rest only when both are met.
- **It makes pitch part of the nest.** Leaving the rest opens a bracket and returning closes it, so the distance from rest can be carried on the ledger as one more thing held, in steps, from the note it opens to the note it closes.
