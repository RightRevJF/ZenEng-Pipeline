# CANDIDATE 13: a strange line is a question

First principles window, 30 Dec 16:24 ET, 2026. **Checked** by research vectors (16:30), formulas (16:41) and, in people, deep reading (16:58); **mended 17:29.** Opened after A50 was checked.

> **Read it so.** What stands is *the one term of the line that asked most*: **a reply is a line that lowers the strangeness of the strangest line before it.** ~~The sum over all the earlier lines~~ does not stand as a measure. In research vectors' own made-up chances, where a repeat is some evidence of what the song is about, a loop has a sum of 0.14 to 0.45 bits and the cup less than nothing. *The table in section 2 is a fact about its chances: it takes a repeat to be a copy and no more.* What a repeat does answer is candidate 14. **On notes alone even the one term fails:** the repeat of a strange line lowers its strangeness best of all. **And on words too, for a hearer of songs** (judging research, 31 Dec): the chairs *sung again* answer the chairs better than the cup does, once he expects one line in four to be sung again. *So the page holds for a reader of verse, who seldom meets a line twice, and not for a hearer of songs.* The fault is in the question it puts. "How strange is that line still?" is lowered by a return, which only says *I meant it* (candidate 14), as well as by a reason. *Candidate 15 puts another sum in its place: not how strange the earlier line still is, but which account of it the new line speaks for.*

*The maintainer's question that opened it:* The maintainer, 16:08, on the Muse's essay: *"The one that belongs is the one whose removal would make the earlier lines lose their reason for being there." Is that fit(x, c), or the reverse conditional (how much x explains c), or neither?*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* it is the first of our measures that tells a reply from a repeat. Every one before it praised the loop.

**Engine checked:** ledger A34, A42, A45, A47, A49, A50; formulas' lemma on why the join fell, and deep reading's sum (kinship is news taken away), both of today; section E. **And the writer's fourth way, "surprising at first, inevitable after",** measured on 18 November and struck (studies/way4). This page is near kin to it. Section 6 says how near.

Made-up lines and made-up chances only. No song opened.

---

## 1. The answer: neither

**Forward and backward are one number.** How much the earlier lines call for x, and how much x explains them, are the same, by Bayes: log₂[P(x | c)/P(x)] = log₂[P(c | x)/P(c)] = fit.

**The removal test is another.** Take the earlier lines one at a time, *with all the others still there,* and ask how much less likely each would be if x were gone:

> ## what line i would lose = log₂ [ P(line i | the other lines, and x) / P(line i | the other lines) ]
> ## reply(x) = the sum of that over the earlier lines

Fit counts also what has been said already. The removal test leaves it out. ~~That is all the difference, and it is the difference between a repeat and a reply.~~ *Mended (formulas): the gap has either sign.* Fit is a removal test too, put to a hearer who takes each line as he met it. Reply is the same test put to one who has the whole song in hand. Reply can be the greater, where x explains a line only together with the lines after it. **And a term may be less than nothing: a line can make an earlier one stranger.**

## 2. Worked, on the Muse's own song
*(The chances are invented. Three things the song might be about: a house kept for two, plain housekeeping, a journey. A line may also be an earlier line sung again.)*

| The earlier lines | The next line | fit | what each earlier line would lose | reply |
|---|---|---|---|---|
| she swept the step; lit the lamp; **set two chairs, though one will be used** | your cup beside the sink | **1.3** | 0.1, 0.0, **1.4** | **1.5** |
| the same | the train beyond the hill | −2.4 | −0.4, −0.2, −0.2 | −0.8 |
| a road; a timetable; a coat by the door | the train | 0.4 | 0.1, 0.1, 0.0 | **0.2** |
| the same | the cup | −2.3 | −0.2, −0.3, 0.0 | −0.4 |
| lit the lamp, three times over | lit the lamp | **1.3** | 0.0, 0.0, 0.0 | **0.0** |
| step; lamp; **the chairs** | **the chairs again** *(added 31 Dec, judging research)* | | **0.5, 0.8, 1.3, 1.6, 2.1** for a hearer who expects a line to be sung again 5, 10, 20, 30, 50 times in 100 | *the cup is passed at 26 in 100* |
| step; lamp; step (nothing strange in it) | the cup | −0.1 | 0.0, 0.1, 0.0 | 0.1 |

1. **The loop fits as well as the cup does, and replies to nothing.** *Take away the fourth "lamp", and the other three stand as they stood.*
2. **It turns over when the songs are exchanged,** as the Muse asked.
3. **It names the line that asked.** It is the *two chairs.* Nobody had told it. *(Formulas: the term is one number for a pair of lines, whichever comes first. Which of the two asked is told by the order, and so by a hearer in time.)*
4. **After lines that anybody might have sung, nothing is a reply.** Nothing was asked.

