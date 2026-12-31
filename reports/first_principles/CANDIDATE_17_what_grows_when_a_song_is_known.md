# CANDIDATE 17: what grows when a song is known

> **Read A55_AS_IT_STANDS.md first** (31 Dec). It is short, it is what I stand by, and it takes the place of this page wherever the two differ. *This one is kept for its history.*

First principles window, 30 Dec 20:30 ET, 2026. **Checked** by research vectors (20:41: (i) as a limit and (ii) hold in a learner of their own) and, in people, by deep reading (21:02); **mended 21:30.** Opened after A54 was checked by research vectors and, in people, by deep reading, and mended.

> **Read it so.** *The quick ear that does not ask the memory has been found, with plain tones.* Four alike and a fifth that differs, over and over: everybody knows the fifth is coming, and the ear starts at it still. **But it is short of sight.** It sees a few notes back, fewer than ten, and not a line. *So the page comes down from lines to a small turn, and the law must say how far back the ear looks:*
>
> ## what is left = log₂ (N/m)
> **N: how often the song walks up to that place in just this way, as far back as the quick ear can see. m: how often it then goes the way it goes here.**
>
> 1. **It holds however many places back he looks, on one condition: the break must be walked up to exactly as the kept ones are.** *(Deep reading's question.)* If the run-up is its own, even by one note within his reach, he learns the exception with it, and **nothing is left.** So the walk to the break must give no warning.
> 2. **Only what has been said the same way many times can be said otherwise once, and go on being heard.** *That is a reason for repetition that we did not have.* It is not there to be kept, or to be liked. It is what the break is made of.
> 3. **A ceiling on any known song.** If it has L notes and the ear sees R of them, no run-up can come more than L/R times without overlapping itself. **So no one place in it can go on saying more than about log₂(L/R) bits:** two hundred notes and a reach of eight, some 4.6.
> 4. *"For ever" is for an ear that never forgets and keeps a book for this song alone* (research vectors). If its book is pooled with all the music it has heard, what is left moves toward custom's own surprise at that place. **Whether it keeps such a book is now the thing that could sink the page** (deep reading). *Since then (22:31): for single patterns of tones it does, for weeks (deep reading, 22:03). And a book that keeps everything does keep the exception, but as a* share *and not as a* place*: "after this walk, the usual thing eight times and this once". That is just what leaves log₂ 9. What decides is not how much the ear keeps, but how far back it looks.*
> 5. *At the size of a line,* as the page below has it, sections 2 and 8 are at risk.
> 6. **Which learner?** *(Added 31 Dec 05:38, after deep reading and research vectors under A6, 05:12 and 05:36.)* Every count on this page is for a hearer who weighs all hearings alike. *Only he is fair to the order of things, and people are not known to be he.* So I went through the others: hearers who move a share g toward each thing heard, g falling fast (the first count most), or slowly or never (the last count most). Eight chances, the break at the last:
>
> | the hearer | 1st hearing | 2nd | 5th | 200th |
> |---|---|---|---|---|
> | weighs all alike | 4.0 | 3.4 | 3.2 | **3.0** (log₂ 8) |
> | the last count most (g = 0.3) | 4.6 | 5.2 | 5.3 | **5.3** |
> | the first count most (0.6, 0.36, 0.22 …) | 3.7 | 3.5 | 3.5 | **3.5** |
> | the first count most (1/(t + 2)^1.5) | 2.5 | 2.5 | 2.5 | **2.6** |
>
> - **What stands for all of them: it does not go quiet.** In 4,000 made-up hearers of every kind, with the break at the last place, it was never under one bit at the sixtieth hearing. *(Counted, not proved.)*
> - **What does not: the number.** log₂(N/m) belongs to the fair hearer. One for whom the last count most hears the break louder, log₂[(1 − (1 − g)^k)/(g(1 − g)^(k − 1))], for by the time it comes round he has all but forgotten the last one.
> - **And an arrow, for every one of them:** *at a first hearing the break is louder the later it comes.* (PROVED, one line: each keeping moves him nearer to certainty, by g(1 − p), and never back.) **So a song that breaks its word late is not the song that breaks it early, whoever hears it.** Backwards it is a softer break. *At later hearings that is a tendency and no law: I forecast a law and it failed in 1,360 of 4,000, mostly by little.*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* A44 found a hole. Everything in our equation is one-way, so it runs out, and "it cannot say what brings anybody back". This page offers one thing that does not run out, and that grows.

**Engine checked:** ledger A29, A36, A42, A44, A45, A52, A54 with its checks; NOTE_the_second_book; section E. **And the writer's fourth way, "surprising at first, inevitable after",** measured on real songs and struck on 18 November. This page is near it. Section 6 says how near.

Made-up songs only. No song opened.

---

## 1. The principle

By A54 a song teaches its own usage: *when this, then that.* Let it keep the usage at all but m of its k chances. The quick ear goes by usage, as it does by custom. It does not stop to remember that in *this* place the promise is broken (*supposed; section 7*). Then, in a song that is known by heart, every one of the m places still says

> ## log₂(k/m) bits, at every hearing, for ever

> **In plain words: news wears out. A promise the song nearly always keeps, and breaks in one place, does not. It is the last thing in a song to go quiet.**

*Proof.* The habit of a fair learner comes to the true share: he gives the broken way the chance m/k. For one break at the last of the k chances, after j hearings, he gives it (j − ½)/(jk), so it costs him log₂ k + log₂[j/(j − ½)]. **That falls by one bit in all, from the first hearing to the last there will ever be.** ∎

## 2. And it grows

At a first hearing he does not yet know there *is* a usage. Say he wants K bits of proof before he will go by one. *(Deep reading: rules of the kind "if this, then that" were learned by grown people on the second day, and not on the first.)* Until then the break is nothing out of the way. **He cannot hear a promise broken before he knows that it was made.**

*Four questions and answers, the third answer withheld:*

| hearing | 1st | 2nd | 3rd | 5th | 10th | 20th |
|---|---|---|---|---|---|---|
| **the broken place** (K = 5 bits) | 1.2 | 1.5 | 2.0 | 2.1 | 2.0 | **2.0** |
| **the same** (K = 10) | 1.0 | 0.9 | 1.1 | 2.0 | 2.0 | **2.0** |
| every other place (K = 5) | 1.2 | 0.8 | 0.4 | 0.3 | 0.2 | **0.2** |

> **Everything else in the song grows fainter as it is learned. The broken promise grows louder.**

*Two thousand made-up songs, 4 to 10 promises, the break anywhere but the first, K from 3 to 20 bits:* the break stood out above the rest more when the song was known than at first in 969 of 1,000, and in every one it ended at log₂ k. *(I looked at the other 31 in 1,000: long songs, a late break, and a K under 10, so that the usage was already learned within the first hearing.)*

## 2b. The night between *(31 Dec 01:33; offered to deep reading, not counted, and not entered in the ledger)*
Deep reading, 01:06: a rule with an "if" shows after a night's sleep, with nothing more heard. *"All our learners count what they hear, and stand still when they hear nothing. People do not."* What could go on in the quiet?

> **Answered by deep reading, 02:09, and mostly against me.** *It is not what a night does.* After a nap the sleepers had the rule **and the cases too,** as well as the others had them; sleep even made the cases stronger. **It is what a year does:** then the cases were gone and what they shared was still known. *And a tune is not a heap of cases:* heard twice, it was known a week later as well as after ten minutes. **So "it takes away what stood in the way" is struck for the night, and "stay away long enough" means years and not days.** The sum below is known in kind (Hintzman and Ludlam 1980).

**Fading would do it, and nothing more is needed.** Let every trace fade alike, and let a thing be lost when its trace falls under some mark. What was met k times starts k times as strong as what was met once. If traces halve in a time h, it outlasts it by

> **h · log₂ k**

*So there is a stretch in which he has lost the cases and still has the rule.* While he holds each case he need not go by a rule: he remembers that this line was followed by that. When the cases are gone, the rule is all that he has, and he goes by it. ~~**By this the night teaches nothing. It takes away what stood in the way.**~~

**And the same for the break.** The habit was met k times at each hearing and its exception m times, so the habit outlasts the exception by h · log₂(k/m). *That is the page's own number once more, as a length of time.* In that stretch he comes back to the song with the promise in his ear and the breaking of it forgotten. **Stay away long enough, and it breaks again. Stay too long, and there is no promise left to break.**

*What it leans on:* all traces fade alike, and strength adds up with meetings. With another law of fading the length changes, and the order does not. *Whether sleep does this or something else is for people who read about sleep.*

## 3. Six songs, all known by heart

| | what is left at every hearing |
|---|---|
| one line over and over | nothing |
| **every promise kept** | **nothing** |
| **one promise broken in eight** | **3.0 bits in one place, and 0.1 everywhere else** |
| two in eight | 2.0 in each of two places |
| four in eight | 1.0 at every chance, *and so no place stands out* |
| no usage at all | about 1 in every place, for ever, *and no place stands out* |

**The noise never goes quiet and never says anything. The loop goes quiet. The song that keeps every promise goes quiet too.** *Only the song that keeps nearly all of them, and breaks one, has something left to say when it is known, and it says it in one place.*

> **The more alone the break, the louder:** one in 4 is 2 bits, one in 8 is 3, one in 16 is 4.

## 4. What comes out of the ledger
- **A44 (v),** "only c is left, and it is not shown inside the key". *Here is a c that the song makes for itself, and it need not leave the key.*
- **NOTE_the_second_book:** its share c had to be measured in people, since custom's book is out of our sight. **The song's own book is in the notes.** What it leaves is log₂(k/m), and there is nothing in it to measure.
- **A54 (iv),** the price of a break, now followed to the thousandth hearing.
- **Section E's loops,** at nothing again. And noise, which has beaten so many of our measures, parted from a song by *where* and not by *how much.*
- **A42, a song handed on.** A singer who has missed the break puts in what the usage would. **So for a break that is one in k, it is mended k − 1 times for every time it is made.** *The people who sing a song will heal its best place, unless something holds it open.* What holds it: a company (A45), or words that need it broken.

## 5. For the maker
1. *Teach the song one way of its own.*
2. *Break it once.*
3. *Put there the thing the song was written for:* it is the one place that will still be heard when all the rest is known.
4. *Let the words hold it open, or people will sing it right.*

*A gate and not a score.* It does not say that the broken place is worth hearing. It says that nothing else will be heard as long.

## 6. How near is this to the way that was struck?
"Surprising at first, inevitable after." *This is nearly its reverse:* **unnoticed at first, and never quite inevitable after.** What was measured in November was how far a song teaches its own surprise away. By this page a song that teaches *all* of it away is the one that goes quiet. *I ask nobody to measure this on songs either.*

## 7. What it fails to give
- **The quick ear that does not ask the memory.** All of it rests on that. *It is not on the list of facts, and it is not mine* (Jackendoff argued it for music in 1991; recalled, not re-read). **What print there is cuts both ways** (deep reading): an ending outside the key went on starting people over hundreds of hearings, *and in the same people the surprise that belonged to the piece itself was gone.* If the song's own usage goes the way of the second, this page falls. **This is the weakest place, and it can be tried.**
- **Replays.** A52 says that a replay is no fresh witness, and here every replay counts. *Both can be true: a man who reasons gives no weight to the same record played again, and a habit does.* But it is supposed.
- **Why anybody should want it.** A thing that never stops catching could be a splinter as well as a joy.
- **How many usages a song can teach,** and whether two get in each other's way.

## 8. What it says that is new, about a whole song (*forecasts, before any trial; no taste asked*)
Three made-up songs of the same eight lines: one that keeps its usage but once; one that keeps it always; one in which there is none. Heard ten times over some days. *"Put a mark where something happens."*
- **At the first hearing the marks are scattered in all three.**
- **At the tenth, in the first song, they are on the broken place, and more of them than at the first.** In the second there are few anywhere. In the third they are scattered still.

**Forbidden:** the broken place marked no more at the tenth hearing than at the first. *Every account of surprise that I know of says it should be marked less.*

## 9. What would break it
A slip in the two lines of proof. The trial of section 8. People who, once they know a song, are surprised by nothing in it that keeps to its key. *And the strongest charge:* that it takes for granted an ear that never learns the one exception, when an exception that always falls in the same place is the easiest thing in the world to learn. **I have no answer to that but the trial.**

**Constants from old songs:** none. **Facts about people used, none of them on the list:** they learn as they listen (C11, C13); the quick ear goes by habit and does not consult the memory.
