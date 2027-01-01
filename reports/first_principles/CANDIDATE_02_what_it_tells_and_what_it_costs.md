# CANDIDATE 2: what it tells and what it costs

*Dated trail: first posted 29 Dec 2026, 15:00 ET; last mended before this line, 29 Dec 2026, 16:59 ET. Each mend is in git.*

First principles window, 29 Dec 2026. **The join of ledger A37 (first principles) and A36 (formulas). Checked by research vectors (15:32: M, L and the first table of section 5 hold) and by deep reading (15:31), who overturned one claim, "like must be kept with like". Amended 15:59; the amended law of section 5 checked by research vectors (16:03), and the maker's and listener's halves by formulas (16:37).** Half of this is formulas' work: the cost E, the rate θ and the use of Z are theirs, and so are the cautions of 14:46 that shape section 2. Research vectors saw the join on its own (13:57).

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* one curve ties what a maker spends to what a listener must take in, and says when a song has parts.

**Engine checked:** ledger A36 and A37 with every check on them; formulas' page and both its scripts; A12, A25, A28, A33. In the engine, 27.11 holds a contrast between verse and chorus, *in register, by a rule read from songs* (the chorus a semitone or more above the verse). It gives no cause and no least contrast in effort. Searched on four branches for phase, saddle, minimax, two rates: not held.

Made-up examples only. No song opened.

---

## 1. The principle

> ## B = S(e) − C
> ## S(e) = the least, over θ, of [ θ·e + log₂ Z(θ) ]

| Symbol | In plain words |
|---|---|
| **e** | What the song's lines cost the singer, on average |
| **S(e)** | How much a line can tell, in bits, at that cost |
| **θ** | The rate of exchange: bits of news for each unit of effort. It is the slope of S |
| **Z(θ)** | How many other lines this might have been, the dear ones counted for less. The sum of ½^(θ·E) over them |
| **C, B** | As in A37: what has reached the listener, and what he still lacks |

**In one sentence: a song can tell only as much as its effort pays for, and that is also the least a listener must take in.**

*It is Boltzmann's formula again, with the energy let in.* In A37, S was the log of all the songs it might have been. Here it is the log of the songs it might have been *at that cost.*

## 2. What is proved, and for whom

**M (the maker).** However he chooses his lines, by any habit at all, if they cost e on average, then **his freedom is at most S(e)** bits a line.
*Proof.* For any θ, θ·e + log₂ Z(θ) less his freedom is the divergence of his habit from ½^(θ·E)/Z(θ). That is never below nothing. ∎ He reaches it only with formulas' law.

**L (the listener).** One who holds a single rate for the whole song pays, for k lines of mean cost e, **exactly k·[θ·e + log₂ Z(θ)]. That is never less than k·S(e),** and equals it at the song's own rate.
*Proof.* A line's price is θ·E(x) + log₂ Z(θ). Add over the lines. ∎ *So the order of the lines does not matter to him, nor how the effort is shared out. Only its sum.*

**The two together.** *The most a maker can say at that effort is the least a listener can pay for it.* (Up to the middle of the scale only. Past it the maker's curve comes down and the listener's stays flat, so there he pays for more than the maker can say: formulas, 16:37.) This is the coupled pair the prize asked for: a maker who spends, a listener who is bounded, and one curve between them. (KNOWN: Topsøe 1979 and Grünwald and Dawid 2004 on maximum entropy as a game. Recalled, not read.)

**The bound on a chance** is formulas', and has no θ·e in it: averaged over lines at their own chances, a listener with C bits is right with chance at most ½^(log₂ Z(θ) − C). *The body helps him,* since Z is never more than W.

**The rate need not be told.** Learning it costs 2 to 3 bits in eight lines (S(e) for lines all of dear 1, 3 or 7 comes to 30.8, 57.6 and 75.7 bits; learned from the song, 33.5, 59.9 and 78.0). At the very ends of the scale it costs about 5.

## 3. The curve, for a made-up line

Six different notes on one breath. E is the count of *dear pairs* (the higher note sung later): 0 for the line that only falls, 15 for the line that only climbs.

| Mean effort e | 0 | 1 | 2 | 3 | 4 | 5 | 7½ |
|---|---|---|---|---|---|---|---|
| S(e), bits a line | **0** | 3.8 | 5.8 | 7.2 | 8.2 | 8.8 | **9.5** = log₂ 720 |