*With every invented chance made up to twice as large or as small, at random, two thousand times: it turned over in 999 of 1,000, pointed at the chairs every time, and put the loop under the reply in 992 of 1,000.*

## 3. The principle

What does a line ask? What it leaves unexplained, the others being there: ask(i) = −log₂ P(line i | the other lines). In the house song the step asks 2.4, the lamp 2.4, and **the chairs 4.6.** In the loop every line asks 0.9.

> ## what line i gains by x ≤ what line i asked
> **A line can be answered no more than it has asked.**

*Proof.* P(line i | the others, and x) is at most 1. ∎

> **In one sentence: a strange line is a question, and the right line is the one that makes it no longer strange.**

*And so the plain song has no right line. No line can be right where nothing has been risked.*

## 4. What comes out of the ledger
- **A42 and A45: what lasts.** A strange line is the first to be sung away (NOTE_the_second_book), unless something in the song calls for it. **The reply is what calls for it.** A singer who has lost the chairs may get them back from the cup. So *the strange line that is answered is kept, and the one that is not is lost.*
- **A50: whose it is.** To the world the chairs are as strange as ever, for S(x) is against custom. Only within the song are they strange no longer. *Strange to the world, and at home in its song. That is what a company can both prove itself by and hold.* I wrote that sentence last night and stopped. It is derived now.
- **A47:** a c that is this song's, and asks for one line and not another.
- ~~**Section E's loops,** and the loop that has always won: by this it is nothing.~~ *Struck, 30 Dec (research vectors): only where a repeat is taken for a copy.*

## 5. "Something they can sing without pretending to be her"
The Muse's third point is fit(x, c) again, **with c the company.** By A48's law a line that serves V singers with lives of their own fits any one of them as 2/V − 1: *for three or more, shape it to what they share, and no further.* Everyone knows what it is to keep a place for somebody who will not take it. Not everyone has heard her train. **And A50 is the same thing from outside:** it is log₂[P(x | us)/P(x | anybody)]. *So the line for a company is the one that all of them could mean, and that nobody else would have sung.*

## 6. How near is this to the way that was struck?
**Near, and it must be said.** "Surprising at first, inevitable after": the chairs are strange when they come, and the cup makes them right. In November that was measured on real songs as *the share of its own surprise that a song teaches away,* against how the songs had fared. It ranked nothing, and it was rightly struck.
**What was measured then was fit.** By fit a song that says one thing over and over teaches its surprise away better than any. *So that count could not tell what the writer meant from its opposite.* I do not say that this one would have ranked songs, and **I do not ask that anybody try.** It is not a score. By formulas' lemma, any such measure that is climbed will strip a song of its returns.
**It is a gate, and a light one:** *what is strangest in the song is answered somewhere in it.* One question answered is enough.

## 7. What it says that is new, about a whole song (*forecasts, before any trial; no taste asked*)
1. **The odd line out.** People hear or read four lines and are asked, *which line does not belong?* With the train as the fourth, they name the train or the chairs. **With the cup, they name the chairs much less often.** The odd line has all but stopped being odd, *and not one word of it was changed.* (What the chairs leave unexplained: 4.8 bits beside the train, 3.2 beside the cup. The step and the lamp stand at 2.4 to 2.9 throughout.)
2. **Take one line away.** Take out the cup, and people say the chairs are out of place. Take out the step, and they say nothing of the kind of any line.
**Forbidden:** the chairs named as often with the cup as without it.

## 8. What it fails to give
- **P.** The chances are invented. For words they are what a speaker of the language knows. **For tunes nobody has them,** and I do not know that a tune can ask in this sense at all, beyond its ending (A43) and its way of moving.
- **Whether the question was worth asking.**
- **Returns.** ~~To this a return is nothing.~~ *Struck, 30 Dec: a return answers another question, "did you mean it?" (candidate 14).* It is wanted for other things too (A39, A45, A50's door).
- **Time.** It is reckoned when all has been heard. How long a question may be left open it does not say. *Deep reading has found what people do, with sentences:* **ask first** (asked and then answered, 34 kept in 100; the answer built in, 22; never answered, 12), and **answer while the line is still held:** a few seconds, yes; a whole page, hardly. *That is remembering, and not liking.*

## 9. What would break it
A slip in sections 1 to 3. The trials of section 7. A repeat that people call a reply.
**The strongest charge:** that it is known, and has a name (conditional mutual information, summed). *It is, and it has.* Formulas' join was near it. *What is ours:* that it is what the Muse meant; that fit cannot do it; ask and answer, with the bound; and what it does for a strange line that must last.

**Constants from old songs:** none. **Facts about people used:** none, but that they know their language.
