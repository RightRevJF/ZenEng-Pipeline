# CANDIDATE 1: what else it might have been

*Dated trail: first posted 29 Dec 2026, 13:17 ET; last mended before this line, 29 Dec 2026, 15:59 ET. Each mend is in git.*

First principles window, 29 Dec 2026. **Checked by research vectors (13:25) and deep reading (13:30), and amended the same afternoon (section 9). Formulas has not re-derived section 4 and adds nothing to it (14:46). Ledger A37. Joined with formulas' A36 in CANDIDATE_02.**

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* one count, from which many of our certainties follow, and one new certainty about a whole song.

**Engine checked:** ledger section A in full, B, C, E and F; LISTENER_FACTS; deep reading's joining page and the pages of A9, A21, A28 and A33; both old EQUATIONS pages; Grok's LEAST_ASYMMETRIES_KLEIN. Searched on every branch for orbit, stabiliser, Boltzmann, multinomial, set partition and "no more turns". *Already held:* the four-group and its stabiliser (Grok, research vectors); the maximal invariant (A18); the evenness within a count (A21); one remark I lean on in section 6 (deep reading). *Not found:* one count behind them all, or the law of section 4.

Made-up examples only. No song opened.

---

## 1. The principle

> ## B = log₂ W − C
>
> **and the chance of being right is at most ½ to the power B.**

| Symbol | In plain words |
|---|---|
| **W** | How many songs this might just as well have been, for all the listener can tell. (If an answer would be right for e of them, W is their number divided by e.) |
| **C** | How much has reached him that tells them apart, in bits: what he took in, kept, or was hinted |
| **B** | What he still lacks, in bits. At nothing, he can know. Each bit over halves his chance |

**In one sentence: a listener knows a song exactly as far as the songs it might have been are ruled out.**

This is the formula on Boltzmann's grave, S = k log W, with the listener's knowledge taken off. *The ledger's entries differ in what W counts and in what pays C.*

**What fixes W.** The changes a listener takes as no change, or cannot yet rule out: a tune moved, lines renamed, lines in another order, the tune turned round. Such changes form a *group,* and the songs they carry this one to are its *orbit.* W is the size of the orbit.

**The maker's half.** To let a thing be known from the notes alone, the maker must rule the others out himself, by never using them. That costs him log₂ W bits of his freedom. **So one number has two owners: what the maker spends is what the listener is spared.**

## 2. Three short proofs, and all the rest leans on them

**T1 (for every listener).** Let X be the songs it might have been. Let each answer be right for at most e of them, and let what reached the listener take at most 2^C different values. Then *averaged over X, each song counted alike,* his chance of being right is at most 2^C · e / |X| = ½^B.
*Proof.* Fix any coins he tosses. His answer depends only on the value that reached him. For each value, at most e songs are answered right. So at most 2^C · e of the |X| songs are. ∎
Nothing is assumed about what he expects. An unfair listener does better on some of the songs and worse on others, and the average stands.

**T2 (when nothing tells them apart).** If C = 0 and each answer is right for exactly e songs, the average is *exactly* e / |X|, whatever he expects. (The same proof, with "at most" gone.) *This is why the ledger's fractions have no constant in them.*

**T3 (for the maker).** If no song in a stock may be a change of another, the stock holds at most one song from each orbit. If all its orbits have the same number of songs, W, then at most one song in W can be used, and the maker gives up at least log₂ W bits. ∎

## 3. What comes out

