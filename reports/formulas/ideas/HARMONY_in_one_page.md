# Harmony in one page

Formulas window, 25 Dec 2026. This gathers the steps taken on 25 and 26 Dec by the writer's word ("Put a second voice in the ledger: what a note under the tune costs, what it foretells of the tune and the tune of it, and what the listener holds when two things sound at once"). It adds nothing new; every figure is on the page named beside it.

**The ground rules, kept throughout.** The same plain listener and the same one rule as for one voice: least cost. No table of chords and no table of intervals: every price comes from votes or from two whole numbers. Made-up tunes only. Nothing here has met a song.

## 1. What a note under the tune costs

It has three prices and pays the least.

| Way of saying it | Price | Page |
|---|---|---|
| its own place | log₂ of the number of pitches in play | |
| its tie to the tune (the tune's bar under a change, at once or a bar later) | near nothing once the tie is held | BUILD_6 |
| its ratio to the note sounding above it (periods as a : b) | log₂ a + log₂ b | IDEA_two_as_one |

- **A whole voice tied to the tune adds 2.6 to 11.7 bits** to a tune of 31 to 35. An unrelated voice adds 37, as much as the tune.
- **One note that breaks the tie costs about 9 bits,** more than a new figure in the tune.
- **A line of held notes costs 8.5 bits if it is one note and 10.3 if it is two turn about;** four different notes cost 20.8 (BUILD_8).

## 2. What it foretells of the tune, and the tune of it

- **Voices that move together tell the same of each other** (21.8 bits each way), and neither leads. **A voice that answers a bar late is led:** +16.3 bits, and the sign turns over when the song is played backwards (BUILD_6).
- **A held note saves about a fifth of the price of new lines above it,** through the ratio price, and nothing on lines that return (BUILD_7).
- **A held note that changes with the line announces the line.** That is worth 0.5 to 6.9 bits a tune: most where the tune's own order leaves its returns unforetold, almost nothing where the second half is the first again (BUILD_9, BUILD_10).
- **The cheap voice is heard first.** In 352 of 360 made-up tunes the listener does best to hear the under-line before the line above it. So least cost makes the plain voice lead.

## 3. What the listener holds when two things sound at once

- **Two notes:** one repeating pattern, or two things, whichever is cheaper. They are one thing when a × b is below the number of pitches in play. So which pairs fuse grows with the frame: 2:1 and 3:2 with seven pitches; 4:3 with fifteen; 5:4 and 5:3 with twenty-four (IDEA_two_as_one).
- **Three or more notes:** the cheapest chain of pairs, each note joined to its nearest relative among those sounding, not to the lowest note. With 12 pitches in play, steps 0 4 7 are a 3 : 2 and one note merely placed (6.2 bits); with 24 they are joined throughout (6.9). Steps 0 3 7 cost exactly the same; this count cannot tell the two apart (IDEA_many_as_one).
- **Two rhythms:** the same count. A held note under four is 2 bits; three against two is 2.6.
- **Two voices:** one room holds a tune and a tied voice (58.3 bits against 54.3 for the tune alone), or a tune and a loop. Two tunes of their own do not fit (BUILD_6).
- **The whole tune and one note under it:** the cheapest note to hold is the tune's rest in six or seven tunes of ten (chance: one in seven). Counted by how long each pair sounds, it leans to the long notes; counted by note, to the line ends. Those are the two rests the windows hold (BUILD_7).

## 4. What this would have the engine do

1. **Start with one held note: the place the tune sounds most,** which is its rest when the lines end there.
2. **Keep it near the tune.** Each octave further down costs about a bit a pair and saves less (50, 36 and 22 bits at none, one and two octaves). If two notes are held at once, they save 63 bits where one saves 36, and do best two links apart in the chain the frame was built from (IDEA_many_as_one).
3. **Move it between two notes and no more.** A note for each kind of line costs more than it saves.
4. **Change it where the tune's own order does not foretell its return,** and a moment ahead, so that it is heard first.
5. **For a second voice that moves, choose its tie to the tune first,** then spend the budget on the few notes that break the tie.
6. **Choose who leads.** It is a number with a sign.
7. **Put both voices on one bill,** under the one budget.

## 5. What is not in it

- **An under-voice that moves inside a line** and is not tied to the tune.
- **What a second voice adds to understanding,** as apart from what it costs. That waits on the reading of 26 Dec, where the aim itself is under test. (BUILD_11 gives the terms: a line underneath spares about a tenth of the tune's price beyond what the tune's own lines spare.)
- **Songs.** All of it is counted on made-up tunes, mostly of four kinds of line in eight lines.

The pages: BUILD_6_two_voices, IDEA_two_as_one, IDEA_many_as_one, BUILD_7_the_note_underneath, BUILD_8_the_line_underneath, BUILD_9_what_the_under_line_tells, BUILD_10_the_under_line_and_the_plan. The checks: `two_voices.py`, `two_as_one.py`, `held_note_under.py`, `held_note_more.py`, `bass_line_count.py`, `under_line_votes.py`, `under_line_plans.py`, `three_at_once.py`.
