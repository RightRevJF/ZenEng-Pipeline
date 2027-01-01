# PAGE 1: learning progress, for the simplest learner. No middle, no arrow in the sum, nothing left at the hundredth hearing. STRUCK
*First posted 31 Dec 09:55 ET; last mended 31 Dec 10:48. The full record is in git.*

Learning progress window, 31 Dec 2026. **Struck by its own author as a measure of a song.** Three things in it are worth keeping (section 7). **Section 3 (iii) checked by research vectors, 10:25, and mended there: one claim was wider than its proof.** The table and sections 4 and 5 wait for formulas.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Engine checked first, and this field is not new here.** It is the writer's fourth way (18 Nov, `studies/way4/`: no measure met its rule on 1,795 songs), then PR05 and PR05b (10 Dec; three failures of the repeat probe; struck by research vectors, 13 Dec). *I found them on checking; they are not in my order.* This page is not a fourth form and proposes no measure. It asks what the mathematics says before any song is read. Ledger: A6, A21, A44, A51 (the triangle), A55, C10, C11, C15.

*Letters, as the ledger has them:* H is how varied the lines are, U how unsure he is of the next. *(My order had the two names the other way about.)*

---

## 1. The formula
> ## progress(song) = log₂ [ P(the song | its ways already known) / P(the song | its ways learned as it goes) ]
> **In plain words: what the song cost him while he was learning it, less what it would have cost him had he known its ways from the start.**

*Where it comes from.* Schmidhuber's progress at one line is the cost of everything heard so far by what he knew *before* the line, less the cost of the same by what he knows *after* it. **Add that up over a whole song and the middle terms cancel:** what is left is what he paid, less what his final self would pay. PROVED (one line, for any learner whatever). *This is what online learning calls regret.* "Its ways" are the habits, one line back, that fit this song best. For the learner below, "his final self" and "its ways already known" differ by no more than a fixed amount, however long the song.

**The field has a second form, Bayesian surprise:** how far a line moves his beliefs.
> **lesson(line) = D( what he believes after it ‖ what he believed before it )**

*And surprise parts exactly into the two:* **surprise = lesson + what would still surprise him, now that he has learned it.** PROVED (one line).

**The learner** is formulas' (KT), with one row for each line. He knows there are K kinds of line. He looks one line back, and
P(y after x) = (times y has followed x + ½) / (times x has been followed + K/2).
For him the lesson is **g(times y has followed x + ½) − g(times x has been followed + K/2)**, where g(a) = [ψ(a + 1) − ln a]/ln 2, a number that only falls as a grows (ψ is the digamma function).

## 2. The four cases, hearing by hearing
Eight lines, three kinds. The first line is given, and each hearing starts afresh at the top. In bits. Noise is the average over all 6,561 ways of laying three lines in eight places, each one played over again the same.

| | progress, 1st hearing | lesson: 1st | 2nd | 10th | 100th | still paid at the 100th |
|---|---|---|---|---|---|---|
| **loop** A A A A A A A A | 3.9 | 1.0 | 0.04 | 0.001 | 0.00001 | 0.01 |
| **round** A B C A B C A B | **7.5, the top of all 6,561** | 2.4 | 0.3 | 0.01 | 0.0001 | 0.04 |
| **noise** | 6.0 | 4.0 | 1.2 | 0.2 | 0.017 | 6.2 |
| **song** A A B A C A B A | 6.2 | 3.9 | 1.2 | 0.2 | 0.015 | 6.0 |
| the song backwards | 6.2 | 3.9 | 1.2 | 0.2 | 0.015 | 6.0 |

**The song and the noise get very nearly the same marks.** By the first form the round wins again. By the second the top (5.2) goes to layings like A A B C C A C B, *where no line is ever followed twice by the same thing:* the noise corner.

## 3. Has it a middle? No, and here is why
**(i) The lesson is greatest at noise.** PROVED by the leading terms, for long songs made by fixed chances. After n lines it is ½ · (forks) · log₂ n, and a part that is greatest when everything is equally likely. *A fork is a line that has been followed by one thing and by another: forks = the sum, over the lines, of (different followers − 1).* A loop has none, a round none, noise the most there can be.

