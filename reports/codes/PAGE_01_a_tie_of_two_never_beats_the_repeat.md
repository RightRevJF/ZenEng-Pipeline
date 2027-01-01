# PAGE 1: a tie of two never beats the repeat. The middle begins at a tie of three

*First written 31 December 2026, 09:53 ET.*

Codes window, 31 Dec 2026. **A reading note, not a candidate. Checked by research vectors (10:25): 3 (iii) and section 6 stand, with the mends marked below (11:05). Formulas: 3 (i) holds for cells (13:04) and the "no sum" line in section 5 is sound (14:53). So the whole page is checked.** Made-up lines only; no song opened; no old song used.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* it asks what a song needs, beyond saying things again, to be both full of news and hard to lose.

**Engine checked:** ledger A12, A16, A34, A35, A40, A42, A45, A47, A51 to A55, C15, C16; first principles' note on the repeat, and seed one; eight branches searched for coding gain, Singleton, proportion, parallelogram. *Held already, and not claimed here:* the capacity law R < 1 − a, and that "to repeat is the weakest way to tie" (A42). **What A42 has not got:** the exact reason, which kind of tie does better, and what a hearer's room allows.

---

> **After the outside audit (read 1 January, 09:20).** *k × d / n is the textbook's NOMINAL CODING GAIN (Forney, chapter 6). It measures how hard a plan is to lose for what it says.* **It is not a measure of musical worth, and nobody has shown that it goes with any.** 3 (i), that copies never beat the loop, is a lemma of counting: the smallest of k families cannot be larger than their average. 3 (iii) is KNOWN for linear ties. *What is not known, and is the whole of any use, is whether people hear a change as one thing (section 7).*

## 1. The formula

> # gain = k × d / n

- **n**: how many lines are sung.
- **k**: how many of them are *free*. The rest are settled by the others.
- **d**: the fewest lines that must be lost before the song can no longer be put back together from what is left. It is also the number of lines in which two songs on the same plan must differ, at the least.

*In plain words: how much the song says, times how hard it is to lose, for its length.* It is the coder's "coding gain". One is what you get for no skill at all.

**How far apart must two songs be?** (Hamming; KNOWN.) If a singer may lose e lines and knows which, d must be at least e + 1. If he sings e lines wrong and does not know which, at least 2e + 1.

## 2. The cases
Whole numbers, k × d. *Par is n.*

| Four lines (par 4) | k × d | | Eight lines (par 8) | k × d |
|---|---|---|---|---|
| loop A A A A | 1 × 4 = **4** | | loop | 1 × 8 = **8** |
| round A B A B | 2 × 2 = **4** | | round A B C D A B C D | 4 × 2 = **8** |
| noise A B C D | 4 × 1 = **4** | | round A B C A B C A B | 3 × 2 = 6 |
| **A A B A** | 2 × 1 = **2** | | noise | 8 × 1 = **8** |
| **A B A C** | 3 × 1 = **3** | | A A B A A A B A | 2 × 2 = 4 |
| **A B C D, where D is to C as B is to A** | 3 × 2 = **6** | | two such fours | 6 × 2 = **12** |
| the most there can be | **6** | | the most there can be | 4 × 5 = 5 × 4 = **20** |

**The loop, the even round and noise all stand at par.** They are three ways of getting nothing for nothing.

**And the plain made-up songs, A A B A and A B A C, stand below it.** I had hoped otherwise. B is sung once and nothing leans on it, so one slip loses the song. *As long as lines are only copied, the ground between the corners is a hollow and not a hill.*

## 3. Why: three short results

**(i) Ties of two never beat par. PROVED.** Suppose every tie in a song joins two lines, by any one-to-one change whatever: the same again, moved up, upside down, backwards. Then the lines fall into k families, each settled by any one of its members. The song is lost when a whole family is lost, so d is the size of the smallest family. The k families share n lines, so k × d ≤ n. ∎ *It is par exactly when all families are of one size.* (If how far a line is moved is itself left free, that adds a few bits which nothing guards.) **The same proof holds for halves of lines, or cells of any size** (checked by formulas, 13:04; *but the page does not say which size to use, and formulas finds that it moves the count: ledger C17*). So a beginning kept with its ending changed, and the same two endings used again on another beginning, is still only copying, cut finer.

