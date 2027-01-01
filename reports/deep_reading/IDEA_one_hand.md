# IDEA: one hand (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 12:04 ET; last changed 27 Dec 2026, 12:04 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. It builds on IDEA_the_tank_and_the_pipe and mends what that page could not: a kept line that never fades. **Engine checked:** THE_ONE_STATE sections 5, 6, 12, 13 ("Can the page stay without a rule for dropping?", "Can the fall be derived from the limit?"); test songs' DROPPING_RULE; formulas' IDEA_as_long_as_you_stayed, whose law of time is used here. No page charges the listener for **keeping** a thing. Made-up examples only.

## 1. The sources, and how much of each I read
All through the fetch tool's account of each page, not by eye.
- **"Thermodynamic limits of information storage under persistent noise"** (arXiv 2611.35518): the whole paper. A memory in a noisy world holds a set share of its bits only while it is repaired at a set rate. When repair stops, what it can hold falls to nothing.
- **Novikoff, Kleinberg and Strogatz, "Education of a model student"** (PNAS 2012): the whole paper, not its supplement. If everything learned must be reviewed for ever at widening gaps, **new things cannot go on arriving at a steady rate.** With gaps that double, the n-th new thing can come no sooner than about n × log n.
- **Reddy and others, "Unbounded human learning"** (arXiv 1602.07032): the whole paper. Reviews and new items share one budget. Past a certain rate of new items, learning collapses; this was seen in 331 people.
- **Barrouillet, Camos and others on the time-based resource-sharing account of memory:** one short reply in full (PMC4240044), others in search excerpts. Attention either takes in or refreshes, one thing at a time, and what is held falls in a straight line as the share of busy time rises. Others dispute the mechanism.
- **Rundus and Atkinson (1969) and Rundus (1970):** search excerpts only. In lists, first and last items are remembered best. They put the first items down to the extra rehearsals those got.

## 2. The idea in three plain sentences
Nothing stays kept by itself: a trace fades unless it is gone over again, and going over it is work done by the same hand that takes in what is new. So the listener has one limit, how much work it can do in a second, and hearing, keeping and doubting are all paid from it. Then forgetting is what happens when new matter leaves no time for upkeep, a doubt is dropped when there is no spare work to carry both readings, and an end is heard when the hand has nothing left to do.

