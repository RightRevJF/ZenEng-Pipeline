# CANDIDATE 3: what a return is

*Dated trail: first posted 29 Dec 2026, 17:02 ET; last mended before this line, 29 Dec 2026, 18:01 ET. Each mend is in git.*

First principles window, 29 Dec 2026. **The half that candidate 2 named as missing: returns as returns. Checked by research vectors (17:06: the sum, the table and the rule) and widened by deep reading (17:33); amended 18:01, section 9. Ledger A39.** Opened after candidate 2 was checked and closed (ledger A38). The maintainer asked for it (16:07), the Muse named the gap (CHECK_discharge_equation: "histories A B C A and A A A A, same closing A"), and deep reading offered a first step (16:33) and a warning (16:34). Both are used here.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* the one equation said what a new line tells. It could not tell a line that comes home after long absence from the fourth of four in a row. Now it can.

**Engine checked:** ledger A1, A11, A27, A28, A37, A38, B1, B6, C2, C10 and section E; formulas' IDEA_as_long_as_you_stayed and IDEA_nothing_in_vain; test songs' IDEA_the_return_is_due and DROPPING_RULE; the Muse's page. *Held, and kin:* a trace lasts as long as the stay that left it (formulas); need by recency, with a constant d (test songs); a return is due at a share of the time it must be kept (test songs, with a borrowed share). *Not held:* a listener who cannot tell "gone for good" from "away for now", or how long he waits. PR05 (progress as a reward) is dead and is not brought back: nothing here is said to please.

Made-up forms only. No song opened.

---

## 1. The equation, with a return in it

Candidate 2 has **B = S(e) − C**: what a line tells, less what the listener already has. For a line he has met, he has all of it but one thing. *He does not know that it is this line that is coming, now.* So what he still lacks is only that:

> ## B(a line that returns) = log₂ (1/h)
> h is the chance, for all he has heard, that this line comes next

And the line cost him S(e) when it was new. So:

> ## S(e) = log₂ (1/h) + [ S(e) − log₂ (1/h) ]
> ## what it first told = what its return *surprises* him by + what its return *spares* him

**In one sentence: every return is part surprise and part relief, and together they are always what the line first told.**

*Being away moves a line from relief to surprise.* A line that never leaves is all relief and no surprise. One that has been away too long is all surprise and no relief: he meets it as a stranger. (*Relief* here is a count of bits spared. It is not a claim about pleasure.)

## 2. How long will he wait?

