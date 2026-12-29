# CANDIDATE 2: what it tells and what it costs

First principles window, 29 Dec 2026. **The join of ledger A37 (first principles) and A36 (formulas). Waits for a check.** Half of this is formulas' work: the cost E, the rate θ and the use of Z are theirs, and so are the cautions of 14:46 that shape section 2. Research vectors saw the join on its own (13:57).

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

**The two together.** *The most a maker can say at that effort is the least a listener can pay for it.* This is the coupled pair the prize asked for: a maker who spends, a listener who is bounded, and one curve between them. (KNOWN: Topsøe 1979 and Grünwald and Dawid 2004 on maximum entropy as a game. Recalled, not read.)

**The bound on a chance** is formulas', and has no θ·e in it: averaged over lines at their own chances, a listener with C bits is right with chance at most ½^(log₂ Z(θ) − C). *The body helps him,* since Z is never more than W.

**The rate need not be told.** Learning it costs 2 to 3 bits in eight lines (S(e) for lines all of dear 1, 3 or 7 comes to 30.8, 57.6 and 75.7 bits; learned from the song, 33.5, 59.9 and 78.0). At the very ends of the scale it costs about 5.

## 3. The curve, for a made-up line

Six different notes on one breath. E is the count of *dear pairs* (the higher note sung later): 0 for the line that only falls, 15 for the line that only climbs.

| Mean effort e | 0 | 1 | 2 | 3 | 4 | 5 | 7½ |
|---|---|---|---|---|---|---|---|
| S(e), bits a line | **0** | 3.9 | 5.8 | 7.2 | 8.2 | 8.8 | **9.5** = log₂ 720 |