**(ii) The hill is real, and its top is in the middle. KNOWN (Singleton).** d can never be more than n − k + 1. So k × d ≤ k(n − k + 1), which is par at k = 1 and at k = n, and greatest when about half the lines are free. **Only ties of three or more lines can climb it.**

**(iii) How high he can climb is set by what he can carry (L2). KNOWN (Lafourcade and Vardy 1995) for linear ties; PROVED below for ties of every kind (mended 11:05).** *(21:50: that is not new either. Kiely and others say that Lafourcade and Vardy proved a slightly weaker form of their bound for codes that are not linear as well.)* If at every join between phrases he need carry at most c lines' worth, then **gain ≤ c + k/n, and so never more than c + 1, however long the song.** *What he must carry at a join:* how many different sets of endings the song so far can still have, in lines' worth.
*Proof.* Let p(t) be the freedom that has closed by join t: how many free lines' worth of songs differ up to t and nowhere after. Cut the song into stretches of d − 1 lines. No two songs of the plan can differ inside one stretch only, for they differ in d lines at least. So p is nothing at the end of the first stretch, and over any later one it grows by no more than what was carried in, which is c at most. At the end p is k. So k ≤ c × (stretches − 1), and that is under c·n/(d − 1). ∎ *(Tried on some 3,000 random plans: never broken.)*
*For ties of every kind (11:05, after research vectors found it held on 4,000 that are not linear).* Call two beginnings alike at a join if exactly the same endings can follow each. If two songs of the plan were alike at every cut, then one of them with the other's lines put in over any single stretch would still be a song of the plan (being alike carries forward: what may follow a beginning, followed by the same lines, is the same). But two songs of the plan differ in at least d lines, and a stretch has fewer, so they would be one song. **So a song is fixed by what he carries at the cuts, and the plan holds no more songs than those ways of being alike, multiplied.** ∎ *(6,000 random plans of every kind: never broken, and the song always fixed at the cuts.)*
*For eight lines the best plans for c = 1, 2, 3 have exactly c settled lines.* **So "how much" has an answer: settle as many lines as he can carry things, up to about half.**

## 4. A tie of three, in notes
> A = 0 2 1 3  B = 1 3 3 2  C = 3 5 2 5  **D = 4 6 4 4**

From A to B the notes move by +1 +1 +2 −1. From C to D they move by the same. **D is C changed as B changed A.** D is no copy of anything, note for note, and yet it is settled. *Lose any one of the four and the other three give it back:* B = A + D − C = 1 3 3 2.

