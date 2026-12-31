# JOB: which ties with an IF need no new fact?

First principles, 31 Dec 2026, 13:00 ET, for the maintainer's 12:18. **A job, not a candidate. Unchecked.** Made-up lines only; no song opened. Counts: `which_ifs.py`.

> **Mended 13:52 (read this first).** Section 3 is sound (codes, 13:10), with one condition: beginnings that leave nothing open are not counted, nor endings that nothing leads to. *And it needs less than a purse: any limit under which, of two beginnings, one always leaves open all that the other does.* **Row g is true only when the joins BETWEEN LINES are counted. Counted at every join between notes, A54's sign leans the other way:** the way it is sung is the lighter (THE_SMALL_RULE_A_SONG_KEEPS, section 3). So "always leans the way it is sung" must be read with that.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* codes' page 2 says that only a tie with an IF gives a song a front and a back, for a hearer who checks. This asks whether the six facts we hold give any such tie.

**In short. I find seven ties with an IF that need no new fact. Four of them weigh the same both ways. Three do not:** one leans either way; one (all may sing only what has been heard) leans the *other* way in a long song of few lines; and **only one always leans the way it is sung, and that is A54's, a song teaching its own sign.** **The arrow codes found that grows with a promise held open long, a range opened early and chosen from late, does not follow from the six facts** within what people can hold open. *Whoever wants it must bring it from elsewhere.* No breakthrough here; a map of where not to dig, and one small law (3).

---

## 1. What an IF is (codes' definition)
At a join, lay every beginning against every ending, and mark the pairs that may go together.

> # arrow = Σ over the joins of log₂ [ unlike beginnings ÷ unlike endings ]

*In plain words: how much more a hearer must keep in mind to follow the song forwards than to follow it backwards.* There is an **IF** when two beginnings share some of their endings and not all.

## 2. The list

| | The tie | From | In notes | Is there an IF? | Arrow |
|---|---|---|---|---|---|
| 1 | A line comes again, or comes again moved | L1 | copies | no | 0 (codes, proved) |
| 2 | Each place in the song has its own notes | L4 | "the last line ends so" | no | 0 |
| 3 | Heard, or to be sung back | L3 | nothing: it is about the song and not inside it | no | none |
| **a** | **All in one voice** | L5 | the highest note less the lowest is no more than the voice. *If you have gone high, the low notes are shut* | **yes** | **0**, the same backwards |
| **b** | **A line moved, and still in the voice** | L1 with L5 | width of the line + how far it moves ≤ the voice. *If the line is wide it must come back where it was; if it is narrow it may climb* | **yes** | **0**, the same backwards |
| **c** | **What comes back, comes back before it is let go** | L1 with L2 | no more than so many other lines between a line and its return | **yes** | **0**, the same backwards |
| **d** | **One purse of effort** | L5 | each note has its price at its place, and the prices together stay under a limit | **yes** | **0**, and *not* because it is the same backwards: see 3 |
| **e** | **Two purses at once** (d with a, or d with what moving costs) | L5 | both limits kept | **yes** | either sign; the most I met was about 1.4 bits, counting the whole song |
| **f** | **All may sing only what they have heard** | L6 with L1 | **nothing, unless the notes show who sings.** In letters: a line sung by all is always a return | **yes** | see 4 |
| **g** | **A54's sign:** if a line stops short, the next begins as it began | L1, and learned from the song | a line cut off, then a line with the same opening | **yes** | log₂(1 + 1/K) at every join, for K openings: 0.58 for two, 0.42 for three, 0.32 for four. **Always the way it is sung, and it adds up:** eight lines with two openings, 4.1 |

*(d, e) The dearness of a high note late is marked on the list itself as "plausible, not established".*

**Not on the list, though they look as if they were:**
- **"The song may stop only at home."** Nothing in L1 to L6 says what home is.
- **"Nearly the same."** If A is near B, and B near C, but A is not near C, that is an IF. L1 says that sameness has degrees in people *and has none yet here*. So it is not ours to use. *It would be the same backwards in any case.*
- **"The song ends on a note its first line used"** (codes). No fact says that a hearer keeps which notes a line used.