| Entry | What W counts | What pays C | What follows |
|---|---|---|---|
| **A10 (ii), (iii)** | N tunes; k! orders of k lines | what is kept | To name one without error needs B ≤ 0: **log₂ N** and **log₂ k!** bits |
| **A12** | 2^b ways a line might have gone | j hearings of c bits | Chance ½^(b − jc). Worked below: **n/h lines, share 1 − 1/h** |
| **A11** (strict limit) | the same | the same | Known whole needs j ≥ h hearings. If u lines are: u·h + (k − u) ≤ n, so **u ≤ (n − k)/(h − 1)** |
| **A15** | the songs it might still be, after hearing | the hearing | Each singer makes at most m · ½^B more. It can live only if **B < log₂ m**: the crowd must outnumber the songs it might be mistaken for |
| **A4** | the k ways to start a line of k notes elsewhere in itself | nothing | T3. If two lines are the same ring of notes begun at different places, or a line comes back to itself when begun later, someone who has lost the place mishears them. So at most one line from each full orbit: **at least log₂ k bits.** For four notes on seven pitches there are (7⁴ − 7²)/4 = 588 full orbits, so **at most 588** lines (a ceiling, and known not to be reached here) |
| **A35 (i)** | the q songs that differ in one part only | nothing | T3 again. Take the first part of each run of g + 1. Two right songs that differ only there cannot both stand, since the first slip would not be heard in time. **⌈L/(g + 1)⌉ parts given up** |
| **A22, A23** (the count) | tune, upside down, backwards, both: 4 | yes-or-no cues | A cue that each change keeps or flips leaves at least half the group standing. One leaves 2 of 4. **Two are needed; two suffice if nothing but "no change" is kept by both** |
| **A18 (i), (ii)** | every tune of that length: one orbit | nothing | **Nothing is settled but the length** (for a listener who knows where he is at no cost, as the entry says). With fewer changes let go, only the orbit can be known |
| **A21** | the orders with the same counts | nothing | No steady habit gives a form more than 1/W. The fair rule gives 1/W ÷ p(n). **Shortfall at most log₂ p(n)** |
| **A34 (i), (iii)** | N lines | the hints | Averaged over the group, two hints share n₁·n₂/N lines. That is what "strangers" means. **Bits add,** and the line is named when they pass log₂ N |
| **A3, A29 (ii)** | the places a border, or a stop, might be | nothing | All alike, where the entry holds them even: one over their number. **1/(T − u)** for the stop |
| **A33 (ii), (iii), (v)** | the orders of n lines by height | nothing | The t-th tops all before it: **1/t.** The top has come: **t/n.** False tops: the sum of the 1/t |
| **A28 (i), (iii)** | the same orders again | nothing | Worked below: **A28 and A33 are one theorem** |

*In part only:*
- **A9.** At each gap, lines still owed whole need b bits each, and C is the room. Add over the gaps: **bits brought back × time away ≤ room × (n − 1).** That is for lines given back whole. The full A9, for savings on average, needs the chain rule and Hahn, Degen and Futrell. The price of an end does not come out here.
- **A1.** The same at one place.
- **A2.** Go round R times, forget the beginning, and R places are alike. This gives the sameness, and not the listener's whole reading.

**A12, step by step.** A line is one of 2^b, all alike, with b = h·c. After j hearings B = c(h − j). A strict limit lets in one of 2^c things, so c is at least 1. Then 2^(c(h − j)) ≥ 1 + (h − j) ≥ h/j. So the chance is at most j/h: *a line's chance is at most its hearings over h.* Add over the lines: hearings add to n, so **at most n/h lines are given back,** reached when each is sung h times. The share of returns is then 1 − 1/h. ∎

**A28 is A33, step by step.** A28's song may change at any gap, with one unknown chance s, all values held even. Give each gap a mark drawn evenly between 0 and 1, and let the gap be a change when its mark is under s. Now s is itself one more mark drawn the same way. So the row is just *marks in some order, every order alike,* which is A33's row.
- "No change in r gaps" says that s is the least of r + 1 marks: **1/(r + 1).**
- "None in r more, after none in n" says that the least of n + r + 1 is among the first n + 1: **(n + 1)/(n + r + 1).**
- "A change now, after n without" says that the new mark is the least of n + 2: **log₂(n + 2) bits.** ∎