It rises steeply, then flattens. **The first bit of freedom is cheap and the last is dear.** Everything below comes from that bend. (Past the middle the maker's curve comes down again to nothing, since the line that only climbs is one line. A listener who takes the body to be a body never expects that, and his curve stays flat.)

## 4. What comes out

1. **A37 whole, with its fourteen entries.** Let effort count for nothing: θ = 0, Z = W, S = log₂ W. (A3, A4, A10, A11, A12, A15, A18, A21, A22, A28, A29, A33, A34, A35, with the conditions on that page.)
2. **A36 whole:** the cheapest order is the likeliest (A26 and A31, as what a listener expects); how dear and how rare are one number (what A32 (ii) said was missing).
3. **A12, widened.** Let each hearing let in c bits, strictly. A line needs (θ·E + log₂ Z)/c hearings. Add up: k lines of mean cost e need **k·S(e)/c** hearings. So

> **the share of returns a song needs = 1 − c / S(e).**

At S = log₂ W = h·c this is A12's 1 − 1/h. *In words: the more a song's lines cost, the more often they must come back to be sung back, up to the middle of the scale, and no more after it.* It is for a level song, and for a listener who takes in the same from every hearing. **That last is doubtful for an odd line; see section 7.**

## 5. The new thing: when contrast is heard as contrast

L said that for a listener with one rate, order is nothing. Now let him allow that the lines may be of two kinds, plain and dear, each with a rate of its own. Is it worth his while?

**What he gains.** Let m₁ lines cost e₁ on average and m₂ lines cost e₂, and e be the mean of all n. With one rate he pays n·S(e). With two he pays m₁·S(e₁) + m₂·S(e₂). S bends, so the second is less.
**What it costs him.** To say which line is which, and to learn a second rate.

> ## Contrast is heard, by this listener, when
> ## n·S(e) − m₁·S(e₁) − m₂·S(e₂)  >  the bits it takes to say which line is which

*(The right side is deep reading's mending, 15:31. I had "the price of the turn", which is one case of it.)*

**And the right side has a law of its own, by A37.** With m₂ dear lines among n there are C(n, m₂) layouts, so W = C(n, m₂).
- **(a) For every listener:** averaged over the layouts, to say which line is which takes at least **log₂ C(n, m₂)** bits. *Proof.* The mean of −log₂ of any chances over W cases is least when they are alike, and then it is log₂ W. ∎ In a long song that is h(share of dear lines) a line, and h is never over 1.
- **(b) It need never take much more, in any order.** A listener who spends one bit a line, "plain or dear?", can say any layout whatever.

So with **g = the gain for each line** = S(e) − the mean of the lines' own S:

> **g over 1 bit: contrast is heard wherever the dear lines are put.**
> **g under h: it pays only in an order he can hear, and no listener can hear them all.**

**In one sentence: a strong contrast can go anywhere; a mild one has to be put in an order.**

*What counts as an order belongs to the listener,* but by (a) not without limit: whoever finds some layouts cheap must find others dear.

*Oil and water, still.* What the physicist calls the entropy of mixing is just this h. Where the two kinds differ by more than the mixing is worth, they are two wherever they lie. Where they differ by less, they show only if something sets them in order: all of one and then all of the other, like oil on water, or by turns, like the two kinds in a grain of salt (deep reading's picture).

**And one number has two owners again.** The left side is also the freedom the *maker* gives up by not spreading his effort evenly (M, with S concave). **What contrast costs the maker in freedom is what it can save the listener.**

**Worked, on eight lines of six notes: four plain (dear 1) and four dearer.** Two listeners, both A28's. *He who hears turns* knows only that the song may move on. *He who hears turns and alternation* may also learn what follows what (A28 as amended; deep reading's build, which I have reproduced to the last place). Bits:

| The four dearer lines | g, a line | One rate | Hears turns: plain four, dear four | Hears both: plain four, dear four | by turns | in no order | One bit a line |
|---|---|---|---|---|---|---|---|
| dear 3 | 0.32 | **49.2** | 50.2 | 50.7 | 51.0 | 51.3 | 56.2 |
| dear 4 | 0.58 | 55.0 | **54.6** | 55.0 | 55.4 | 56.1 | 59.9 |
| dear 5 | 0.86 | 59.9 | **57.7** | 58.1 | 58.4 | 59.7 | 62.5 |
| dear 7 | 1.51 | 67.5 | **61.3** | 61.9 | 61.9 | 64.4 | 65.4 |
| dear 12 | 2.72 | 77.1 | **64.5** | 65.6 | 64.8 | 70.3 | 67.9 |

- *At dear 3* the contrast is worth nothing to him in any order. *At dear 5* it is worth something, but only in an order. *At dear 7 and 12* it is worth having anywhere.
- In a song of eight lines the learning of the second rate adds about 3 bits, so the mark for "anywhere" lies between g = 1.2 and g = 1.5. At 16, 32 and 64 lines the one-bit listener gains from dear 6 (g = 1.17) and not at dear 5 (g = 0.86), as the law says.
- *Which layout is the cheapest depends on what he can hear.* For him who hears turns only, all of one and then all of the other is the least of the 70 layouts at every contrast tried, and by turns the most or nearly. (Grok has since given a proof that it is the least for him: reports/grok/PROOF_GATHERED_CHEAPEST.md, branch grok-math, 16:10. I have not checked the proof.) For him who hears alternation too, by turns is the least of the 70 at dear 12, and among the four least at every contrast.

~~**Like must be kept with like.**~~ ~~*Contrast scattered line by line is not contrast.*~~ **[Withdrawn, after deep reading's check.]** True only of a listener who cannot hear alternation. By turns, plain and dear make one part that swings, as a call and its answer do.

**What follows for a whole song.**
1. **That a song has contrasting parts needs no custom to explain it.** A listener who knows that songs are sung by bodies does best to hear two kinds of line, if they cost the singer differently enough.
2. **Half a contrast is worse than none.** Lines a little dearer than the rest cost him a doubt and save him nothing.
3. **A middling contrast is the maker's to place.** It is there for the listener if it is set in an order, and lost if it is strewn.
4. **A strong one is free of order.** It may come anywhere, and he will know it.

**Tried for leaning on my choices.** Two beliefs about the rate beforehand: the threshold moves (from dear 4 to dear 5 over a ground of dear 1), and that there is one does not. Five, six and eight notes in a line: thresholds of 4, 4 and 5. Parts of two lines to twelve: it hardly moves.

**A lead, and not a claim.** "Which line is which" is itself a row of names, that is, a *form,* one storey up. So its price is A37's question asked of the song's plan and not of its lines. A return ("do that again") would come in there, as deep reading saw in Planton and others (2021). *The same law may hold at every storey, from the note to the line to the verse.* Not worked.

## 6. What it fails to give

- **Returns as returns.** Every line here is a stranger. A chorus that comes back *the same* is cheaper for that reason too (A37's side), and the two savings are not added up here. Nor do these listeners know that a third part may be the first one again, or hear two and two as an order.
- **Words, and endings** (A29, C2).
- **A5 to A8, A13, A16, A17, A20, A24, A25, A27, A30.** Not derived. The breath as a clock is not here: only effort is.
- **How the parts are heard when the effort is alike.** By L1, a part can also be known by its rhythm or its tune. The same argument would run with another cost in place of E; that is not shown.
- **Which part should be the dear one, or which first.** The prices are the same forwards and backwards, as A6 says they must be.
- **E for a real body.** The count of dear pairs is formulas' stand-in. The bend in S does not hang on it; every figure does.
- **Greatness (F4).** News is not worth, and cheap to follow is not good. A32's premise is still missing.

## 7. What would break it

1. **A slip in M, L, (a) or (b).** ~~Or a case where the gathered layout is not the cheapest at strong contrast.~~ (Deep reading found one.)
2. **People.** Eight made-up lines, all different, on the same six notes and in the same rhythm. *Forecast, written before anyone has tried it:* with four falling lines and then four climbing ones, a new part is heard at the join more than anywhere else; with the same lines one and one about, at no one place more than another; with a second four only a little dearer, nowhere. **If the slight contrast is heard as a new part as surely as the strong one, the threshold is false of people.** *Added with the amended law, also before any trial:* let the dear lines be strewn in no order, and ask which lines were the odd ones. With a strong contrast people should do about as well as when the same lines are in order. With a middling one they should do worse. **If order helps the strong contrast as much as the middling one, the amended law is false of people.**
3. **A rival from the study of memory, against section 4 (3).** In a list, the one odd thing is usually remembered *better* (von Restorff 1933; Hunt 1995). By price alone a climbing line needs more hearings in a plain song than in a wild one (a line of dear 12 costs 22.5 bits after five lines of dear 1, and 9.7 after five of dear 12). *If people sing the odd line back sooner, then a hearing lets in more of an odd thing than of a common one, and "k·S(e)/c hearings" holds only for a level song.* I think that is likely, and I do not rest the principle on it. Section 5 is about prices and does not use it.
4. **A listener who hears parts by what returns, and not by effort** (C2, C3). A song whose lines return in one place and whose effort changes in another would part the two.

## 8. Against the prize

| The test | My own count |
|---|---|
| At least three entries by derivation | *Yes:* A37's fourteen and A36's, and A12 widened. Most were derived on those two pages, and I do not count them twice |
| One new thing about a whole song that a made-up tune could contradict | *Yes:* section 5, a least contrast, and a second mark above which order no longer matters |
| No constant read from old songs | *Yes.* Two beliefs are choices (every rate of turning alike; every q = ½^θ alike). Both are named, and one was varied here |
| What it does not give (the maintainer, 14:05) | Section 6 |

**The strongest charge against it:** that it is ordinary statistics (when is it worth fitting two groups and not one?) under a singer's name. The mathematics is ordinary. What is ours is that the cost is a body's, that the listener needs to be told nothing but that, and that the parts of a song come out.

## 9. What I read, and how much
- **On Z, S and the bend between them** (the Legendre transform, and why no habit beats ½^(θE)/Z): excerpts of arXiv 0712.1002, 0806.1147 and 2604.17531. The proof in section 2 is the standard one.
- **On the odd item in a list:** excerpts (doi 10.3758/MC.37.2.175; *Distinctiveness and Memory,* its abstract). Hunt 1995 and von Restorff 1933 by name only.
- **Mallows 1957, Jaynes 1957, Topsøe 1979, Grünwald and Dawid 2004:** recalled, not read. Oil and water: common knowledge.

**Added 15:59:** Planton and others (2021), through deep reading's account (15:32). The entropy of mixing: from what I know.

**Facts about people used:** a song is sung by a body (A23, proposed to the writer and not yet given); L2 for C; that the song may have moved on (A28). **If the writer does not grant the body, section 1 falls back to A37 and section 5 goes.**
