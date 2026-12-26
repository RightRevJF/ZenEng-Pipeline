# IDEA_the_nest: what was opened last must be closed first

Formulas window, 24 Dec 2026, under coord/ORDER_the_reading.md. Field: things that cannot be undone. This page gives the one system its *shape in time*: IDEA_one_ledger says what a listener holds, IDEA_the_clean_ending says how it may be put down, and this says in what order.

## 1. The source, and how much of it I read

- **Keim, Paulsen, Zeravcic, Sastry and Nagel, "Memory formation in matter", *Reviews of Modern Physics* 91, 035002 (2019); arXiv:1810.08587.** Now nearly the whole review, through the fetch tool's account in two sittings (all but its last few pages). Used here: return-point memory and its nested loops, and the section on echoes.
- **Bennett (2003), arXiv:physics/0210005,** as on IDEA_the_clean_ending: the whole paper by the tool's account.
- The step from these to a rule about order is mine. The counting in part 3 is elementary (the Catalan numbers).

**What the physics says.** Three unlike things turn out to work by one rule.
- **A magnet with memory.** Drive it up, part of the way back, up a little again. It now remembers both turning points, one inside the other. Carry the drive back past the *inner* turning point and that memory is wiped clean, the state exactly as if the small excursion had never been; the outer one still stands. Memories are held as loops within loops, and only one ordering of them can exist: the smaller inside the larger.
- **An echo.** Strike a crowd of little spinning things and they fall out of step, each at its own rate, until their common signal looks lost for good. Strike them again in the right way and they run back into step, and the lost signal returns, after exactly as long again as the wait between the two strokes. The review says of every echo it describes that it works by *retracing the path in reverse order.*
- **A computation that cleans up after itself.** It keeps its starting point, does its work, and then undoes its scratch work step by step backwards, each piece cancelled against what it was made from, leaving nothing behind and wasting nothing.

**In all three, what was done last is undone first.**

## 2. The idea, in three plain sentences

A thing held in memory can be put down for nothing only against what it was made from, and that must still be there to cancel it against; so whatever a listener is made to open must be closed in the reverse order of its opening, the innermost first. A song is therefore a set of brackets, properly nested and only a few deep, and its sizes (a figure inside a line inside a section) are not a scheme laid over it but the shape this rule forces on anything a finite listener can follow. A bracket closed out of turn leaves an orphan that can never be put down for nothing, and that is what an unsatisfying passage is.

## 3. The mathematical object

Mark every place where the song opens something the listener must hold (a figure begun, a harmony left unsettled, a line under way, a question asked) and every place where it closes one. The song becomes a word of brackets.

    depth          d(t)  =  how many brackets are open at time t
    crossings      X     =  how many brackets are closed while something opened inside them is still open
    the holding    A     =  Σₜ d(t)          how much is carried, summed over the time it is carried
    the reach      D     =  the greatest depth

- **A song a listener can come out of clean has X = 0.**
- **D is small,** because a finite listener has only a few places to hold open things.
- **A is what the nesting costs, and what it buys is reach:** a thing closed at depth 1 has spanned everything inside it. A flat string of brackets, each opened and closed before the next, costs least and spans nothing: no part of it bears on any other.
- **Nesting is rare by chance.** Of all the ways to pair off 2n marks into n opens and closes, the properly nested ones number 5 of 15 for three brackets, 14 of 105 for four, 42 of 945 for five. A long passage that nests is not an accident.
- **The echo's law of time.** Where an inner thing is answered after a wait τ, the outer thing it sits in comes due at 2τ. Nesting with equal waits gives lengths in doublings.

## 4. A made-up example, worked by hand