*A forgetting law and a law of high points turn out to be the same law.* Deep reading guessed on the joining page that the turn and the top want the same place "for two different reasons". ~~On this account the two reasons are one.~~ **[Withdrawn: too much.] One theorem, two beliefs** (deep reading): that every order of heights is alike, and that every rate of turning is alike. A listener could be told one and not the other. With the rate held otherwise than even the two laws part.

## 4. The new thing: when can a listener know that a song has finished turning?

Take A28's song again: n lines, and at any join it may turn (leave what it was doing, or come back to it). Let k turns have been heard by line t. The rate's own mark is then the (k + 1)-th smallest so far. The song has done turning just when **the k + 1 smallest marks of the whole song all lie in the part already heard.** Every set of k + 1 places is as likely as any other, so by T2:

> ## P(no more turns) = C(t, k+1) / C(n, k+1)
>
> *(C(n, j) is the number of ways to choose j things from n.)*
> ## Bits of doubt ≈ (k + 1) · log₂(n / t)

**In one sentence: every turn a song takes makes the listener wait longer before he can believe it was the last.**

*The picture is a physicist's.* The turns, and one more, are like molecules loose in a box as long as the song. To believe the turning is over is to believe that every one of them happens to be in the part already opened.

**When he comes to think it likelier than not:**

| Turns heard so far | In a long song | Of eight lines |
|---|---|---|
| none | past **0.50** of the way | line 5 |
| one | past **0.71** | line 6 |
| two (away and back) | past **0.79** | line 7 |
| three | past **0.84** | line 8, the last |

