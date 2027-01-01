# IDEA: blur or drop (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 12:06 ET; last changed 27 Dec 2026, 12:06 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. This page asks the order's own question, **what is the one limit a limit on?**, and finds that the manner of forgetting answers it. **Engine checked:** THE_ONE_STATE sections 6 and 13 (the fixed store B, "each unit can be held with B/n bits", and P1's forms of return); test songs' section on Sims; formulas' BUILD_5 (likeness in part). None says in what order a line loses its parts, or that a limit on work and a limit on room forget differently. Made-up examples only.

## 1. The sources, and how much of each I read
Through the fetch tool's account of each, not by eye.
- **Equitz and Cover, "Successive refinement of information"** (IEEE 1991): the whole paper. When can a good short description be had just by cutting the end off a good long one? Only when each shorter one can be made from the longer one alone. Some sources allow it and some do not.
- **No, "Universality of logarithmic loss in successive refinement"** (2019): abstract and excerpts only. When error is counted in bits of surprise, as our page counts everything, it can always be done.
- **Nagy, Török and Orbán, "Optimal forgetting"** (2020, preprint copy): the whole paper. Memory as compression that tightens with time: exact at first, then the gist, then almost nothing. How fast it tightens was fitted, not derived.
- **"Thermodynamic limits of information storage under persistent noise"** (arXiv 2611.35518): the whole paper.
- **Van den Berg and Ma (2018),** on when it pays to hold some things and let others go wholly: most of the paper (100,000 of 120,000 characters).

## 2. The idea in three plain sentences
A listener cannot hear a line again in order to remember it more briefly, so whatever it forgets it must forget by throwing away part of what it still holds, and so its memory of a line has to be laid down with the large things first and the small things last. **If the limit is on room, the best thing to do is blur:** every line loses its small things first, and a far return with its small notes changed is then heard as the same line. **If the limit is on work, the best thing to do is drop:** keep a few lines whole and let the rest go altogether, because upkeep spread thinly over everything saves nothing.

## 3. The formulas
**Blurring (a limit on room).** Say a line by a few features, large to small: how high it lies, its arch, its ornament. Feature i varies from line to line with spread σᵢ². At a water level θ the line is held with

    bits held   R(θ)  =  the sum over features of   ½ log₂( σᵢ² / θ ),   counting only those with σᵢ² above θ

- As room runs short θ rises. A feature whose spread is under θ is gone entirely. The others are each held to the same error, √θ.
- **One number, θ, says what is forgotten, in every line at once.**

**Dropping (a limit on work).** Let λ be the rate at which noise wears a bit, and W the work there is for repair. Share W equally over M bits, so each gets x = W / (λM). By the storage theorem the bits that can truly be kept number

    K(M)  =  M × [ 1 − h( 1 / (2 + x) ) ]          h: the entropy of a yes-or-no with that chance, in bits

- For small x this is about 0.18 · M · x², that is 0.18 · (W/λ)² / M. **Spread the same work over twice as many bits and half as much survives.**
- The most is kept at x ≈ 2.2, where K ≈ 0.095 · W/λ. More than that cannot be cared for, and trying to care for more keeps less.
- The theorem is the source's. Choosing M, to read it as a rule about what to drop, is my step.

## 4. A made-up example, by hand
**A line said by three numbers,** with spreads 16, 4 and 1 (in semitones squared) for height, arch and ornament.

| Water level θ | Height | Arch | Ornament | Held | Error left in what is held |
|---|---|---|---|---|---|
| ¼ (just heard) | 3 bits | 2 | 1 | **6** | half a semitone |
| 1 | 2 | 1 | **0** | **3** | one semitone |
| 4 | 1 | **0** | 0 | **1** | two semitones |
| 16 | 0 | 0 | 0 | **0** | nothing is left but that there was a line |

**Now the line returns, either exactly or with a new ornament.** What must be paid is whatever is not still held, up to the 6 bits:

| Held when it returns | Exact return | Ornament changed | Can the listener tell them apart? |
|---|---|---|---|
| 6 bits | 0 | 1, and the news that it changed | yes |
| 3 bits | 3 | 3 | **no** |

**Under a blur the two prices meet.** The ornament has to be heard afresh in both cases, so its being different is not news.

**The same shortage under a limit on work.** Let W/λ = 240.

| Bits cared for, M | 50 | 100 | 200 | 400 | 800 |
|---|---|---|---|---|---|
| Bits truly kept, K | 19.9 | **22.7** | 20.8 | 15.5 | 9.8 |

The listener does best to care for about 100 bits and let the rest go. A line is then either whole or gone. If whole, a changed ornament is heard as a change at any distance. If gone, an exact return and a changed one are both new.

## 5. What it says that our page cannot
1. **A test of what the limit is on, readable on the page's own forms of return.** Compare the gain of an exact return with that of one changed in a small way, near and far:
   - **limit on room:** both gains fall by degrees with crowding, and **they meet;**
   - **limit on work:** the gap between them stays the same for any line still kept, and both go to nothing together;
   - **the page as drafted:** neither moves.
2. **What goes first.** Within a line, small things go before large ones. The page's store is all or nothing, note by note, with no order.
3. **When a changed return counts as the same.** The page has four told changes, each with a price that is the same at any distance. Here a change stops costing anything extra once its own kind has sunk below θ. So a late return may be varied in its small notes for nothing, and an early one may not.
4. **A second way for a doubt to settle.** Two readings that differ by less than θ are one reading. A doubt that makes no difference to what is held need not be decided. It dissolves.

**The weak point, said plainly.** The blur needs errors to have a size, so that a wrong semitone is worse than a wrong quarter-tone. In the page's own currency every bit held spares exactly one bit later, whichever bit it is, so there a limit on room does not choose between blurring and dropping. So the test runs one way: **if the gains meet with distance, a limit on work alone is refuted.** If they do not meet, room is not refuted.

**What it does not say.** It has nothing on endings. Both halves need the size of the limit, B or W, and give no source for it. The three-number line is a picture and not a proposal for how to spell a tune. The spreads were chosen for easy arithmetic.

## 6. Why it must be so
- **The order of loss is forced by time running one way.** The line is gone when the listener has to shorten its memory of it. So every shorter memory must be made out of the longer one, and nothing else. A listener that laid the small things down first would have to lose the large ones with them.
- **The blur is forced where error is what matters and room is what is short.** The first bit spent on a feature mends more than the second. So room goes wherever the error is still largest, and that levels every error at one θ. (This assumes that errors have a size; see the weak point above.)
- **The drop is forced where noise never rests and work is short.** Work that cannot keep pace with the wear on a bit loses the bit anyway. So work must be gathered and not spread.
- None of this mentions music, taste or habit, and it would bind any listener to anything.

**My own reading of the two:** IDEA_one_hand says the limit is on work. If that is right, lines are lost whole. If made-up records show the two gains meeting with distance, that page is wrong about what the limit is on, and this one says so in advance.
