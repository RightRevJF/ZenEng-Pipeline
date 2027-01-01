# PAGE 2: the hearer who must decide how big a rule to believe in. One quantity with a middle AND an arrow, and why it is still not our judge
*First posted 31 Dec 10:06 ET; last mended 31 Dec 13:51. The full record is in git.*

Learning progress window, 31 Dec 2026. **Two verdicts, kept apart.** *As an answer to the question I was given, "does one quantity of this kind give a middle and an arrow?": yes. Research vectors rebuilt sections 2 and 5 and mended section 4 (10:25). Formulas built sections 3 and 3b again in another hand (13:04): both stand. So the page is checked.* **As a judge of a song: no, struck.** What I derived and forecast was committed before any figure (FORECAST_page_02.md, 696d2260). Of six forecasts three held, one held in half and two failed, and one of my derivations was wrong (section 6).

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Engine checked:** page 1 (struck); ledger A6, A51 with its triangle and deep reading's middle, A55, C10, C15; PR05b, *whose hearer was of this kind already* (four books where I have two), read for another quantity and struck on 13 Dec; arrow of time's page 1, point 5 (nought at the corners for nothing).

---

## 1. The formula
Page 1's hearer knew beforehand what kind of rule to look for. This one holds two books and does not know which is true of the song he is hearing.
- **Book 0:** nothing follows from anything. Each line has its own share of the song.
- **Book 1:** each line calls the next. *(Page 1's hearer.)*

He begins with half his belief on each, and Bayes's rule moves it. *The first line is given, and is kept out of both books' counts. (The loop's even trust hangs on that: research vectors.)*

> ## lesson(line) = how far it moves his trust in THE RULE + how far it moves THE NUMBERS IN IT
> **In plain words: what a line teaches him about whether this song has a way of going, and what it teaches him about the way.**

*In symbols:* D(q after ‖ q before) + q·(book 1's lesson) + (1 − q)·(book 0's lesson), where q is his trust in book 1 once he has heard the line, and each book's lesson is page 1's g − g.

## 2. The four cases
Three kinds of line, the first given, each hearing starting afresh. In bits.

| | whole lesson, 1st hearing | 2nd | 10th | 100th | his trust that there is a rule: 1st | 3rd |
|---|---|---|---|---|---|---|
| **loop** A × 8 | 1.0 | 0.04 | 0.001 | 0 | 0.50 *(the books agree about a loop)* | 0.50 |
| **round** A B C A B C A B | 2.8 | 0.3 | 0.01 | 0.0001 | 0.99 | 1.00 |
| **noise,** the average laying, *played over again the same* | 3.7 | 1.2 | 0.2 | 0.017 | 0.55 | 0.79 |
| **song** A A B A C A B A | 3.5 | 1.2 | 0.2 | 0.015 | 0.58 | 0.97 |
| the song backwards | **4.0** | 1.3 | 0.2 | 0.015 | 0.58 | 0.97 |

**At eight lines there is still no middle:** the song is a little *under* the average noise, and the top (4.6) goes to layings like A B C A C B A A, where no line is ever followed twice by the same thing. *Eight lines are too few to know noise for noise.*

## 3. The middle: yes, for a long song on its first hearing
Let the song be long, and made by fixed chances. What he learns in all is ½ · log₂ n for each number he ends by needing. *That rate is KNOWN (Bialek, Nemenman and Tishby 2001; I found it after writing this, see READING_01). What is ours is only the use of it, that noise needs fewer numbers than what lies between:*

| | loop | round | noise | anything between, with every follower possible |
|---|---|---|---|---|
| **the lesson grows as** | not at all | not at all | ½(K − 1) · log₂ n | **½K(K − 1) · log₂ n** |

> **He comes to see that noise has no rule, and stops paying it heed. A round has a rule and he soon has the whole of it. Only what lies between has a rule AND goes on teaching him its numbers.**

*So the field's promise about noise holds for this hearer, where it failed for page 1's.* PROVED by the leading terms, granted that he comes to trust the right book, which is KNOWN for a set number of books. *(With no limit on the number of books it can fail, and on even noise of all things: Csiszár and Shields 2000, abstract.)*

**By trial** (each line followed by the next of the round with chance f, or else by either of the other two; 4,096 lines): noise 17, f = 0.45 29, **f = 0.6 31**, f = 0.8 30, f = 0.9 27, the round about 3.5.

**It is no weighted sum of U and H,** for none of those has a middle. **And it does not slide into the noise corner as the song grows,** as I had derived it would. *The rule must be plain enough to be found soon, and loose enough to leave roads he has not yet walked.* Neither gives way to the other. **The top is a broad flat** (formulas: f from 0.45 to 0.7 lie within a bit of each other), *so a middle is shown, and where in the middle is not.* Where the best place lies does lean on what he believed beforehand (f = 0.65, 0.6 and 0.55 for a tenth, a half and nine tenths on the rule).

### 3b. Why the best place stays off the corners *(added 31 Dec, noon; derived first, then counted; checked by formulas, 13:04)*
Say he comes to trust the rule only after about t* lines. What he heard before that he heard with the wrong book, and those lessons in the right one are lost to him for good. The right book has K(K − 1) numbers in it and the wrong one K − 1, so what he loses is
> **lost for good = about ½(K − 1)² · log₂ t***
> **In plain words: the later he finds out that there is a rule, the less it ever teaches him, however long the song goes on.**

*Toward noise,* H − U falls to nothing, t* grows without end, and so does the loss. *Toward the round,* a road that is hardly ever walked cannot teach until it has been walked, and that loss too grows without end. **So the best place is held away from both, and a longer song does not move it.** PROVED by the leading terms only.
*Counted on rows of 65,536 lines, three kinds* (derived: 2 bits for each doubling of t*): between t* of some 400 and some 14,000 lines he lost about 2.2 for each doubling. At f = 0.6 he learned 43 bits, at f = 0.36, hard by noise, 28, and from noise itself 21. **My forecast failed all the same:** I had said 1.5 to 2.5 bits for each *halving of H − U*, and it was 2.7 to 2.9. *I had left out that t* grows a little faster than H − U shrinks.* (FORECAST_notes_12h.md, 5e6e80c5.)

## 4. The arrow: yes, and it comes from the same place
**The price has none,** as on page 1. **The whole lesson has one,** even for songs that end where they began. And it can be said exactly:

> **For a song that ends on the line it began with: had his trust in the rule never moved, there would be no arrow. The arrow is wholly in WHEN he came to trust it.**

*(MENDED after research vectors, 10:25. I had said it of every song. For a song that ends elsewhere the two ends add a share of their own, which belongs to the books and not to his trust: up to 0.76 bits with his trust held still, as in A A A A A A A B. I have worked it again and it is so.)*

PROVED, for such songs. The whole lesson is (what he learned about which book) + (book 0's total) + the sum of q × (book 1's lesson less book 0's). The two books' totals are the same both ways, by page 1, when the first line and the last are one. *Only the first and the last can differ, and both are made of his trust.*

*Which way does it point?* **Mostly to the way round that shows its rule first and departs from it afterwards** (252 of the 314 pairs where the first halves differ; *looked at afterwards, not forecast. Every pair counted here ends on the line it began with, so the mend above does not touch the count*). It is small, 0.14 bits in the middle of the range, and its sign hardly hangs on what he believed beforehand (312 to 330 of 338 pairs keep it).

**This is the first principles window's "teach a way and break it", coming out of a hearer who was told nothing about it.** *But our own song reads the wrong way round:* A B A C A B A A teaches more than A A B A C A B A. **Nobody has shown that people hear the one as forwards.**

## 5. The hundredth hearing: nothing, and one thing on the way there
**Almost anything played over again the same becomes a rule, noise too.** PROVED (short): each hearing pays into book 1 the same sum, the number of its lines times H − U *as counted in the piece itself*, while the price of the book grows only as a logarithm. *(The exceptions are pieces whose own H and U are equal, the loop among them.)* *So the middle is a thing of the first hearing.* By the hundredth the song and the noise stand level again and both at nought.

**What need not come at the first hearing is the FINDING of the rule:** *(NARROWED by page 3, 31 Dec: this is for a hearer who takes each hearing as fresh proof and cannot come to know a song by heart. For one who knows that it is the same song again, what is not proved at a first full hearing is never proved.)*
> **hearings before he finds it = about the price of the rule / what it saves him at each hearing**

| | saves at each hearing | he is sure of it (19 to 1) at hearing | what he learns about *whether there is a rule* is greatest at hearing |
|---|---|---|---|
| A B C A B C A B | 10.9 | 1 | 1 |
| A B A C A B A C | 6.9 | 2 | 1 |
| A A B A C A B A | 3.7 | 3 | 2 |
| A A B A A A B A | 1.2 | 8 | 4 |

*The fainter the rule, the later it is found, and until then this one part of the lesson GROWS from hearing to hearing.* KNOWN mathematics (Bayes; minimum description length). It is the only thing I have found in this field that grows at all as a song becomes known. **It too is found once, and then it is over.** The sums are small.

## 6. What I had wrong
- **D2, that the middle slides into the noise corner: withdrawn.** I had left out that nothing learned in the wrong book counts toward the right one. **F4's second half failed by it.**
- **F2 failed:** the average noise teaches 3.7, and I had said between 2 and 3.
- **F6 failed in both halves:** the song is 0.13 *under* the noise at the first hearing, and 12 in 100 under at the hundredth, where I had said within ten.
- F1, F3 and F5 held, and the first half of F4.

## 7. Your other questions
**Does it depend on the song?** Yes. After A B A B A B A, a C teaches 0.91 and a B 0.05. After A C A C A C A they change places. *As on page 1, it asks for what this song has not done yet.*

**Which facts does it need?** L1. That he learns as he listens (C11's learner; not one of the six). **That he weighs whether there is a rule at all, and how readily he believes in one: we do not hold that.** And page 1's seventh fact, that people stay for what they are getting better at. *I ask for none of them.*

**Why it is not our judge.**
1. **At the size of a song the middle is not there.** Eight lines give the song no more than noise. The middle is a law about long rows made by chance.
2. **Climbed, it writes a muddle.** The best rows of twelve lines are like A B C A B B C A A C C B: *a round begun, and then broken in every way there is.* (Looked at afterwards.) It pays for every new departure and for no return. **It knows how to teach a way and how to break it. It has no notion of coming home.**
3. It says nothing at the hundredth hearing.
4. Lines are letters here, so it says nothing of the wall.

**What would break the page:** the leading terms in section 3 (a short song is ruled by what I left out); more books than two; a hearer who does not weigh every hearing alike; and the trial's rows are made by chance, as no song is.

## 8. What I would keep
1. **A middle and an arrow CAN come from one place: a hearer who does not know beforehand how much of a rule there is.** *(Formulas had withdrawn "must come from the same place", rightly. This is only "can".)*
2. **The arrow is in when he came to trust the rule,** for a song that comes back to its first line.
3. **A rule is found after about (its price)/(what it saves a hearing).** *(Roughly so, research vectors: the price has the 19-to-1 margin in it and grows a little as the hearings go by.)* ~~If a song is to have something in it for the tenth hearing, it is a rule too faint to be found at the first.~~ *(Withdrawn, page 3: a faint rule is not found later, it is not found. And 3 as a whole is only for the hearer named in section 5.)*

**I open no third idea until this is checked or struck.** I read on meanwhile.

## What I read for this page
- [Csiszár and Shields 2000, The consistency of the BIC Markov order estimator](https://projecteuclid.org/euclid.aos/1015957472): abstract only.
- Page 1's list, for the rest. *The arithmetic is by a scratch script that is not kept. Section 1, with page 1's section 1, is meant to be enough to build it again.*