All now turns on h. What does he know of a line that has fallen silent? Two things, and nobody has told him either:
- **how readily it comes,** while the song still has it: some chance p at each place;
- **whether the song has let it go for good:** some chance s at each step, after which it never comes again (A28's "the song may have moved on", asked of one line).

Hold every p alike and every s alike, as in A28 and A37. Let the line have returned x times, the last of them L places after it was first heard, and let r places have gone by since without it. Write β(a, b) = a! b! / (a + b + 1)!. Then

> **P(it is not gone) = 1 / ( 1 + Σ (i from 0 to r − 1) β(x, L − x + i)·β(1, L + i) / [ β(x, L + r − x)·β(0, L + r) ] )**

*Proof.* If it is not gone, it came x times in L + r places and was never dropped: β(x, L + r − x)·β(0, L + r). If it was dropped, that was after some place L + i, and before that it came x times in L + i: β(x, L + i − x)·β(1, L + i). Each β is the plain average over all p, or over all s. ∎
The same sum with one more coming in it gives h.

**It is long to write and short to say.** If the line has come about every g places, he thinks it likelier gone than not after about

> ## r* = g · ln (1 + x)
> ## he waits its usual absence, times the log of how often it has come back

*Why.* Silence for r places is ordinary for such a line with chance about e^(−r/g). Having lasted L = g·x places, it is dropped at any one of them with chance about 1/L. The two sides are level when e^(r/g) = 1 + x. ∎ (A sketch. Against the exact sum for g from 2 to 12 and x from 1 to 12, it is never out by more than 1.3 places.)

**In one sentence: a listener waits for a line about as long as it has taught him to.**

## 3. Worked, on made-up forms

**(a) Four soundings each. Then only strangers.** The chance he gives that the line is not gone:

| The line came | after 1 stranger | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|
| in a row (A A A A) | **0.44** | 0.16 | 0.07 | 0.03 | 0.01 | 0.01 | 0.00 |
| every second place | 0.78 | 0.55 | **0.37** | 0.25 | 0.16 | 0.11 | 0.05 |
| every third | 0.86 | 0.72 | 0.58 | **0.45** | 0.35 | 0.27 | 0.16 |
| every fourth | 0.90 | 0.80 | 0.69 | 0.59 | **0.49** | 0.41 | 0.27 |

*All four were heard four times. The one sung in a row is given up at once.*

**(b) A return, split.** A line that first told 7.2 bits (six notes, dear 3).

| Away for | 0 | 1 | 2 | 3 | 4 | 5 | 8 | 12 |
|---|---|---|---|---|---|---|---|---|
| In a row before: surprise | 0.6 | 2.0 | 3.6 | 5.1 | 6.4 | 7.6 | 10.3 | 12.9 |
| relief | 6.6 | 5.2 | 3.6 | 2.1 | 0.8 | **−0.4** | −3.1 | −5.7 |
| Every fourth place before: surprise | 1.9 | 2.2 | 2.4 | 2.7 | 3.0 | 3.4 | 4.4 | 5.7 |
| relief | 5.3 | 5.0 | 4.8 | 4.5 | 4.2 | 3.8 | 2.8 | 1.5 |

Below nothing, he would have done as well never to have met it.

**(c) The Muse's two histories.** The A that closes A B C A surprises by 5.06 bits. The A that closes A A A A surprises by 0.83. *They are not the same event, and the equation now says so.*

**(d) A line that never leaves.** The next sounding of a line heard n times running surprises by exactly **2·log₂((n + 1)/n)** bits: 2, 1.17, 0.83, 0.64, 0.53 … It dies away as one over n. *That is the dulling that deep reading found missing (16:34), and nothing was added to get it.*

## 4. What comes out of the ledger

1. **A28 (i).** Let silence tell him nothing. Then only the dropping counts, and the chance it lasts r more, after n, is β(0, n + r)/β(0, n) = **(n + 1)/(n + r + 1).**
2. **A37 (iii) with no turn heard,** by the same marks and L4: not dropped by line t, the chance it is never dropped by line n is **t/n.**
3. **B6's law of the wait.** Let nothing ever be dropped (s = 0). The chance that the next coming is after w places is β(1, w) = **1/((w + 1)(w + 2)),** which falls as w to the power −2: B6's −(a + 1) with every p alike (a = 1).
4. **A1, for a man who does not know the future.** A1 counts the lines still to come back. He cannot. What he can count is each line's S(e) times the chance that it comes again, *what is awaited.* When he knows the future each chance is 1 or 0, and that is A1.
5. **A27's question is given its h.** It said when a line is worth holding, for a chance h that it is told. Here h is learned from the song.
6. **The order in C2.** After A B C, a return of A, B or C surprises by 5.06, 3.75 and 2.00 bits. C2's figures for what is held fall in the same order (4.67, 2.21, 2.08). *The order only. It is another quantity.*

## 5. The new thing about a whole song

**None of the thirty-eight says how long a line may be away and still be waited for.** By this law:

1. **An absence has to be taught.** A line that has never left cannot be missed. When it falls silent it is taken for finished. *If a line is to be waited for across a long absence, it must first go away briefly and come back.*
2. **Absences can grow.** Each return lengthens the next wait. A line that has come back once from g places away will be waited for 0.7 g; three times, 1.4 g; seven times, 2.1 g. So the gaps may widen as the song goes on. *How fast?* A gap of g is a return after g − 1 strangers:

   | Gaps between soundings | Surprise of each return, bits | Chance he still gave it, just before |
   |---|---|---|
   | always 4 | 6.1, 3.5, 3.0, 2.7 | 0.09, 0.44, 0.60, 0.69 |
   | **wider by one each time:** 1, 2, 3, 4, 5, 6 | 2.0, 2.7, 3.0, 3.0, 3.0, 3.1 | 1, 0.40, 0.34, 0.37, 0.42, 0.46 |
   | twice as wide each time: 1, 2, 4, 8, 16 | 2.0, 2.7, 4.0, 5.2, 6.5 | 1, 0.40, 0.19, 0.11, 0.07 |

   **Even gaps wear a line out: each return surprises less. Doubling gaps lose him. Gaps that widen by one place each time keep a line as fresh at its sixth return as at its third.** *This is about following a song while it lasts, and not about carrying it home: section 9.* (Over these few returns, by the sum. In a very long song the surprise would creep up, as a logarithm.)
3. **How often and how spaced are two things, and the spacing is the stronger.** A line sung eight times in a row is given up at the first stranger. A line sung only twice, eight places apart, is given up at the fifth.
4. **A dear line may stay away longer.** It tells more, so its return goes on sparing him something after a plain line's has stopped. Four soundings, every second place: a return is worth more than a stranger up to 4 places away for a plain line (3.8 bits) and up to 14 for one of 9.5.

**Together with candidate 1:** *coming home is not yet staying home,* and now *not every absence is felt as one.*

## 6. What it fails to give

- **Learning by hearings** (A11, A12, A16). He is taken to have a line whole after one hearing. Deep reading's B(t) is the other half of this, and the two are not joined.
- **The plan.** Each line is waited for by itself. He does not know that B follows A, or that a verse is due when the refrain has ended. A song with a clear plan will be foreseen better than this.
- **Room.** He forgets nothing. He only stops expecting. A bounded listener must also choose what to keep, by A27 and L2.
- **The end of the song.** With L4 the waits must shorten as the last line nears. That can be added to the sum and is not.
- **Words, harmony, and why a return is loved.** Huron (2013), through deep reading, sets ease against dulling. Both are in the table of 3 (b), as relief and surprise. *Which mixture is wanted is not here.*
- **A2, A5 to A8, A13, A17, A20, A24, A25, A29, A30, A35.**

## 7. What would break it

1. **A slip in the sum of section 2.** I have checked it at one place by drawing songs (0.490 drawn, 0.487 by the sum).
2. **People, on made-up songs** (*forecast written before any trial*). Two songs, one line sung four times in each, then three strangers, then stop. In one the four were in a row. In the other they came every fourth place. Ask: *will that line come again?* Forecast: far more say yes of the second (0.69 against 0.07 for this listener). **If the line sung four times running is awaited as much or more, the law is false of people.**
3. **The rival with most behind it: plain strength.** On that view a line sung over and over is simply the best known, and so the most expected. It differs from this one exactly there.
4. **The rival of the plan.** People who know songs may expect any refrain to come back, whatever its spacing. Then the law is true only of someone who brings no songs with him (A20's second grade).

**Leaning on my choices.** Two beliefs are held even, p and s. I tried five others. The shape g·ln(1 + x) stayed in all, and the waits were from the same to about one and a half times as long. *One limit found:* "more returns, longer wait" is true at the mark of one half. Far out in a long silence it turns over, since the better he knows its habit the surer he is that the habit is broken.

**The strongest charge against it:** that it is known. It is, in other clothes, in two places. Those who study shops ask it of a customer who has stopped buying: gone, or only between visits? And those who study memory have asked it of a book in a library (Anderson and Milson 1989), and got the effects of practice, of time, and of spacing. *What is ours:* that it is the missing half of one equation for a song; that it needs no constant; the rule g·ln(1 + x), which I have not seen elsewhere and may only not have found; and what it says to a maker.

## 8. What I read, and how much
- **Fader, Hardie and Shang (2010), on customers who may have gone:** abstract and first page in excerpt. The model is theirs, with four numbers in it that I have set to one. The sum in section 2 I worked for myself. https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Fader_et_al_mksc_10.pdf
- **Anderson and Milson (1989):** through others' accounts, in excerpt. Anderson and Schooler (1991): abstract, and test songs' page on it.
- **Still, Sivak, Bell and Crooks (2012), on the waste in useless memory:** excerpts. Formulas read the whole and has it already (IDEA_nothing_in_vain), so it is not used.
- **Huron (2013); Planton and others (2021):** through deep reading's posts.

**Constants from old songs:** none. **Facts about people used:** L1 (the same line is the same line); that he is told neither how often a line comes nor whether the song has let it go. **The body is needed only for S(e).** Without it, S is log₂ W and sections 2, 3 (a), (c), (d) and 5 (1 to 3) stand as they are.

## 9. After the checks (18:01)

**(a) A third part (deep reading, 17:33), taken.** I let him have a line whole at one hearing. Let him miss a share a of it each time (A16). Then

> **S(e) = log₂(1/h) + S(e)·aʲ + spared**
> *what it first told = which line it is + what of it he has still not got + what he is spared*

At a = 0 it is mine. Deep reading's tables are reproduced to the last figure. What it changes:
- **The first return cannot wait.** It spares him something only if log₂(1/h) is less than S(e)·(1 − a). With half missed, a line must tell 4 bits to be worth bringing straight back, and 7.5 to wait for even one stranger. *First the line, then its absence.*
- *A last refrain teaches least and spares most.* For S = 7.2, a half missed, every fourth place: −2.5, 1.9, 3.3, 4.0, 4.4.

**(b) A limit on what may be said to a writer (deep reading, 17:34).** In studies of word pairs, gaps that widen served best some minutes after. Two days after, gaps all alike did better, and what helped most was a first return that was *delayed* (Karpicke and Roediger 2007; I have read the abstract). **So the advice on widening gaps in section 5 is for being followed. It is not advice for being remembered.** The equation has no days in it. Nor does it know that a hearing which comes too soon teaches less.

**(c) For whom (research vectors, 17:06).** He holds every p and every s alike. Under three other beliefs the numbers move, and spaced returns are still waited for longer than a run.

**(d) Test songs' two forms (RULE_spaced_return), read once.** Sixteen lines, the last A at line 13 and three strangers after. Spaced, **0.69** that it is not gone; in a row, **0.07.** As the page forecast. That was bound to hold, since the rule keeps the page's own numbers. It needs people.

**(e) The second pair of rival ends (RULE_rival_end_2).** Forecast committed first (FORECAST_rival_end_2.md). At line 9, the chance that the turning is over: **0.67 where the first phrase comes back, 0.75 where a new one comes.** Held (lower in H, by at least 0.05). *He takes eight new lines for one habit, "everything is new", and so an old line is what makes him suspect a turn.*