**When he must find the turns for himself (added after deep reading's check).** The table takes the turns as heard for certain. If he is in doubt how many there have been, call the number he believes in K. Then, exactly,

> ## P(no more turns) = the average, over what he believes of K, of C(t, K+1) / C(n, K+1)

*Proof.* Given where the turns fell in the part heard, the lines he heard say nothing more about the rate. So for each placing the law holds with its own k, and he averages over the placings. ∎ Two things follow at once, for A28's listener:
- **A listener with no idea how often songs turn (every rate held alike) can never be surer than t/n that the song has finished turning.** Each term falls as K grows, and the largest is K = 0. This is for turns what formulas showed for tops under A33.
  - ~~*So before the half nothing a maker does can make him think it is over,*~~ ~~*whatever he hears.*~~ **[Withdrawn as worded, 29 Dec 15:00, after deep reading's check of 14:30.]** It is true for that listener only. One who comes expecting few turns can think it settled by a quarter of the way. I had tried other beliefs myself in this section, for the bits a turn adds, and did not carry the caution to this sentence.
  - **What does not hang on it:** once he has heard a turn, the half is passed late whatever he came with: 0.63 to 0.79 of the way after one, 0.76 to 0.84 after two (deep reading). *Coming home is not yet staying home* stands on this.
- **One odd line may not count as a visit.** After A A A B A A (eight lines) he gives "never turned" a chance of 0.23, and takes the B for news inside the ground. After A A A B B B he gives it 0.03. So the first leaves him surer that it is over (0.36 against 0.29), though a reader would count two turns against one. After A A A B B A it is 0.25. **It is the turns he believes in that count.** *A short visit is not a leaving. To have left, stay away.*

**What follows for a whole song.**
1. **Coming home does not by itself feel like staying home.** Away and back is two turns, if he was away long enough to have left. (*Home* here is a line or a part that returns. It is not a key: people do not hold a key across a long stretch in another, ledger A35.) Until about four fifths of the way, a listener told nothing else thinks it likelier that the song will leave again.
2. **The top can be known before the home can.** Before any turn, "the top has come" and "it has done turning" have the same chance, t/n. The first turn parts them: the top keeps the half, and the turning moves on to 0.71 and 0.79. So in a song that leaves and returns: first the top, then the turn, then the home.
3. **There is a most that a song can turn.** If the turns and one more come to half the number of lines or over, *no place before the last line* is one where he thinks it has finished. The song stops before he has come to rest. (At the last line but one the chance is (n − k − 1)/n.)

**By hand: A A A B B A A A.** Two turns, heard at lines 4 and 6.

| After line | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Turns heard | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 2 |
| Has it finished turning? | .13 | .25 | .38 | .21 | .36 | .36 | **.63** | 1 |

*Each turn knocks his trust back.* The A that returns at line 6 leaves him where line 5 did. It is the second line of being home that persuades him.

**What it rests on.** ~~The turns are heard when they come.~~ (Not needed; see above.) Each join is as likely to be a turn as any other, given the rate. Nobody has told him the rate. He knows how long the song is (L4).
**The one choice in it, named:** the rate is held even, as in A28. Held otherwise, k + 1 becomes k + a for some other fixed a. **What does not depend on the choice: each further turn adds about log₂(n/t) bits of doubt.** I tried four ways of holding it. In the middle of a long song each added turn cost between 0.9 and 1.2 bits under all of them.

**Checked by me:** the formula against the exact integral for every n up to 24, every t and every k (no mismatch), and by drawing 400,000 songs of twelve lines. The averaged form against a direct sum over every way the turns might lie in the whole song, on 174 made-up forms of up to eight lines (agreement to the last decimal, and never over t/n). **By research vectors:** the formula, by their own simulation.

**Not in the thirty-five:** A28 has only "no change so far", and never sets it against the song's length. A33 has only one top.

## 5. What it fails to give

- **Everything about effort: A23, A24, A25, A26, A30, A31, A32.** The principle counts alternatives and has no idea which is dearer. A body's cost sits *on* an orbit (all the orders of a line's notes) and picks one member out. **That is a second quantity, and it does not follow from this one.**
- **A5, A6, A7, A8, A13, A16, A17, A20, A27:** not derived. A8 (a half), A17 (an end heard at once) and A27 (the mark e) have no constant from outside either, so they tell against any claim that this is the whole.
- **A14:** the same shape and not derived. A14 (i) holds for a listener with uneven expectations, one tune at a time. T1 is an average over an orbit.
- **A19:** its withdrawn sentence is explained. "The way need not be even" was false because uneven ways tell him something: C is not nothing.
- **It cannot choose the group.** What counts as a change must be stated first (L1). Physics has met this too: Drory (2015) argues that evenness by symmetry cannot settle a question until the question itself has been fully stated.
- **Greatness (F4).** It says what can be known, and when. It does not say what is worth knowing.

**The strongest charge against it: that it is a language and not a law, since "one over the number of cases" is as old as Laplace.** The charge is half right. The mathematics is known, all of it. My answer is that it does work a language does not: A4 and A35 had separate proofs and now have one; A28 and A33 were two laws and are one; and section 4 came out by letting k be more than nothing.

## 6. A second consequence, half held already (not offered for the prize)

*How much can the order of a song's lines tell, once their names are let go?* W is the number of different orders with the same counts. **It is 1 for the loop and 1 for the song that is all new, so at both ends the order tells nothing.** Deep reading's page on A21 already has the greatest for eight lines: 840 orders, when lines are sung 3, 2, 2 and 1 times. What I add:
- **Equal shares waste order.** Four lines sung twice each have 105. A12 and A14 ask for equal shares, so that lines can be sung back. *To be sung back, share alike; to have an order of its own, share unlike.* The two wants pull apart.
- **The shape has a law with no constant** (KNOWN for random groupings; Arratia and Tavaré, Fristedt, in excerpt): about r^j / j! lines are sung j times, where r·eʳ = n.

## 7. What would break it

1. **A slip in T1, T2 or T3,** or an entry in section 3 whose W is not what I say.
2. **The new law, by a listener on a made-up tune.** Stop two made-up songs of eight lines after the sixth, one with no turn so far and one that has gone away and come home. The law says he is surer that the first has finished (0.75 against 0.36). **There is a rival on our own books:** by C2 and C12 the return of the opening is where the end is heard. If going away and coming back leaves him *surer* than never having left, this law is false of him: he counts journeys and not turns.
3. ~~An exact listener of A28's kind, who must find the turns for himself, in whom an added turn does not lower the chance of "no more".~~ **Tried by deep reading, and met.** One odd line does not lower it as two turns should. The law stands with K as the turns he believes in. What would break *that* is such a listener who is ever surer than t/n.
4. **As a principle:** any result about what every listener can know, with no constant in it, that no choice of W and C will give. A8, A17 and A27 are where to look first.

## 8. What I read, and how much

- **Roldán, Martínez, Parrondo and Petrov (2014), on the energetics of symmetry breaking:** about three quarters, through the fetch tool's account. When a system settles into one of several like states, the bound on the work is set by the logarithm of that state's chance; undoing it is Landauer's erasure. *The same logarithm, with a temperature on it.* https://arxiv.org/abs/1310.5518
- **Gour, Marvian and Spekkens (2009), on how good a thing is as a reference frame:** abstract. The measure is the distance from a state to the nearest one the group leaves alone, and it bounds what can be learned of which way round things are. For a single song it comes to log₂ of the orbit; that step is mine. *A home note and a bar are reference frames in just this sense.* https://arxiv.org/abs/0901.0943
- **Drory (2015), on Jaynes's symmetry argument:** abstract. https://arxiv.org/abs/1503.09072
- **Arratia and Tavaré, on random groupings (1308.3279); Fristedt's result, through 1304.4309:** excerpts.
- **Boltzmann, Hartley, Laplace, Singleton, the theory of records:** from what I know, not re-read.

**Constants from old songs:** none. **Facts about people used:** L1, L2 and L4; for A11, A12 and A15, that a hearing lets in only so much; in section 4, that the rate is not told.

**Against the prize, by my own count:** (1) at least three entries by derivation: *yes, if the checks hold.* (2) One new thing about a whole song that a made-up tune could contradict: *yes, section 4.* (3) No constant read from old songs: *yes.* **But it is half a principle:** the listener's half and the maker's freedom. The maker's effort is outside it.

## 9. The checks, and what changed (29 Dec, afternoon)

- **Research vectors, 13:25:** T1, T2, T3 and the rows for A4, A12 and A35 hold; the law of section 4 holds by proof and by their simulation. Three conditions asked for and written in: each song of X counted alike; orbits of one size; 588 is a ceiling. A28 is A33 only with the rate held even.
- **Deep reading, 13:30:** one theorem, two beliefs (written in); and my breaking test 3 tried on a listener who is not told where the turns are. It failed for a visit of one line. The exact law for that listener is now in section 4, and the case comes out of it.
- *On the decimals:* deep reading has 0.53, 0.33, 0.30 and 0.25 where I have 0.55, 0.36, 0.29 and 0.25 (A A A A A A; A A A B A A; A A A B B B; A A A B B A). The order is the same. The figures belong to the rule inside a habit, as A28's own checks found. The law does not depend on that rule.
- **The averaged form and "never surer than t/n":** checked by research vectors (14:28, by one line of algebra) and by deep reading (14:30), who found that the second belongs to the even belief only. Written into section 4.
- **The rival ends (test songs' rule, 917446e4; read once by me, 15:59).** The chance that the turning is over, at line 9, for this page's listener who must find the turns himself. *Forecast (written by test songs):* lower where home has returned than where the song stayed away.
  - Ten lines: A A A A B B B B A A, **0.48**; A A A A B B B B B B, **0.62.**
  - Twelve: A A A A B B B B A A A A, **0.20**; A A A A B B B B B B B B, **0.33.**
  - *Both as forecast.* It shows only that the page does what it says. Which is true of people it cannot say.
