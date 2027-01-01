# CANDIDATE 18: who sings it

> **Counted on kept scores, 1 January 2027, 14:37 (test songs; 60 songs that all sing, 60 that one sings; public domain or CC0): no difference shown.** In the joined songs the returning line is a little the plainer, in the solo songs a little the dearer, as this page leans; and it may be chance. *The stake is not struck, and nothing is won by that: a null was never against me, and it is not for me either.* (Entered 15:15.)

First principles, 31 Dec 2026, 19:55 ET. The maintainer's order of 19:25: *what being joined in (L6) does to a line.* **Unchecked. No number in the ledger until it is.** Made-up lines only; no song opened. Three forecasts committed at cde3c49 before the run; all held.

> **Mended 1 January, 03:00, after judging research's hostile reading (HOSTILE_A56.md; its counts come out the same in mine). It is right, and half of this page goes.**
>
> **The formula leaves out that a hearer takes in only so much, c bits, at one hearing (A11).** So a line sung r times can tell him r · c at the most, and what is beyond that is paid for and wasted. Put in:
>
> > # what a line costs at its best  =  the LESSER of two:  its price, S′(e) = θ · n · r / M,  and  what can be taken in, S(e) = r · c
> > **In plain words: a line may be as dear as those who sing it can afford, and as full as those who hear it can take in, whichever is less.**
>
> - **Struck: "a line may be as dear as it is seldom sung", and "one who sings to many may spend freely".** Where the second limit is the lower, and A11 says that it is, *the line sung oftener is the fuller one, and the line sung once must be plain too.*
> - **Stands, whatever c is (PROVED: the lesser of two cannot rise when one of them falls): for the same number of singings, more voices never make a line dearer.** *They may make no difference at all.* 752 settings, no exception; in 84 the difference is nothing.
> - **So the forecast of RULE_who_sings keeps its sign and may lose its size:** the gap between verse and refrain is never smaller in a joined song than in a solo one. **A gap that is larger in SOLO songs is against me. No difference is not.** *That makes it a weaker forecast than it was.*
> - What it says of hearings, and of being seen coming, does not use the formula and is untouched.
> - *At its free end "dear" meant "any order of notes at all", which is noise. Also right.* Counts: who_sings_with_a_roof.py, four forecasts first, all held.

> **Mended 20:58, after arrow of time's check (19:58; CHECK_who_sings_and_what_is_leaned_on.md). The sum stands. All taken:**
> 1. **A line brought back is paid for again, and tells its news once.** So n is wrong, and the formula is
>
> > # S′(e) = θ · σ / M,    σ = every voice that sings the line, at every singing, added up
> > **In plain words: a line may be as dear as it is seldom sung, counting every voice every time.**
>
> *Both many voices and many returns make a line plain.*
> 2. **So "new (i)" below is struck.** The line that comes back is plainer in a song for one voice too. *What still parts my reason from deep reading's is the size:* before many hearers a solo refrain should be hardly plainer than its verse (6.4 dear pairs against 7.1, for twenty), and a joined one much plainer (0.3). Test songs has a rule for it, RULE_who_sings. **I take the mend, and stake the gap.**
> 3. Those who sing a line get no news from it. By A50 they get (n − 1) · S of belonging, and the two make (M − 1) · S whatever n is. *So M − 1 for M, at the price of adding two kinds of bits at par.*
> 6. *(1 Jan 00:57, deep reading:)* **that a line for all is NARROWER follows from bodies alone,** with no price of effort: it must lie where every one of them can sing, (the lowest of their tops) − (the highest of their bottoms), and one more singer can never widen that. *It is the second row of the table, said exactly.* **So a narrow refrain is no evidence for the formula. Smaller steps, or fewer rises, would be.**
> 4. **"Spend freely" has a roof:** however dear a line sung once, each hearer takes in only so much of it at a hearing (A11).
> 5. The short formula for how often it must be heard is about one hearing low. Read: [ln(n · m) + 0.58] / ln(1/a) + ½, as the script has it.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* codes, learning progress and I each get a true song shape as soon as somebody says which line is the dear one. This asks whether L6 says it.

> **Said first:** I had read deep reading's page of 19:27 before I wrote this. It says that the line that lasts and comes back is the *plain* one. **So that sign is no forecast of mine.** What is not in that page is marked *new*.

---