> **The field says noise has nothing to teach. For a hearer of this kind that is false. Noise teaches him its odds, and it has the most odds to teach.**

**(ii) There is no "just right" in the lesson either.** For a line heard as often, the rarer the follower the greater the lesson, always. PROVED (g only falls).

**(iii) By the first form, the fair hearer makes the same progress on every song.** KNOWN (Shtarkov; Grünwald's tutorial, section 2.5.3), and it is the heart of the matter. There is one hearer whose worst case is as small as can be, and *for him progress is the same number on every song there is.* On eight lines of three kinds, 6.1 bits: loop, round, noise and song alike. *(He is an ideal: he must be told beforehand how long the song is. Formulas' learner is not he, and runs from 3.5 to 7.5.)* **And for any other hearer:**
> **the average of ½^(his progress − the fair amount), over all songs weighed as the fair hearer weighs them, is exactly 1.**

*Whatever he makes over the fair amount on one song he falls short of on others.* PROVED (it says only that his chances add to one). ~~So any order of songs whatever can be had, by choosing what he leans to beforehand.~~ **So how he orders songs is set by what he leans to beforehand.** *(Mended after research vectors: any order whatever can be had only if his leanings may be any chances over whole songs, and such a hearer is no longer a learner. If they are beliefs about one-line-back habits, two songs with the same counts of what follows what always tie, and that touches 2,072 of the 2,187 songs of eight lines that begin on A.)* Progress in this form is a way of writing a taste down. It is not a source of one. *(C11 had met this without its name: "2.3 bits on eight lines, for a loop and for a song that is all new alike".)*

**Is it U and H in disguise? No.** It is a sum of logarithms of chances, or a count of forks, and not a weighted sum of U and H. *A51's triangle does not strike it. It goes to the corners all the same: the first form to the round (by count, at eight lines), the second to noise.*

*With C11's hearer, who asks only "new, or heard before?", the lesson does have a best point: half the lines new. That is C10's half, and the long round A B C D A B C D stands on it with all the rest.*

## 4. Has it an arrow? Not in the sum
**For this hearer, looking any number of lines back, the whole lesson and the whole price are the same backwards, but for the two ends.** PROVED. Each count climbs one step at a time, so the sum hangs on the final counts and not on their order. Backwards, every road is walked the other way as often, and a line is left as often as it is entered, except the first and the last. *Looking one line back, the difference is exactly* g(K/2 + times the last line is sung − 1) − g(K/2 + times the first is sung − 1). **A song that ends on the line it began with has none.**

**"Learning runs one way" is true, and it does not help us.** The lesson comes early in the song (0.73 of it in the first four steps of seven) *and early in the song backwards* (0.67). **It is the hearer's arrow and not the song's.** What does differ is *where* the lessons fall, which is C15's finding over again.

*To first principles (31 Dec 09:44), who asked whether learning progress has an arrow for a KNOWN song: no.*

## 5. The hundredth hearing
**At the j-th hearing he learns about 0.72 × forks / j bits,** *(0.72 is 1/(2 ln 2))*. PROVED for large j. It goes to nought for every song, *and faster for the loop and the round, as 1/j².* What survives:
- **Not the lesson. The surprise.** At the hundredth hearing the song still costs 6.0 bits and teaches 0.015. *He goes on being caught, and he is no longer being taught.*
- **So this field and A55 say opposite things of the same place.** A promise kept seven times and then broken surprises by 4.1 bits and teaches 1.0. *However long it was kept the shock grows without end, and the lesson never passes 1.05 bits.* PROVED (g(½) is the ceiling). By this field's rule, a surprise that teaches nothing is noise and ought to bore. By A55 it is the last thing in the song to go quiet. **Only people can say which, and learning progress gives A55 no support.**
- **What counts as a fork is a matter of how far back he sees.** One line back, this song has two. *Two lines back it has none, and is a round.* If he knew his exact place all through, no song would have any, and every song of one length would teach him exactly the same. **Known well enough, every song is a round, and so is a noise played over again the same.**