## 3. The formula
**The law of the trace** (formulas' own, from IDEA_as_long_as_you_stayed): a thing lasts in proportion to how long it has already lasted. So a line gone over at age a is good until age 2a. Upkeep falls due at ages 1, 2, 4, 8 and so on, counted in lines.

**The work.** c is the listener's rate (bits a second). A line lasts D seconds and costs S bits to hear new, and as much to go over. Let u be the share of the song's lines that are new. A returning line costs next to nothing, and it is its own upkeep, given from outside. For each new line, the goings-over the listener can spare are

    m  =  c · D / ( S · u )  −  1

**What follows, whatever the listener chooses to keep:**

    the average, over all lines, of  log₂( how many lines long it was kept )   is at most   m
    so the reach of memory is about      2^m   lines

*Proof.* A line gone over j times lasts at most 2^j lines. With n new lines there are at most m × n goings-over to share out, so the average j is at most m.

*And so forgetting is forced.* To hold all n lines needs about log₂ n goings-over for each new line. If new lines keep coming at a steady rate, m stays fixed and log₂ n does not. **Sooner or later any such listener must lose lines, with no size of store named anywhere.**

**Which lines go?** One going-over costs S whatever the line's age, and it buys an old line more time than a young one. If all lines are equally likely to be wanted, the cheapest upkeep is **the oldest first.**

## 4. A made-up example, by hand
**Told for the example:** a line's time holds three lines' worth of work (c · D / S = 3). Eight new lines, A to H. So each time a new line comes, one part of the work goes to hearing it and two are spare.

| Line heard | Upkeep due | Done | Lost | Still kept |
|---|---|---|---|---|
| A | none | | | A |
| B | A | A | | A B |
| C | A B | A B | | A B C |
| D | B C | B C | | A B C D |
| E | A C D | A C | **D** | A B C E |
| F | B E | B E | | A B C E F |
| G | C E F | C E | **F** | A B C E G |
| H | G | G | | A B C E G H |

- **All is kept for the first 2^m = 4 lines. Then losses begin.**
- **Now let a line come back.** A, B and C come back known. **D comes back strange.** H, just heard, is known. So what a return is worth does not simply fall with distance: it is high for the opening, low in the middle, and high for what was just heard.
- **The opening is kept best because nothing competed with it.** No rule about openings was told.

**The same hand, another tune:** A B A B C D C D A B A B. Never more than two lines are due at once, and nothing is ever lost.

**How steep it is.** Let a line's time hold only one and a half lines' worth of work:

| Share of lines that are new | Spare goings-over, m | Reach, 2^m |
|---|---|---|
| all of them | 0.5 | about 1 line |
| half | 2 | 4 lines |
| a quarter | 5 | 32 lines, a whole song |

## 5. What it says that our page cannot
1. **Forgetting, with no store size and no borrowed exponent.** The page found d* = ∞, and said any dropping rule needs either order or a bound on the store. Here the bound is on work, and the page already has c.
2. **What lies between decides, and distance does not.** In the example D comes back strange after four new lines (A B C D E F G H D). After four returning ones it comes back known (A B C D A B A B D). A gap of distance k filled with new lines and the same gap filled with old ones should give different gains. Need by recency gives nearly the same for both.
3. **A forecast of a new shape:** over distance the gain is not flat, not a power and not a knee. In a run of new lines it dips in the middle. That can fail on made-up records.
4. **Why the opening's return is the strongest close:** it is the line best kept, so its return is the cheapest and clears the most work. The tank page alone could not say this.
5. **A rest placed after a line saves that line.** It leaves spare work just when the line's first upkeep is due.
6. **Doubt.** Holding two readings means keeping up both, wherever they differ. By the law of the trace, a doubt about something just heard is dear, and an old doubt still open is nearly free. So fresh doubts must be settled fast, and a doubt about the whole song may stay open to the end.
7. **An end** is the tank page's end with upkeep added to what is waiting: nothing to take in and nothing due. Upkeep due grows slowly, as log₂ of the lines held, so late in a song an end needs a longer rest or a longer return than it did early.

**How many limits are left?** One rate, c. The page's room for the present may not be a second limit. If a thing lasts about as long as it has lasted, a figure of d seconds must be dealt with in about d more, and the room for it is c × d. With c = 10, 17 bits is the room for a figure of 1.7 seconds. A line would have a bigger room, and a verse a bigger one still. **That last step is a guess. I have not worked it.**

## 6. Why it must be so
- Every memory made of matter is worn by noise. The first source proves that with no repair nothing is held in the long run, and that how much is held is set by how much repair there is.
- Repair is work, and any listener has only so much of it in a second. While a song sounds, that same work is wanted for what is new.
- Those two facts give the bound on the average, whatever the listener's taste or training, and for music nobody has written.

**Where it could be wrong, said plainly:**
- **A store like ink needs no upkeep.** The first source says so of memories held in place by something that does not wear. If the listener keeps lines that way, this idea fails. The studies of attention and rehearsal speak against that, but they are observation and not proof.
- **"Oldest first" rests on every line being equally likely to be wanted.** If the chance of being wanted falls as 1 over age, the two effects cancel exactly and the listener has no preference. The bound on the average still holds. The dip in the middle does not follow.
- **The doubling (2a) is one number, taken as the plain reading of "as long again".** Another ratio changes the base of the logarithm and none of the shapes.
- **That a going-over costs as much as a first hearing is an assumption.** If it is cheaper, the reach is longer.
- **c is known to a factor of two,** and the reach depends on it steeply. Shapes can be forecast from this page; sizes cannot.
