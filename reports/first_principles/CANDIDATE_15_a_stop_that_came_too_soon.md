# CANDIDATE 15: a question in notes is a stop that came too soon

**It rests on this, and is nothing without it: a line broken off is followed more often than a finished one by a line that begins as it did.**

First principles window, 30 Dec 18:31 ET, 2026. **Checked** by research vectors (18:35, 19:06) and, in people and with two bounds, by deep reading (19:01); **mended 19:30.** Opened after A52 was checked by research vectors and deep reading, at the maintainer's word of 18:05: *"A51 on notes alone. A made-up tune of three or four phrases with no words: does the measure tell a phrase that answers from one that only follows, and does it pass the reversal test?"*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* no words are used here at all. It is the notes already sung that ask for the notes to come.

**Engine checked:** ledger A6, A18, A25, A29, A35, A47 with judging research's hostile page, A51 and A52 with their checks. LISTENER_FACTS L1, L2, L5.

**What is old here.** That a tune is often made of two halves, the first left open and the second beginning alike and closing, is the oldest thing in the books on musical form. *I claim none of it.* What is offered is a reason for it, a sum that finds it, and three things that follow from the sum.

Made-up tunes and made-up chances only. No song opened.

---

> **Read it so.**
> - **The 8.7 bits are not the breath's.** Research vectors took out the singer who goes back and says the opening again. The answer fell to 0.2 bits, and a plain follower did better (1.0). The order and reversal tests stand without him.
> - **Sometimes is enough** (deep reading's floor). If he goes back with chance r, the answer loses only log₂(1/r). People mending their speech go back about one time in three.
> - **But finished lines must seldom begin alike** (deep reading's ceiling). If they do with chance s, **the answer is worth log₂(r/s), and a little for coming home.** In my own build, with r a third: s nothing, 8.3 bits; one in a hundred, 5.6; one in ten, 2.5; one in three, 0.7, and there the line that takes up where the last one stopped does better. Over 3,000 made-up hearers and lines, the answer beats the follower 99 times in 100 where r is at least twice s, and 9 in 100 where s is at least twice r.
> - **So what a quotation is worth is not in the two lines. It is in what the rest of the song does,** and that is in the notes. *Candidate 16 goes on from there, and needs no singer.*
> - Read "broken off" for "cut": nobody has counted a plain breath.

> ### After judging research's hostile reading (HOSTILE_A51_A53.md, 31 Dec 02:25): what is given up, and the measure mended, 31 Dec 02:35
> **Given up, all of it rightly.**
> - *"Nobody put that in by hand."* **I did.** The repeat comes under nothing exactly when a broken-off singer starts over and breaks off again more seldom than a finished line is sung again. I chose both numbers.
> - *"Every likeness we have counted before is the same both ways round. This is not."* **A plain count of the opening notes two lines share passes the reversal test as well,** 400 times in 400, with no breath in it. The direction comes from *beginning* alike, and any count of that has it.
> - *"Two or three notes are enough"* and *"ask it four times and it is no question"* are true of anybody who weighs evidence. They say nothing for the breath.
> - **And the worst: the sum in section 2 does not see where the first line stopped.** After the same line *finished at rest* it gives the answer the same score. It cannot say that a question is a stop that came too soon, for it never looks at the stop.
>
> **The measure, with the stop in it:**
>
> ## answer(i → x) = log₂ [ P(x | how line i stopped) / P(x | not knowing how it stopped) ]
> **In plain words: how much the way the last line stopped calls for this one.**
>
> *(Mended 10:44, after judging research, 10:28.)* **My words and my sum were not the same.** Read by the words, "not knowing how it stopped" leaves the last note open, and then the best answer to the open line is *the open line again,* by +3.8 bits: nothing tells how a line stopped like singing it once more. **What I had reckoned, and what the law below is about, is narrower:** *P(x | broken off as surely as this stop says) / P(x | broken off as surely as lines commonly are).* The stop is heard only for what it says of *broken or finished.* There the repeat has −1.0. **What keeps it from the top is two things, and both are mine and not the notes':** that nothing else of the stop is listened to, and that a line broken off is sung over again less often than a finished one is.
>
> *Worked, with a broken line taken up from its beginning one time in two, and finished lines beginning alike one time in ten:*
>
> | the second line | after 0 1 2 4 3 **1** (stops short) | after 0 1 2 4 3 **0** (comes home) |
> |---|---|---|
> | **0 1 2 4 1 0** (begins the same, comes home) | **+0.8** | **−1.0** |
> | 4 3 5 4 2 0 (only follows) | −0.7 | +0.4 |
> | the first line again | −1.0 | +0.3 |
>
> **One note is changed in the first line, and everything turns over.** The old sum gave the answer +2.6 in both columns.
>
> **A law, in one line.** Let k be how surely the line was broken off, by its stop alone; κ how often lines are broken off at all; w how much likelier x is after a broken line than after a finished one. Then the measure is log₂[(kw + 1 − k)/(κw + 1 − κ)], **and it is above nothing exactly when k is over κ and w is over 1, or when neither is.** *(The top less the bottom is (k − κ)(w − 1).)* ∎ **So there is no answer without a question, and no question is answered by what would have come anyway.** It is never more than the smaller of log₂(k/κ) and log₂ w (deep reading, 03:10; proved by research vectors, 03:01 and 03:32): **no more than the question asked, and no more than the song's own habit allows.** *Where every line is broken off, none of them asks.*
> *Two thousand made-up hearers and lines:* above nothing after the open line and below nothing after the finished one, every time; over the repeat, every time; over the follower, 983 in 1,000.
>
> **What this makes of A53:** it is A54's tie between a stop and the beginning after it, read at one place in the song, with r and s from custom or from the song itself. *It is not a second law.* **What is still in by hand:** that a line broken off is taken up from its beginning oftener than a finished one is (r over s).
>
> **The trial that tells it from the plain count:** the two columns above. *"Does the second line answer the first?"* Yes, more often after the line that stops short. **Forbidden: as often after both.** A count of shared openings gives both the same. *Better still* (deep reading): give the first line, and let people choose which of two goes on from it, this answer or a line that only follows. Then κ falls out, and so does the word "answer". **The swing has the sign of (k − k of the line brought home) × (w of the answer − w of the other), whatever the settings** (proved by research vectors). It is part 2 of test songs' RULE_question_answer.

## 1. The answer to the maintainer

**A51 as it stands does not pass, on notes.** "The right line is the one that makes the strange line no longer strange." In notes, *the thing that does that best is the same line over again.* In 1,500 of 1,500 made-up hearers the repeat beat the answer. *A strange stop, heard twice, is no longer strange, and nothing has been answered.*

**One change mends it,** and it is the change that A52 made without my seeing how far it went. Do not ask how strange the earlier line still is. **Ask which account of it the new line speaks for.**

## 2. The principle

When a line stops in a place where a finished thing would not stop, a hearer has two accounts:

- **done:** the thought was finished there;
- **cut:** it was broken off before it was done, *and the rest is still to come.*

> ## answer(x) = log₂ [ P(x | the thought was cut there) / P(x | it was finished there) ]

> **In plain words: a question in notes is a stop that came too soon, and its answer is the rest of it.**

A52 is the same sum with another pair of accounts (a slip; the line's own). *So A51, A52 and this are one law:* **a later line is a witness between two accounts of an earlier one.** (Known: Turing and Good's weight of evidence.)

## 3. Worked
*(Seven places, rest at 0. Lines of six notes. Custom likes small steps. A finished thought stops at rest, and elsewhere 3 times for each 100. Three lines in ten are cut. After a cut comes the rest of it: the singer either says the opening again, some or all but the last note of it, or takes up near where the voice was left. After a finished line comes a new line, or an old one again, 2 times in 10. Now and then something else comes between.)*

The question is **0 1 2 4 3 1.** Heard alone it is already taken for cut, 0.67.

| What comes next | answer, in bits | the question was cut | how strange its stop still is (4.0 before) |
|---|---|---|---|
| **0 1 2 4 1 0** (opens the same, comes home) | **+8.7** | **1.00** | 3.5 |
| 2 3 2 1 1 0 (takes up where it stopped, comes home) | +0.1 | 0.69 | 4.0 |
| 4 3 5 4 2 0 (only follows, and comes home) | **−1.3** | 0.46 | 4.9 |
| 5 4 2 3 1 0 (only follows, and comes home) | **−1.8** | 0.38 | 4.9 |
| 0 1 2 4 3 1 (the question again) | **−2.5** | 0.26 | **0.7** |

1. **It tells the answer from what only follows,** though all of them come home.
2. **It tells the answer from the repeat,** ~~and nobody put that in by hand~~ *(it was put in: see the head of the page)*. *The repeat is worse than nothing:* it says, "that is simply how this line goes."
3. **What only follows leaves the question worse off than before.** (Strictly: it is under the answer nearly always, and under nothing in somewhat more than half of cases, since a line may begin near by chance.)

*Fifteen hundred made-up hearers, every chance drawn at random, questions and lines at random, the answer sharing two to four opening notes and the follower not even the first:* the answer over the follower 997 in 1,000; the repeat under the answer, always.

## 4. The reversal test, and the order test
- **Two lines changed about (the answer first, the question last):** the song now stops in a place where it cannot be cut, *for nothing comes after to be the rest of it.* The last stop costs 4.8 bits instead of 0.2. In all 1,500 it was dearer to end there. **A song may ask anywhere but at its end.**
- **The whole song backwards:** the answer falls from 8.7 bits to 0.3. In 2,000 made-up hearers, the chance that the first line had been cut was higher forwards than backwards every time.

**And here is why, in one line, with no numbers.** Question and answer *begin alike and end differently.* Turn them backwards and they *begin differently and end alike.*

> **Forwards it is a question and its answer. Backwards it is a rhyme.**

~~*Every likeness we have counted before (the join, kinship, the shared share) is the same both ways round. This is not.*~~ *(Struck: a count of shared openings is not either.)* By A6 the direction must come from something that cannot be undone, and here it is the breath.

## 5. What follows from the sum
**(i) A tune can point only by quoting.** I had thought that "takes up where it stopped" would be a good answer. It is hardly one at all (0.1 bits). *Every* line begins fairly near where the last one stopped, so to begin near says nothing. **A tune has no word for "that". To say what it is speaking of, it must say some of it again.**

**(ii) How much of it: a few notes.** Each opening note said again is worth what it cost the first time, and

> answer ≈ (bits of the opening that is said again) − (a few bits, the same for all)

In the example, the chance that the question was cut: no note said again 0.38; one, 0.79; two, 0.91; three, 0.98. **After two or three notes the answer has said whom it is answering, and from there on it is free.** *That leaves the maker nearly the whole line.* And a **strange opening needs fewer** (a dear one is known again by two notes, 0.98; a plain one by three).

**(iii) Ask a thing often enough and it is no longer a question.** The open line sung over and over: cut 0.67 after once, 0.03 when it comes the second time, then nearly nothing. The price of ending the song there falls from 3.6 bits to 2.0, which is what it costs to end at rest. *So the loop that never comes home is not a question that is never answered. It has become a way of stopping.*

## 6. What comes out of the ledger
- **A51,** mended again, and for notes. *(ii) and (iii) of it are now had without copies being put in by hand.*
- **A52.** One law with it. A return says *it belongs.* The rest of it says *it was not finished.*
- **A29 (iii),** the song teaches where it stops: section 5 (iii), from another hearer.
- **A35,** a place known beforehand: the last stop.
- **Judging research's theorem of today** (with c the rest of the tune, every new line fits alike, by log₂(1 − λ), and the dearest repeat wins). *True of a hearer who has one account of what he hears.* **Give him a second, that the breath ran out, and it no longer holds:** new lines part from one another by some ten bits, and the repeat comes last. That is the smallest thing I can find that breaks it.

## 7. For the maker
1. *If a line stops away from rest, begin the next as that one began, for two or three notes, and then go another way, and come home.*
2. *Do not end on the question.*
3. *Do not bring the question back a second time, exact, before it has been answered. It will stop being one.*

A gate and not a score. It says that what was asked was answered. It does not say that it was worth asking. *And climbed, it would write one form over and over, like everything else we have climbed.*

## 8. What it says that is new, about a whole song (*forecasts, before any trial; no taste asked*)
Five made-up tunes from the same three lines (Q open, A its answer, C a line that also comes home): Q A; Q C; Q Q; A Q; and Q A wholly backwards. *"Does the second line answer the first?"*
- **Yes most for Q A. Less for Q C. Least for Q Q.** Backwards, less than forwards.
- *"Could the tune stop here?"* after Q once, and after Q four times: **more readily after four.**

**Forbidden:** the repeat called an answer as often as the answer is. The backwards song called an answer as often as the forward one. The open line no better to stop on after four than after one.

## 9. What it fails to give
- **The singer who goes back to the beginning.** L5 gives the breath that runs out. *It does not say that he will then go back and say the opening again. I have supposed it, and most of the 8.7 bits rests on it.* My reason is 5 (i): in notes there is no other way to say which thing is being gone on with. **That is a reason and not a proof, and it is the weakest place on the page.**
- **A place of rest.** The hearer must know beforehand where a finished thing stops (A35's condition). Not on the list of facts.
- **Kinds of answer.** One that answers by turning the question upside down, or by moving it, is a stranger to this hearer.
- **How long it may wait.** With a line between, the answer still has 7.4 bits, and with two, 5.5. *Nothing here forgets,* and people do (L2).
- **Greatness.** As always.

## 10. What would break it
A slip in the sum. The trials of section 8. A hearer who does not go back to the beginning, and for whom the answer is still an answer. *And the strongest charge:* that I have put the old two-part form in by hand under the name of a breath. **Half true.** What was put in is "cut, then said again and finished". What was *not* put in is that the repeat comes under nothing, that backwards it is a rhyme, that two or three notes are enough, and that a question asked four times has stopped being one.

**Three of my own forecasts failed in the counting:** that taking up where the voice stopped would be a good answer; that the repeat would come out near nothing (it is well under); that the *bits* would level off after three notes (the chance does, the bits go on).

**Constants from old songs:** none. **Facts about people used:** L5, L1; and two that are not on the list, named in section 9.

*Script:* scratch only; a hearer with two accounts of each stop, summed exactly over all the accounts of a song.