## The principle
L6's own example is "a congregation; a chorus joined in". So some lines are sung by one and heard by all, and some are sung by all. Let **M** be how many are there and **n** how many of them sing line x.

> # effort spent on a line:   S′(e) = θ · n / M
> **In plain words: one who sings to many may spend freely, for all of them get what he alone pays for. When all sing, each pays for himself.**
> *e: what the line costs the body. S(e): what it tells (A38). θ: the price of effort. All three are what we had; only n/M is added.*

*Where it comes from.* The whole company gets M · S(e) from a line, and pays θ · e for each who sings it. The most is where one more bit of effort gives no more than it costs. ∎

## What follows from n alone
| | sung by all | sung by one |
|---|---|---|
| **how dear it may be** | plain | **dear.** With many hearers, as free as if effort cost nothing |
| *and by another road* | no dearer than the **least** able can manage | as dear as the **best** of them can |
| **how often it must be heard first** | about **log(n · m) / log(1/a)** times, for all n to have all its m pieces | **not at all:** he knows it already |
| **how surely it must be foretold** | all must know at once that it is coming | it may come as a surprise |

*(a: the share each misses at a hearing, A16. Dear pairs on the average, a line of six, price 1, twenty people: 2.3 against 7.1. The times heard are right to within a fifth of a hearing, for companies of 1 to 1,000. By the second road: PROVED, for any spread of abilities.)*

**So one thing nobody writes on the page, how many sing it, makes three things go together: plain, brought back, and seen coming. And their contraries go together too: dear, sung once, and free.**

- **It answers the hole, as far as it goes.** *The line that needs its hearings is the line that is to be sung by all.* The line that matters for what it says is the other one.
- **It puts news and pattern in different places.** Where one sings there may be news. Where all sing there must be pattern. *A song with both is neither a loop nor noise, and nobody had to set the share.* **But nothing here says that a song must have both,** and that is the hole in it.
- **It has an arrow, if we know who sings:** a line is sung by one before it is sung by all. *The plainest way is at once: he sings it, they sing it. That is "each line twice running" with no need that a first return be a gain* (which is THIN).

## What it gives back
1. **Why "bolder lines sung more often" died on real songs (A11), and why the bench found plainer lines coming back (A16).** Our own advice, *bring back the line that is most your own,* is right for a line carried by one and wrong for a line to be sung by all.
2. **A50's door and house:** what returns, a stranger can join; what does not, only those who know it.
3. **The leader who sings each line first** (candidate 8, on lining out).

*All three were known here beforehand. That is two and a half derivations and not three.*

## New, and a made-up song could contradict it
1. ~~**In a song for one voice alone, the line that comes back is no plainer than the rest.**~~ *(Struck, see the head.)* *Deep reading's reason (few places, the cheapest line first) says that it is plainer there as well. So the two can be told apart.* It can be read on songs by another window, songs with a joined chorus against songs sung by one throughout. **Forbidden: as plain in both.**
2. **What leads into a line that all sing is always the same:** the same few notes before it, or the same place in the round. *What leads into a line that one sings need not be.* A trial with no taste asked: strangers told to come in when they can. In one made-up song the line before the chorus always ends alike; in the other it does not. All else is the same. **Forbidden: they come in as well in both.**
3. **The more they are, the oftener a line must be heard before all have it, but only as the logarithm:** ten times the company, the same few hearings more.

## Against it
1. **It says what a line must be like to do its work, and not that the song is good.** *A dull song passes:* a plain line, brought back, and seen coming. It is a wall.
2. **Who sings is not in the notes.** We guess it from the line's being plain, and then the reasoning goes in a ring. *The wall:* in all 505, A is plain and B dear, so A is for all and B for one, and none is parted.
3. **Verse and refrain is the commonest plan there is,** and I knew it.
4. **It is a sum,** so by my own law it cannot choose the form. *It chooses what each line is like once the form is given.*
5. The second row leans on the company waiting for its weakest. *If it goes on when a good share can sing, the limit no longer falls as the company grows* (counted). The best single singer's still rises.
6. In "all must know at once" I do not multiply the chances, for they have all heard the same song, and go wrong together (A45, mended).
7. **A song all sing from end to end** (a hymn) has n = M on every line. It should then be plain all through, and come back whole. *That is so, and I knew that as well.*

**Facts:** L5 and L6. Supposed besides: that one may sing while others listen (L6's example, and not its sentence), and that what each hearer gets may be added up over hearers.
