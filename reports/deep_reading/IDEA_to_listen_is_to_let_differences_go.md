# IDEA: to listen is to let differences go (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 15:09 ET; last changed 28 Dec 2026, 16:09 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go, at its root. The larger strand, eighth piece, and the one the others stand on. The writer's goal is "a mathematical framework by which we can know **for certain,** from **the notes alone,** that the music works". **This page proves that, with nothing assumed about listeners, the notes of one tune settle nothing but its length. Then it shows how little has to be assumed, and what each assumption buys.** I think that is good news, but it is not what we have been saying. **Engine checked:** ledger section A ("true of every possible listener, from the notes alone"), B1, C2, F6; test songs' I1 (the group of moves and tempos under which a tune is the same) and I2 (a notes-alone measure is a function of the work); research vectors 13:45 (steps must be read in the group the move acts in). Made-up examples only.

## 1. The sources, and how much of each I read
- **Watanabe (1969), "the theorem of the ugly duckling":** encyclopedia accounts and two later papers, in excerpts. Count every possible property as equal, and any two different things are exactly as alike as any other two. A duckling is as like a swan as two swans are to each other. To sort things at all, some differences must count for more than others.
- **Callender, Quinn and Tymoczko (2008), on the shapes of musical spaces:** abstract, and the university's news piece. They describe chords and progressions by which of five kinds of difference are thrown away: octave, order, move, turning upside down, and doubling. The news piece reports them as saying that to understand music is to discard information. **That is this page's title, before me.**
- **The maximal invariant,** a tool of statistics: encyclopedia entry and excerpts. If a rule must give the same answer to things that count as the same, then it can depend only on which class a thing is in.
- The three theorems below are short. The first is kin to Watanabe's. I have not found the third anywhere, and I have not looked hard.

## 2. The idea in three plain sentences
For any listener who hears your tune one way there is another, no bigger and no slower, who hears it as the first one hears any other tune you like of the same length, so nothing can be true of one tune for every listener there could be. What makes listening possible is that listeners *let some differences go*: a tune moved up is the same tune, and a line sung again is the same line. **Say which differences are let go, and the notes begin to speak: sameness gives us news and return, a limit on room gives us near and far, and a task gives us enough and too much.**

## 3. The theorems
A *listener* is any machine that hears the notes in order, holds a state of at most C bits, may count time, and at each note gives some response (what it pays, where it hears an end, how pleased it is: anything).

**Theorem 1 (nothing from nothing).** Let x and y be any two tunes of the same length. For every listener there is another of the same room that responds to x just as the first responds to y, and to y as the first does to x. *Proof.* At the t-th note, let the second listener trade the names of the t-th notes of x and of y, leave all others alone, and hand the result to the first. It needs no memory for that. ∎ (Run by machine for 300 random listeners and pairs of tunes. No exception.)

*So whatever is true of a tune for every listener is true of every tune of that length.*

**Theorem 2 (what is let go decides what can be heard).** Let G be the set of changes that a listener takes as no change. Then its responses can depend only on the class of tunes to which a tune belongs under G. (Known.) For four notes on seven pitch classes:

| What is let go | What is left to hear | How many tunes can be told apart |
|---|---|---|
| nothing | every note | 2,401 |
| where the tune sits (all moves) | the steps | 343 |
| all but up, down or level | the outline | at most 27 |
| the names of the notes | **only which notes are the same as which** | **15** |

For lines instead of notes, the last row is the *form:* A B C A and no more. (Eight lines have 4,140 forms, the very number formulas counted for C10.)

**Theorem 3 (names let go, and no limit on room).** Take listeners that let names go and can hold all they have heard. Then what is true for *every* such listener depends only on **where the new things come.** Which old thing comes back makes no difference. *Proof.* At a moment when m different things have been heard, the next is one of the m or it is new. Trading any two of the m for one another, from there on, turns such a listener into another such listener. A new thing cannot be traded for an old one, because after it there are m + 1 to choose from and not m. ∎ (While the tune might still go on. At a last note, even new and old can be traded.)

*So for every such listener A B C A and A B C B come to the same,* and so do any two forms with news in the same places. Of the 4,140 forms of eight lines there are then only 128 kinds.