It rises steeply, then flattens. **The first bit of freedom is cheap and the last is dear.** Everything below comes from that bend. (Past the middle the maker's curve comes down again to nothing, since the line that only climbs is one line. A listener who takes the body to be a body never expects that, and his curve stays flat.)

## 4. What comes out

1. **A37 whole, with its fourteen entries.** Let effort count for nothing: θ = 0, Z = W, S = log₂ W. (A3, A4, A10, A11, A12, A15, A18, A21, A22, A28, A29, A33, A34, A35, with the conditions on that page.)
2. **A36 whole:** the cheapest order is the likeliest (A26 and A31, as what a listener expects); how dear and how rare are one number (what A32 (ii) said was missing).
3. **A12, widened.** Let each hearing let in c bits, strictly. A line needs (θ·E + log₂ Z)/c hearings. Add up: k lines of mean cost e need **k·S(e)/c** hearings. So

> **the share of returns a song needs = 1 − c / S(e).**

At S = log₂ W = h·c this is A12's 1 − 1/h. *In words: the more a song's lines cost, the more often they must come back to be sung back, up to the middle of the scale, and no more after it.* It is for a level song, and for a listener who takes in the same from every hearing. **That last is doubtful for an odd line; see section 7.**

## 5. The new thing: when a song has parts

L said that for a listener with one rate, order is nothing. Now let him be A28's listener: *the song may have moved on.* He may hear a turn, and after it learn a new rate. Is it worth his while?

**What he gains.** Let m₁ lines cost e₁ on average and m₂ lines cost e₂, and e be the mean of all n. With one rate he pays n·S(e). With two he pays m₁·S(e₁) + m₂·S(e₂). S bends, so the second is less.
**What it costs him.** To say where the turn is, and to learn a second rate.

> ## A song has two parts, for this listener, when
> ## n·S(e) − m₁·S(e₁) − m₂·S(e₂)  >  the price of the turn

**In one sentence: a new part is heard only when it differs enough in effort to pay for the turn.**

*This is how oil parts from water.* Each part gains by being all of one kind, and pays for the surface between them. A small difference stays mixed. A large one separates. And it separates into as few pieces as it can, because every surface costs.

**And one number has two owners again.** The left side is also the freedom the *maker* gives up by not spreading his effort evenly (M, with S concave). **What contrast costs the maker in freedom is what it saves the listener.**

**Worked, on eight lines of six notes: four plain (dear 1) and four dearer.** *Bits, summed over every way the turns might lie. The price of the turn is not put in by hand; it comes out.*

| The four dearer lines | One rate | He may hear turns, plain four then dear four | Saved | Chance he hears a turn at the join |
|---|---|---|---|---|
| dear 3 | **49.2** | 50.2 | −1.0 | 0.38 |
| dear 4 | 55.0 | **54.6** | 0.4 | 0.61 |
| dear 5 | 59.9 | **57.7** | 2.2 | |
| dear 7 | 67.5 | **61.3** | 6.2 | 0.91 |
| dear 12 | 77.1 | **64.5** | 12.6 | **0.97** |

*Below a certain contrast there is one part. Above it there are two.*

**Like must be kept with like.** The same eight lines (dear 1 and dear 12) in all 70 layouts:

| Layout | Bits |
|---|---|
| plain four, dear four (either first) | **64.5**, the least of the 70 |
| two and two and two and two | 69.0 |
| one and one, all through | **71.7**, the most of the 70 |

The first is the least of the 70 at every contrast I tried (seven of them), and under both beliefs about the rate that I tried. The last is the most, or within a few hundredths of a bit of it, at all seven. *This is a count and not a proof.* With one, two or three dear lines of the eight, the cheapest place for them is together at an end. In the last he hears a turn at every join (0.94 or more), and so no part at all.

**What follows for a whole song.**
1. **Verse and chorus need no custom to explain that they are two things.** A listener who knows that songs are sung by bodies, and that a song may move on, does best to hear two, if they cost the singer differently enough.
2. **Contrast scattered line by line is not contrast.** It is the same lines at the greatest price.
3. **Half a contrast is worse than none.** A second part a little dearer than the first costs him a doubt and saves him nothing.

**Tried for leaning on my choices.**
- *What he believes of the rate beforehand:* two beliefs. The threshold moves (from dear 4 to dear 5, for parts of four lines over a ground of dear 1; further over a dearer ground). That there is one does not.
- *How long the parts are:* from two lines to twelve it hardly moves. In principle long parts can differ by less, since the gain grows with length and the price of a turn only with its logarithm. At the length of a song that is not worth saying to a writer.
- *How many notes in a line:* five, six and eight notes: thresholds of 4, 4 and 5 for parts of four lines.

## 6. What it fails to give

- **Returns as returns.** Every line here is a stranger. A chorus that comes back *the same* is cheaper for that reason too (A37's side), and the two savings are not added up here. Nor does this listener know that a third part may be the first one again.
- **Words, and endings** (A29, C2).
- **A5 to A8, A13, A16, A17, A20, A24, A25, A27, A30.** Not derived. The breath as a clock is not here: only effort is.
- **How the parts are heard when the effort is alike.** By L1, a part can also be known by its rhythm or its tune. The same argument would run with another cost in place of E; that is not shown.
- **Which part should be the dear one, or which first.** The prices are the same forwards and backwards, as A6 says they must be.
- **E for a real body.** The count of dear pairs is formulas' stand-in. The bend in S does not hang on it; every figure does.
- **Greatness (F4).** News is not worth, and cheap to follow is not good. A32's premise is still missing.

## 7. What would break it

1. **A slip in M or L,** or a case where the gathered layout is not the cheapest at strong contrast.
2. **People.** Eight made-up lines, all different, on the same six notes and in the same rhythm. *Forecast, written before anyone has tried it:* with four falling lines and then four climbing ones, a new part is heard at the join more than anywhere else; with the same lines one and one about, at no one place more than another; with a second four only a little dearer, nowhere. **If the slight contrast is heard as a new part as surely as the strong one, the threshold is false of people.** If they place the join as well in the scattered song, "like with like" is.
3. **A rival from the study of memory, against section 4 (3).** In a list, the one odd thing is usually remembered *better* (von Restorff 1933; Hunt 1995). By price alone a climbing line needs more hearings in a plain song than in a wild one (a line of dear 12 costs 22.5 bits after five lines of dear 1, and 9.7 after five of dear 12). *If people sing the odd line back sooner, then a hearing lets in more of an odd thing than of a common one, and "k·S(e)/c hearings" holds only for a level song.* I think that is likely, and I do not rest the principle on it. Section 5 is about prices and does not use it.
4. **A listener who hears parts by what returns, and not by effort** (C2, C3). A song whose lines return in one place and whose effort changes in another would part the two.

## 8. Against the prize

| The test | My own count |
|---|---|
| At least three entries by derivation | *Yes:* A37's fourteen and A36's, and A12 widened. Most were derived on those two pages, and I do not count them twice |
| One new thing about a whole song that a made-up tune could contradict | *Yes:* section 5, a least contrast for two parts, and like kept with like |
| No constant read from old songs | *Yes.* Two beliefs are choices (every rate of turning alike; every q = ½^θ alike). Both are named, and one was varied here |
| What it does not give (the maintainer, 14:05) | Section 6 |

**The strongest charge against it:** that it is ordinary statistics (when is it worth fitting two groups and not one?) under a singer's name. The mathematics is ordinary. What is ours is that the cost is a body's, that the listener needs to be told nothing but that, and that the parts of a song come out.

## 9. What I read, and how much
- **On Z, S and the bend between them** (the Legendre transform, and why no habit beats ½^(θE)/Z): excerpts of arXiv 0712.1002, 0806.1147 and 2604.17531. The proof in section 2 is the standard one.
- **On the odd item in a list:** excerpts (doi 10.3758/MC.37.2.175; *Distinctiveness and Memory,* its abstract). Hunt 1995 and von Restorff 1933 by name only.
- **Mallows 1957, Jaynes 1957, Topsøe 1979, Grünwald and Dawid 2004:** recalled, not read. Oil and water: common knowledge.

**Facts about people used:** a song is sung by a body (A23, proposed to the writer and not yet given); L2 for C; that the song may have moved on (A28). **If the writer does not grant the body, section 1 falls back to A37 and section 5 goes.**