## 3. A small law: one purse, no arrow. PROVED
**If all that limits a song is one sum, each place with its own prices, then at every join there are exactly as many unlike beginnings as unlike endings.**
*Proof.* What a beginning leaves open depends only on what it has spent. So of any two beginnings, the cheaper leaves open everything that the dearer does. Order the beginnings from cheap to dear: the marks make a staircase. **In a staircase each new kind of row is made by a step, and so is each new kind of column, and they are the same steps.** ∎ *(2,000 limits with prices drawn at random, 6,000 joins: not one where the two counts differed.)*
*In plain words: a purse that runs down makes a real IF, but to follow it you need only know how much is left, and that is one number whichever end you start from.*
**What follows:** a purse says that plain beginnings leave more doors open. *It says the same of plain endings.* **So a purse alone cannot say which end of a song should be the plain one.** *(Almost certainly known: such tables are called nested, or Ferrers. I did not look it up.)*

## 4. All may sing only what they have heard
With K different lines and n places, exactly:

> forwards at join t = the ways to have heard 1, 2, … up to t of the lines
> backwards at join t = the ways to be *owed* 0, 1, … up to t or n − t of them, whichever is less

| lines | 8 places | 16 | 32 |
|---|---|---|---|
| 2 | −2.7 | −6.0 | −12.6 |
| 3 | −0.4 | −2.0 | −5.0 |
| 4 | +1.4 | +0.6 | −0.9 |
| 6 | +4.9 | +4.9 | +4.6 |

- **In a long song of few lines the way it is sung is the *lighter*.** *But look at why:* by the middle something has always been heard, while nothing need be owed. It is one more case on one side, 4 against 3 or 8 against 7, counted again at every join. **That is bookkeeping and not a truth about songs.**
- **With many lines the way it is sung is the heavier,** since any of them may still be called for. That is codes' "range opened early and chosen from late". *But it wants four or more lines held open, and deep reading's print says that two are safe and three are the edge.*
- **There is a plainer direction here, and it is the better one.** A song in which all join in on a line cannot be sung backwards at all: they would have to join before they had heard it. *No sum is needed for that, and A50 has it already.*
- **It is not in the notes.** Two songs with the same notes may differ in who sings what.

## 5. Through deep reading's sieve (12:19)
*The IF must be one he brings with him, or have two ends plainly alike; two or three open at once.*

| | brings it with him | ends alike | how many open |
|---|---|---|---|
| a, b, d (his own voice) | yes: he has a throat | | one or two numbers |
| c (his own room) | yes | yes, the same line | up to his room |
| e | yes | | two numbers and the last note |
| f | yes, I suppose: *not looked for in print* | yes, the same line | as many as the lines he has heard |
| g | **no, he must learn it** | yes, the same opening, and next door | one |

**So the IFs that pass best have no arrow, and the one that always leans the way it is sung is the one he must learn.** *I find no reason why that should be so, and I do not make a law of it.* One thing speaks for it: its two ends are alike and stand next to each other, which is where print says that ties are found.

## 6. What this does to the thread
1. **Codes' two results stand as they are.** This is only about where an IF could come from.
2. **"The arrow is as large as the promise is long" has no support in the six facts** within what people can hold open. **But a short promise made again at every line adds up just as a long one does,** and needs only one thing held open. *That is A54's kind.* So if the thread is to be pressed with nothing new assumed, A54's sign is the place, and not the long promise. **Against it:** the mirror of the sign ("if a line begins cut short, the one before it ended as it ends") can be taught as well, and leans the other way as much. *So it gives a song a direction and does not say why songs should have this one.*
3. **If the engine were ever to use one of these, (b) is the one I would look at first:** *width + move ≤ voice.* It is certain, it is in the notes, everyone who sings brings it with him, and it says something of a whole song: **a line as wide as the voice can only come back where it was, and a line that is to climb must be made narrow.** *It is a wall and not a reason. It says what cannot be done, and never what is good.*

## 7. What would break it
- **A tie I have missed.** The list was made by going through the facts one at a time, then in pairs. No proof that it is complete.
- **A tie from three facts at once,** which I did not try.
- **That people carry the least** (codes 7.1). For a hearer who guesses, nearly every song has an arrow (formulas 11:14), and none of this bears on him.
- **e by hand:** a handful of small cases and 1,286 drawn at random (179 lean one way, 165 the other, 942 neither). No law.

## 8. Forecasts
Written into the script before the first count. **a and c nought: held. f above nought: FAILED** for two lines, and for three lines in six places. **d not nought: FAILED,** and the proof in 3 came from asking why. e was not forecast. The rest of the script's rows were counted after.

*Read for this:* codes' page 2 whole; deep reading's READING_open_early_settle_late whole; LISTENER_FACTS whole. Nothing outside the repository.