## 6. Your other questions
**Does the verdict on a line depend on the song? Yes, and the wrong way.** After A B A B A, a B teaches 0.07 and a C 0.86. After A C A C A they change places. *It passes the exchange, and what it always asks for is the thing this song has not done yet.* Our other measures were won by the loop or the round. The lesson is won by never repeating.

**Which facts does it need?** L1 (a line come back is the same line). That he learns as he listens, and weighs each hearing alike: that is C11's learner, and is not one of the six. **And one we do not hold: that people stay for what they are getting better at.** *I do not ask for it.* What print shows (all through a reading tool's account, not line by line):
- *Kidd, Piantadosi and Aslin 2012* (42 and 30 infants): they looked away most from what was very likely or very unlikely. **Their learner is nearly ours, but what they measured was surprise and not learning,** and by (ii) our lesson has no such hump. The first of the two results is a weak one (p = 0.049).
- *Ten and others 2021* (382 adults, small guessing games): the best account of their choices used progress *and* how well they were doing. Those left free gave the *easiest* game more than its share (33 in 100, where chance is 25), and the one that could not be learned about its share (23).
- *Poli and others 2020* (infants, abstract only): progress was one of three things that told how long they stayed.
- None of it is about anything heard a hundred times. *And way 4 found nothing on songs.*

**What would break this page?**
1. *A hearer who does not weigh every hearing alike.* The sum may then have an arrow (A6, formulas 31 Dec 05:38), and which way it points is a fact about people.
2. **A hearer who does not know beforehand how big the rule is.** *This is the field's best defence.* Such a one can decide that in noise nothing follows from anything, and stop. PR05b tried one and its rules collapsed into one early on. Sections 3 (i) and 5 are for a hearer whose rule has one fixed size.
3. A slip in a count. The figures are arithmetic on made-up forms, by a scratch script that is not kept here. *Everything needed to build them again is in sections 1 and 2.*

## 7. The verdict, and what I would keep
**Learning progress, for the simplest learner, is struck.** No middle, no arrow in the sum, nothing at the hundredth hearing.
1. **By the first form, the fair hearer makes the same progress on every song.** *So "what he paid, less what he need have paid" cannot rank songs, unless we say what he leans to beforehand.* That holds for every window, and not only for this one. *It is not shown for the second form, the lesson. There I have shown only that formulas' learner puts noise at the top.*
2. **Surprise = lesson + what is left.** The two part company for good when a song is known, and A55 lives wholly in the second.
3. **Forks.** What a song has and a loop and a round have not, *for a hearer of short sight*, is a place that has been left in more than one way. Noise has them too, so it is no measure. It says where to look.

**Next, since this is struck:** the hearer of point 2 above, who must decide how big a rule to believe in. *Does the field's promise about noise hold for him, and does he put a middle anywhere but on a round?*

## What I read
All through the fetch tool's account of the paper, none line by line.
- [Schmidhuber, Driven by Compression Progress](https://arxiv.org/pdf/0812.4360): the definitions, at length.
- [Oudeyer and Kaplan 2007, What is Intrinsic Motivation?](https://pmc.ncbi.nlm.nih.gov/articles/PMC2533589): the formulas, at length. *They warn that progress must be measured among like situations, and not from one moment to the next.*
- [Baldi and Itti 2010, Of Bits and Wows](https://pmc.ncbi.nlm.nih.gov/articles/PMC2860069): most of it. *They take the distance the other way round, and give the falling off as one over the hearings. The proof in section 4 holds for either way round.*
- [Kidd, Piantadosi and Aslin 2012, The Goldilocks Effect](https://pmc.ncbi.nlm.nih.gov/articles/PMC3359326): at length.
- [Ten, Kaushik, Oudeyer and Gottlieb 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8514490): most of it.
- [Grünwald 2004, a tutorial on minimum description length](https://arxiv.org/pdf/math/0406077): sections 2.5 and 2.6. *Shtarkov's own paper I have not read.*
- [Poli, Serino, Mars and Hunnius 2020](https://www.ndcn.ox.ac.uk/publications/1133731): abstract.