**What a limit on room adds.** To know A again it must be carried for three lines, and B for two (A9). With room for one line a listener may do the one and not the other. **So near and far are not in the notes, nor in sameness. They come from room.**

## 4. The ladder, with a made-up example
Take A B C A and A B C B, and see when anything at all can be said to part them.

| Assumed of the listener | What becomes certain | Are the two parted? |
|---|---|---|
| nothing | the length | no |
| **which differences it lets go** | what is new and what returns, and when | **no:** both are new, new, new, old |
| **+ a limit on room** | what must be carried, how far, and what an end costs (A1, A9) | **yes:** carried 3 against 2 |
| **+ a task** | how many returns are enough (A11, A12, A14, C10) | yes |
| **+ the people it is sung to** | how strange it may be and live (A15, A16) | yes |

*Our own listener parts them too:* 4.67 bits against 2.21 (C2). By theorem 3 that cannot come from hearing what returns. It comes from its prices, which let in order by some door.

## 5. What it says that our page cannot
1. **What the goal can mean.** "For certain, from the notes alone" cannot be had in the strict sense, by anyone, for any tune. **It can be had like this: *for certain, from the notes and three facts about people:* what they take as the same, how much they can carry, and what they are to do with the song.** These are not free choices. They are facts, to be found out once and written down, and then the notes decide the rest. I would rather we said so than have it said to us.
2. **What section A really holds.** None of its entries is about one tune. A1 and A9 are about every way of filling a *form,* and hold for a listener that must cope with all of them (a listener that knows the tune by heart needs no room). A3, A4, A10 and A17 are about a *stock* of lines. A2 and A6 are about listeners that let go of names, or of direction. A11 to A16 add what is gained. **Its heading says more than it holds.** Each theorem stands with its assumption beside it.
3. **Where things come from.** News and return come from sameness. Near and far come from room. Enough and too much come from the task. When a listener shows a leaning that cannot be traced to one of these, it is in the price list, and we put it there.
4. **The first thing to settle is not the prices. It is what is let go.** Research vectors found this morning that our listener has no octave, and that a moved line is a stranger to it. That was not a small fault. By theorem 2 it was hearing a different art.
5. **For a writer:** you are heard only in what your listener does not throw away. Move a line, and it is the same line. Change what he holds on to, and it is a new one. The craft of variation is to know which is which.

**Weak points, the largest first:**
- **What people take as the same is not all or nothing.** A line moved a little is more the same than one moved far, and a changed note is nearly the same. Classes are a first drawing. Degrees of likeness come after, and are harder.
- **Theorem 1 uses listeners nobody has ever met.** That is its use: it shows that what we know of real ones is doing the work.
- **It does not say which want is the right one.** The third fact, what the song is for, may differ from song to song.
- **I have not derived sameness from anything.** A listener with too little room for all differences must let some go. Whether room alone would choose the ones that people do let go is open, and would be the prize.

## 6. Why it must be so
- A listener that lets nothing go never meets the same thing twice. It has no returns, no lines and no songs. It has only one long new thing.
- One that lets everything go hears one thing for ever.
- **All of music lies between, and where a listener stands between them is not written in any tune. It is what the listener brings.** The notes can only speak to someone who has already decided what to overlook.

**Constants:** none.

## Added 28 Dec, 16:09, after test songs (15:24, 15:56) and research vectors (15:19, 15:50) tried to break it
Theorems 1 and 3 stand as stated. Both found the same thing under them at the same time, and it matters.
- **The clock is not free.** I let the listener "count time" in the definition and did not say how much hangs on it. Charge the clock to room, and theorem 1 fails. A listener of few states fed one note over and over must run into a cycle, so of A A … A something is true for every such listener that is not true of A … A B (test songs, by brute force over every clockless listener of up to 3 states). **So a limit on room alone already lets repetition speak.** Where in the song one is is a fourth fact about people.
- **The last note.** Theorem 3 should read: *where the new things come, before the last.* At the last note new and old can be traded too, so A B C A, A B C B and A B C D all come to the same for such listeners (research vectors). I had this in a bracket after the proof and not in the theorem. It matters because our largest figure (C2) is the opening returning at the end. It cannot come from sameness alone. (If what the listener carries away afterwards is counted as a response, the last note counts too.)
- **"What they take as the same"** turns out not to be a fact on its own: see "room says how much, what varies says which".
