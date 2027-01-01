# IDEA: the tank and the pipe (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 12:00 ET; last changed 27 Dec 2026, 18:50 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. **Engine checked:** THE_ONE_STATE sections 1, 3, 5, 6, 12, 13; formulas' IDEA_the_rate, IDEA_forgetting, IDEA_the_clean_ending; test songs' DOUBT_BOUNDED and DROPPING_RULE. No page of any window treats the present as a queue. Made-up examples only.

## 1. The sources, and how much of each I read
- **Queues.** Lecture 30 of a course at IISc (Lindley's equation and its solution as the largest sum of a run): the whole lecture, through the fetch tool's account. A Technion lecture that writes the same solution out, and an NPTEL page on busy and idle periods: search excerpt and short page only. That a queue begins afresh each time it empties: an excerpt of arXiv 2510.24600, and common knowledge of the field.
- **Rivers.** Jerolmack and Paola, "Shredding of environmental signals by sediment transport" (Geophysical Research Letters, 2010): the whole letter, through the fetch tool's account. A river system passes on only those changes slower than the time it takes to fill its own store. Quicker ones are destroyed on the way.
- **Speech.** Christiansen and Chater, "The Now-or-Never bottleneck" (2016): the abstract only.
- **Not read:** Lindley 1952 itself; Page 1954, who uses the same sum to catch a change in a stream (general knowledge).
- **The step from queues to a listener is mine.** No source says it of music.

## 2. The idea in three plain sentences
The page has a tank (what is held in the present, at most C_hold) and a pipe (what the store can take in, at most c bits a second), but it never joins them: it does not say that **what leaves the tank is what goes down the pipe.** Join them and the listener is a waiting line, in which notes arrive with their bits, wait, and are put away in order. Then an end is heard when the tank runs dry, a doubt about a note must be settled by the time that note is put away, and what arrives when the tank is full is never kept.

## 3. The formula
Paid(n) is the page's own price of note n. d(n) is the time in seconds from note n to the next note, silence included.

    load just after note n        L(n) = min( C ,  R(n − 1) + Paid(n) )
    left when the next one comes  R(n) = max( 0 ,  L(n) − c · d(n) )

    an end      R(n) = 0, and the next thing that costs anything begins the new stretch
    a doubt     lives at most  C / c  seconds
    a loss      R(n − 1) + Paid(n) − C, whenever that is above 0

**While nothing is lost, the load has a closed form with no search in it:**

    L(n) = the largest, over every earlier note i, of   [ bits from note i to note n ]  −  c × [ seconds from i to n ]

- The note i that gives the largest value is where the open stretch began. **A phrase is the stretch over which the song has got furthest ahead of its listener.**
- **Nothing is lost if and only if no stretch of the song, long or short, brings more than C + c × (its seconds) bits.** That is one test on the notes, over all stretches at once.
- **C / c is a theorem here and not a choice.** In a line served in order, with room C and rate c, nothing kept can wait longer than C / c. The page has "C_hold = c × T" as arithmetic. This says what T is: the longest any note can stay unsettled.

## 4. A made-up example, by hand
**Told for the example:** C = 17 bits (the page). c = 10 bits a second (formulas' outside figure, good only to a factor of two). So C / c = 1.7 seconds. Lines of four equal notes. A new note costs 3.8 bits. A returning line costs 2 bits on its first note and nothing after.

**At 0.3 seconds a note** the pipe takes 3.0 bits a note. A new line leaves 4 × 0.8 = 3.2 bits more in the tank. A returning line empties it by 12 − 2 = 10.

| Tune, no long notes, nothing marked | Left in the tank after each line | Heard |
|---|---|---|
| A B A C D C | 3.2, 6.4, **0**, 3.2, 6.4, **0** | A B A, then C D C |
| A A B A | 3.2, **0**, 3.2, **0** | A A, then B A |
| A B C A | 3.2, 6.4, 9.6, **0** | one stretch, closed by the return |
| A B C D | 3.2, 6.4, 9.6, 12.8 | no end |
| A B C D A E F G | 3.2, 6.4, 9.6, 12.8, 2.8, 6.0, 9.2, 12.4 | no end: the return is too short to clear four new lines |
| the same, D's last note held 1.7 s | 3.2, 6.4, 9.6, **0, 0,** 3.2, 6.4, 9.6 | an end before A, a short stretch of A alone, then E F G |

**A phrase that closes on its own opening is heard, with nothing told and nothing marked.** That is the first open problem of section 12. The cut falls after the return and not before it, because the end lasts until something new has to be paid for.

**The same tunes at other speeds:**
- **At 0.25 seconds a note** A B A no longer closes (2.4 bits are left). A run of new notes overflows at the twelfth note, and from then on the listener keeps about two thirds of each new note (2.5 bits of 3.8).
- **At 0.4 seconds a note** the tank is dry after every note. Nothing is held together, and there are no phrases at all at this level.

## 5. What it says that our page cannot
1. **A long note, a silence and a return are one thing and not three.** Each lets the pipe catch up. The page tells the listener a price for long notes and silences. Here none is told: time drains the tank, and so does a cheap note.
2. **An answer to "doubt bounded", from the numbers already on the page.** A cut is settled when the notes beside it are put away, oldest first, by the evidence in hand. So only the last C / c seconds are ever in doubt. In the example at 0.3 s a note that is at most six notes, so at most 64 ways of cutting at one level, on a tune of any length. There is no beam. It needs the tune's seconds, which the page's records do not all have.
3. **How much a return can close.** A return lasting D seconds clears c × D less its own small price. So a short return cannot close a long new stretch, and a return with a held last note can.
4. **Rest cannot be banked.** The max with 0 throws away spare time. A pause after a dear bar helps, and a pause before it helps only if a load is already waiting. Formulas' IDEA_the_rate asked which bar should be longer, the dear one or the one before it, and had no term that could tell. This one tells: **the time belongs on the dear bar or after it.** It is also an arrow: the same notes and rests backwards give a different load.
5. **The same notes at another speed have other phrases.** There is a band of speeds in which a tune has phrases. Slower, it falls into single notes. Faster, it is not kept.

**What it does not do, said plainly:**
- **It does not make a kept line fade.** It says some lines are never wholly kept. A line first heard with the tank full comes back partly strange. That is a real loss, but the page's hole 1 (a line once kept is there for ever) stays open.
- **It gives the opening no special place.** Any line's return drains alike. The page's fourth object says the opening's return falls most. The two part here, on A B C A against A B C B.
- **It does not hear phrases that begin alike without a sign.** In the fifth row nothing ends before the second A.
- **One level only.** For lines inside verses each level would need its own tank, fed by what the level below puts away. Whether one c serves them all I do not know.
- **c is known only to a factor of two,** so every speed above moves with it.

## 6. Why it must be so
- Whatever listens takes things in at some greatest rate, and has some greatest room for what is waiting. If it had no such rate a song could be heard in an instant. If it had no such room nothing would ever be missed. That is all the formula uses.
- From those two facts the rest is arithmetic. Arrivals that outrun the rate must pile up. A pile in a finite room must overflow or be cleared. And **when the pile is clear, nothing that came before is still waiting: what the listener does next depends on what it has stored and on what comes, and on nothing else.** That is what it means for something to be over.
- **Two things are assumed beyond the two facts,** and both could be attacked: the listener works whenever something is waiting, and it puts away the oldest first. The second is forced if a note can only be placed once the ones before it are placed. The first I take as the best any listener could do.
- It holds for anything heard in time, in any style, and for music nobody has written. The river shows it holds for sand.

**Constants:** none new. C_hold and c are both on the page. The 1.7 s is their ratio. The 2 bits for a return is made up for the example; the page's own price would take its place.

**Added 27 Dec, after the maintainer's question of 12:03:** ends and settling in section 3 use c only. C enters only in what is lost. IDEA_one_constant_goes takes this up, gives forecasts that hold for any c, and names a fault here: a cut in an empty tank would be settled at once, before the next note can bear on it.

**Added 27 Dec, after ChatGPT's pages on storage and rate, and the maintainer's question of 15:07: which case is it?** ChatGPT is right that C and c alone fix no time. It takes a model of what flows. In section 3 every note goes into one line as it comes, the line is served oldest first at the full rate c whenever anything is waiting, and at most C bits wait. **In that line C / c is the longest any note that is kept can wait, and not the mean.** What was already waiting when it came is at most C bits less its own, and nothing behind it is served first. The mean wait is shorter, and Little's law gives it. Two limits on this:
- It is a claim about notes waiting to be put away. It says nothing of what is already in the store, which may stay for the whole song. ChatGPT's one bit kept for ever is of that kind.
- **It does not hold in full for the fifth object as built.** There a note joins the line only when its unit has been cut. From then on it waits at most C / c. Before that it may stay open for as long as its unit does, and the bound on Open is in bits and not in seconds. So "a doubt lives at most C / c seconds" is true of my page and not of that object.

## Added 27 Dec 2026, about 19:00 ET: the reading of 18:30
The fifth object, which joins this page to the page with doubt bounded, broke on its pattern rows. Part of the cause is the loss rule of this page, dropped in the join (test songs, 18:34). **But this page's own tank fails too.** At the second tempo it is dry after every line of A B C A D. The rates at which A B C A ends only after its fourth line span a factor of 1.28, and after seven new lines 1.11. I do not ask for a mend. IDEA_the_same_at_every_speed keeps the formula and drops the rate.