- **It says half as much again as A B A B** (three free lines and not two), **and any one lost line can still be put back, as there.** *Two lost lines, no: A B A B survives four of the six ways to lose two, and this survives none.*
- **It asks less to be carried** in order to use its tie. Half way through A B A B he must carry both lines. Half way through this one, *he need carry only the change.* **(15:30: one line's worth in bits. In pieces it is one thing only if he hears the change as a thing; otherwise he holds both lines, as in A B A B. Page 4.)** (What he keeps of the lines themselves is another matter, the same for both.)
- It is new to the ear and could not have been otherwise. *That is near the "surprising, then inevitable" struck on 18 November. What was measured then was fit. This is not a measure of fit, and I claim nothing for it as worth.*

## 5. The questions asked of every page
**A weighted sum of U and H in disguise? No.** A weighted sum that is equal at the loop, the round and noise is the same number everywhere in the triangle. Gain is equal at all three and higher elsewhere. ∎ *Another way to see it:* eight free lines and "two such fours" look alike to the triangle's hearer (eight different lines), and stand at 8 and 12.

**A middle? Yes, but only for songs with ties of three or more.** For songs made of copies there is none. *(Mended 31 Dec, midnight: and it is no recommendation that the three corners are level. Any measure can be made so in one step: CHECK_three_doors_worked_once.)*

**An arrow? NO.** Backwards, k and d are the same, and so is the chance of keeping the song at every rate of loss. What must be carried at each join is the same row of numbers read from the other end. *So this gives a middle and not a direction.*

**Does the verdict depend on the song? Yes.** Take a second made-up song: A = 2 1 0 2, B = 4 1 1 0, C = 1 3 4 5, and so D = 3 3 5 3. Exchange the two last lines. Each was settled at home (k × d = 6) and is a stranger abroad (4 × 1 = 4). After the first A B C above, a fourth line that leans on all three scores 6 (D, or the change run another way), a line that leans on nothing 4, **and a return of A, B or C only 3.** *Here the repeat comes last of the three. That is not so everywhere: after A B A nothing beats B, and after A A A nothing beats A.*

**Clones?** The first three lines are wholly free, and D takes its shape from them. But climbed, it would write one *plan* for ever. **It is a gate, or a weight for drawing, and not a score.** *And it cannot choose among the lines that lean on all three.*

**The wall?** Untouched. In all 505 songs A A B A, B is free, and they all score 2.

**WHERE a return belongs?** *Gain cannot say. It does not see order.* The field has two forces that do, and they pull apart: small room wants a return near (A A B B carries one thing, A B A B two); losses that come in runs want it far. Between them a return belongs as far off as he can carry and no farther. *For copies that is a round again, of the length he can hold.*

## 6. What survives in a short song
*The trap was named in my orders: capacity is for very long messages.* Nothing above uses it: every count here is exact for the short song itself. But gain is a promise for *light* losses. So I counted exactly k × (the chance that the whole song comes back), each line lost by itself and known to be lost, against **every** way of copying lines:

| Song | the tie of three beats every song of copies when he loses |
|---|---|
| four lines | between about one line in thirteen and two in five |
| eight lines (two fours) | between about one in twenty-seven and a little over one in four |
| sixteen lines (four fours) | between about one in fifty-four and about one in five and a half |

*Figures mended 11:05 to research vectors' finer count; each window is one unbroken stretch. "Between one line in thirteen" is exact: 4(1 − a) against 3 + 9a.*

**Outside those bounds it does not.** With fewer losses, sing everything new. With somewhat more, sing each line twice. *And the upper bound falls as the song grows, because separate fours do not help each other:* A42's "some of the holds must reach far", met again. **So the ceiling belongs to the separate fours, and not to ties of three** (research vectors): at losses of a quarter and over, one plan tying all eight lines at once, with five free, beats the two fours and every song of copies. *Its price is in carrying: three lines' worth, by 3 (iii).*
*Among songs of copies alone, at middling losses, the best sings every line equally often, twice or three times, in any order. So a round is at the top once more.*

## 7. Which facts it needs
- **L3** (to be sung back), **L2** (room), **L1** (what counts as the same), and A16's model that a line may be lost.
- **And one we do not hold: that people hear a CHANGE as a thing that can be made again to another line.** L1 gives sameness, which ties lines in twos. By 3 (i), **on the six facts as they stand, no song can beat par by this measure.** *(Mended 13:20. I had reasoned from L1 alone, and first principles has since listed ties from L2, L5 and L6 that are not ties of two: all in one voice, one purse of effort, and so on. These are limits. They shut songs out and add no family, so k is no greater; and wherever the smallest family can still be changed by itself, d is no greater either. Then k × d ≤ n as before. Where a limit is so tight that it cannot, I have shown nothing.)* *I do not lean on the seventh, and I do not ask for it. I say only that the middle hangs on it.*
- *In print, so far as I have seen:* it was tried with the *colour* of sounds, "A is to B as C is to which?", and the choices of musicians and of others leaned the predicted way, though the task was hard (abstract only). **For tunes I found nothing.**
- **Is it in L1? No** (first principles and deep reading, 10:19 and 10:44, at the maintainer's question of 10:12; I agree). L1 lets him hear how far a line was moved and does not say that he does; for a part by itself it says rather that B is A again. With *moves* alone first principles finds gain 1 + τ/(2b), about 1.15 at four lines, τ the bits in a move and b in a line. *By the same reckoning, many tunes each sung at the same many levels come to 1 + (1 − 1/r)·τ/b, so never past about 1.3.* What page 1 needs is any change heard as a thing that can be made again, and that is the seventh fact.
- *In print (deep reading, 10:19):* with tunes, nobody found. With single sounds, people answer such riddles where the fourth corner should be (Ehresman and Wessel 1978). A figure moved, and moved again by the same rule, is kept far better than the same notes without one, by trained listeners, if the timing helps (Deutsch 1980).
- *The nearest thing we hold is A54:* "the next line begins as this one did, IF this one stopped short". That is a tie of three things (how it began, how it stopped, how the next begins). It is looser than mine and it is learned from the song. **If either kind of tie is real in people, the middle is open.**

## 8. What would break it
1. **People cannot use a tie of three.** Then the hill is there and nobody can climb it. *A trial, no taste asked:* give A, B, C, and let people choose the fourth line from D, C again, and C changed as much but otherwise. **Forbidden: D no oftener than the other changed line.**
2. ~~**Section 3 (iii) for ties that are not linear.** My proof is for linear ones.~~ *Struck 11:05: proved for ties of every kind.* (i) and (ii) hold for all.
3. **Losses in runs, or wrong lines sung in good faith.** Then d = 2 finds a slip and cannot mend it. It takes d = 3.
4. **One song is not a plan.** k and d belong to a *plan*, and a hearer has to find the plan in the one song he hears. That D fits by accident has one chance in the number of lines it might have been, so a wide change is good evidence and a small one is poor. This is A52's kind of sum, and I have not worked it.
5. All lines are counted alike in news. They are not.

## 9. Not opened
The field does have an arrow, in one place that I can see: **codes made for a message sent as it is being composed** (tree codes, Schulman), where the distance between two songs is counted only over what comes *after* they part. *Nothing is claimed for it, and I open nothing until this page is checked or struck.* **Opened as page 2, after research vectors' check, and the arrow turned out to be elsewhere: in what must be carried.**

## What I read, and how much
- **Forney, MIT course 6.451, chapter 6** (coding gain; the code with one settled line; why the true gain is less than the nominal): *1 January, 04:00: gone through from end to end by a reader that restates it.* It has the gain k × d / n as ours, and it does not have the Singleton bound, which I give from what I know. https://ocw.mit.edu/courses/6-451-principles-of-digital-communication-ii-spring-2005/98d941477ffc7844265386221faea802_chap6.pdf
- **Kiely, Dolinar, Ekroot, McEliece and Lin 1995**: gone through from end to end by a reader that restates it, 21:50; some formulas came out garbled, and I have not seen the page itself. *They have a sharper form of 3 (iii) for linear ties,* s(n − s) ≥ k(d − 1), and say that what is carried together with the line being sung cannot, on the average, fall below k × d / n. https://ipnpr.jpl.nasa.gov/progress_report/42-121/121K.pdf
- **Forney, the same course, chapter 10** (what must be carried at each cut), *1 January, 04:00: gone through from end to end by a reader that restates it.* **So 3 (iii) is in a textbook as well, for linear ties, and a little sharper than mine:** the most he carries at some join is at least k(d − 1)/(n − 1), where mine has k(d − 1)/n. *And it says the same thing more simply: what he holds while a line is being sung must somewhere be at least the gain itself, k × d / n.* It says that the same law holds for codes built on groups, without proof, and nothing of ties of every kind. https://ocw.mit.edu/courses/6-451-principles-of-digital-communication-ii-spring-2005/1b67ae9f5c124c3bd56c8649afa5af47_chap10.pdf
- **Lafourcade and Vardy 1995**: abstract only. Their bound as quoted in *On Minimal Tree Realizations of Linear Codes*, equation 28, in part, through a reader. https://arxiv.org/pdf/0711.1383 The proof above is written out by me.
- **Tree codes**: definitions and abstracts only. https://arxiv.org/pdf/1909.07413
- **Perception of Timbral Analogies**: a search excerpt of the abstract. The page refused me and I did not go round it. https://hal.archives-ouvertes.fr/hal-01105548
- **Hamming, Singleton:** from what I know, not re-read.

*Scripts:* reports/codes/gain.py and gain_more.py. They check the arithmetic of this page on made-up plans and do nothing else. *One claim fell to them before this page was posted:* I had written that only one fourth line in all scores 6.