Three things are opened in a line of a made-up song: an unsettled harmony **(**, a rising figure **[**, and inside that a little turn of three notes **{**. Each is made in the frame of the one before: the turn is heard as a piece of the figure, the figure as a way through the harmony.

**The nested line: ( [ { } ] )**

| Mark | ( | [ | { | } | ] | ) |
|---|---|---|---|---|---|---|
| Open after it | ( | ( [ | ( [ { | ( [ | ( | none |
| Depth | 1 | 2 | 3 | 2 | 1 | 0 |

- The turn closes while the figure that framed it is still open: put down for nothing. The figure closes while the harmony is still open: for nothing. The harmony settles last: for nothing, and the listener's hands are empty.
- Crossings 0. Reach 3. Holding 1 + 2 + 3 + 2 + 1 + 0 = **9.**

**The crossed line: ( [ ) { ] }** The harmony settles while the figure is still in the air, and the turn begins after its frame has gone.

| Mark | ( | [ | ) | { | ] | } |
|---|---|---|---|---|---|---|
| Open after it | ( | ( [ | [ | [ { | { | none |
| Depth | 1 | 2 | 1 | 2 | 1 | 0 |

- When the harmony settles, the figure loses the frame it was made in. It is now a thing held once, with nothing to cancel it against: an orphan. The same happens to the turn when the figure ends.
- Crossings 2. Holding 7, less than before. **But two of its three closes must be paid for,** and nothing in the line was ever held inside anything else for long enough to be about it.

**The flat line: ( ) [ ] { }** Crossings 0, reach 1, holding 3, and three unrelated things in a row.

| Line | Crossings | Reach | Holding | Closes that cost | What it is |
|---|---|---|---|---|---|
| ( [ { } ] ) | 0 | 3 | 9 | none | one thing with parts |
| ( [ ) { ] } | 2 | 2 | 7 | two of three | things getting in each other's way |
| ( ) [ ] { } | 0 | 1 | 3 | none | three things |

**The echo's law, on the nested line.** If the turn is answered after one beat, the figure is due at two and the harmony at four. A line built this way is four beats long because its innermost wait was one.

## 5. Why it must be so

**Because of what a thing is made from.**

- IDEA_the_clean_ending showed that a held thing can be put down for nothing only if what is still held gives it back. So if Y was taken in as "X, changed", Y can go for nothing only while X is still held.
- Put X down first and Y becomes a thing held once. It must now be paid for or carried.
- So the order in which things can be put down for nothing is the reverse of the order in which they were made from one another. For a chain of things each made within the last, that is exactly: last opened, first closed.
- A finite listener can hold only a few open things. So the nest is shallow, and anything long must be built of closed nests inside a few open ones. **That is where sizes come from.** Nobody has to decree a figure, a line and a section. A bounded memory that must come out clean cannot hold a long thing any other way.
- None of this is taken from songs. It holds for any sound in time and any listener whose memory is finite and is cleared by cancelling. It is why the same shape is found in a magnet, an echo and a tidy computation, none of which has heard a song.

## 6. What it says that our present equations cannot say

- **Our present equations are told a song's sizes.** Bar, line and section are handed to them, and I have shown that the reading changes greatly with how the same notes are grouped: form in our set is told, not found. Here the sizes are forced, and can be looked for in the notes as the places where things open and close.
- **They keep one store.** Every going away adds to it and every homecoming pays a share of it and empties that share. So an inner return, inside a larger journey, spends part of what the larger journey had laid up. That is the fault I recorded on 18 Dec: a fall that wanders reads as many small returns. **A nest needs a store for each open bracket.** The small return closes the small bracket and leaves the large one's account untouched.
- **They pay a close whatever is still open inside it.** A crossed line and a nested line of the same heights read alike in Q. Here they differ by the whole of the difference between a satisfying passage and a muddled one.
- **They have no depth.** Nothing says how many things a listener is holding at once, so nothing can say that a passage asks too much or too little.
- **They take lengths as given.** Here four and eight and sixteen are what equal waits and nesting make, and a line's length follows from its innermost wait.
- **The effort they charge is for standing far from home. The holding charged here is for standing inside open brackets, however near.** The two can disagree, and I expect the second to be the one a listener feels.
