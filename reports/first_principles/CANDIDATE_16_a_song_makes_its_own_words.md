# CANDIDATE 16: a song makes its own words

> **Read A52_A54_AS_THEY_STAND.md first** (31 Dec). *It takes the place of this page wherever the two differ.*

First principles window, 30 Dec 19:30 ET, 2026. **Checked** by research vectors (19:39) and, in people, by deep reading (20:03); **mended 20:30.** Opened after A53 was checked by research vectors (twice) and deep reading, and mended.

> **Read it so.** *Two numbers must be kept apart* (research vectors).
> - **What the song has taught, after k keepings,** is log₂ C(2k − 1, k): 0, 1.6, 3.3, 5.1. *It is a count, and needs no learner:* **the logarithm of the number of other ways in which the same quotations could have been dealt out among the same lines.** (With four of each, 35 ways.) *That is A37's "what else it might have been", one storey up.*
> - **How surely the sign points, at the k-th use,** is log₂(2k − 1): 0, 1.6, 2.3, 2.8. He bets 2k − 1 to 1 that the word will be kept.
> - *All of it is for a hearer who weighs every hearing alike* (deep reading and research vectors under A6, 31 Dec). The count of deals needs no hearer at all.
> - **And in people** (deep reading): a plain habit is caught at once; the contrary of a natural one as well, *where custom is silent.* **Against a loud custom, hardly at all:** "a strong one by the seventh" is struck. *And a usage with an IF in it is what grown people were slowest to learn, on the second day and not the first.* **So a song's own words may belong to the song that is known.** Candidate 17 goes on from there.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* A53 needed a fact about singers that is on no list. This page takes the fact out and lets the song itself supply it. What is left is notes, and a hearer who learns.

**Engine checked:** ledger A6, A29, A43 (the dictionary, frozen), A47, A52, A53 with its floor and ceiling, C11, C13, section E; research vectors' EQUATIONS, sections 2 to 2i, for how the predictive measures died.

**Read for this page** *(the maintainer, 19:12; both at length through a reader, not line by line):* Still, Sivak, Bell and Crooks 2012, "Thermodynamics of prediction"; Lin and Tegmark 2016, on why ties die away fast along a chain and slowly in a tree. *What I took from each is said where it is used.*

Made-up songs only. No song opened.

---

## 1. Where it comes from

Deep reading found today what a quotation is worth: log₂(r/s), where r is how often an *unfinished* line is followed by one that begins alike, and s how often a *finished* one is. **"The song itself sets s."**

*It sets r as well.* Then nothing at all need be brought in from outside. The singer who goes back to the beginning, my weakest supposition, **need not be supposed. He can be learned.**

## 2. The principle

Take any sign that a song might use (here: *the next line begins as this one did*) and anything that might call for it (here: *this line stopped short of home*).

> ## taught(song) = log₂ [ P(the song | the sign is tied to what came before) / P(the song | it is not) ]

for a hearer who leans neither way at the start and learns as he goes. Then

> ## the k-th time the song keeps its word, the sign points to its reason by log₂(2k − 1) bits: 0, 1.6, 2.3, 2.8, 3.2 …

> **In plain words: a sign means what the song has always used it for, and never used it otherwise. The first time it means nothing. The song has to teach it.**

*Proof.* The fair learner of C11 gives a thing that has happened m times in n the chance (m + ½)/(n + 1). At the k-th answer he has heard k − 1 open stops, each one quoted, so r = (k − ½)/k; and k − 1 finished stops, none quoted, so s = ½/k. The one over the other is 2k − 1. ∎ *With another even-handed start the numbers move (from an even spread it is log₂ k), and the first is nothing under all of them:* he who leans neither way cannot lean before he has heard.

## 3. Worked: songs of eight lines

| The song | taught, in bits |
|---|---|
| question, answer; question, answer; four times (every open line quoted, no finished one) | **5.1** |
| the same open lines, finished lines and quotations, **dealt out in another order** (all 35 deals) | **0.0** on average |
| one line eight times | 0 |
| no line ever begins as another did | −1.3 |
| every line begins alike | −1.3 |
| **the contrary custom:** finished lines quoted, open ones never | **5.1** |
| the first song, with one promise broken | 2.3 |

**The loop and the wander both come to nothing, and for one reason:** *what never varies cannot be a sign.* Every measure before this one had to be kept off the loop by something put in by hand.

## 4. What follows

**(i) The second verse is where a song *can* begin to speak its own language.** In the first it can only borrow. *(In people it may take longer: see the head of the page.)*

**(ii) Any sign will do.** The contrary custom teaches exactly as much. *A song may make up its own words.* Where hearers bring a custom with them, the song can still turn it: a mild one by the third use. ~~A strong one by the seventh.~~ *(Struck: print does not bear it out. A song should choose the signs that custom has left free.)*

**(iii) One broken promise undoes more than a kept one builds.** A pair adds about 1.8 bits. One break takes 2.8. **And that is what gives a break its force:** after k − 1 keepings it surprises by log₂(2k) bits, 1, 2, 2.6, 3. *A promise is worth breaking only when it has been kept long enough.*

**(iv) How high can a song's own grammar reach?** Lines are made into verses, and verses into a song. *Climb a storey and there are fewer of everything to learn from.* The most that a usage can teach, by how many units there are of that size:

| units | 2 | 4 | 8 | 16 |
|---|---|---|---|---|
| bits at most | **0** | 1.6 | 5.1 | 12.7 |

> **The small grammar can be the song's own. The large one must be borrowed.** *(Softened 31 Dec, 09:43: it is the most that one yes-or-no sign can teach a fair hearer from the units there are. So read: "the large one can hardly be taught by the song itself". That songs do borrow it is not shown here.)*

Four verses of four lines can teach up to 12.7 bits of how *lines* follow one another, 1.6 of how *verses* do, and nothing of how the two *halves* do. *So a song may be as new as it likes in how its lines answer, and had better be in a form people know in how its verses and refrains go round.* (Lin and Tegmark: in a chain, what two far places can tell of each other dies away fast. In a tree it dies slowly, for the tie goes up a storey and down again. *The ties that hold a whole song together run through its upper storeys, and that is just where the song cannot teach them.*)

**(v) What is held for nothing.** Still and her colleagues prove, of any machine that remembers, that the part of its memory which foretells nothing is work wasted. *Here:* to hold how the last line stopped is worth the trouble only if it tells how the next begins. **In a loop, and in a wander, the hearer holds it for nothing.** *(A likeness and not a derivation. Theirs is about heat.)*

## 5. What comes out of the ledger
- **A53.** Its answer, its ceiling log₂(r/s), and why it needs finished lines to begin otherwise. *Derived now with no singer supposed.* A53 becomes the case of a hearer who has been taught already, by this song or by others.
- **A52, the dropped note:** a promise broken.
- **A29 (iii) and C13,** the song teaches where it stops: the same learner, with the sign "it stops here".
- **Section E's loops,** and judging research's theorem of today that the dearest repeat wins: here it comes to nothing.
- **A43 and the dictionary.** *We froze it because signs brought from outside would be a small list, the same for every song.* **These are not brought from outside, and they are not the same for every song.**
- **A47, the clones.** *All the variety a strict judge leaves must come in through c.* Here c is the song's own usage. The next section counts what is left.

## 6. Does it write one song over and over?

It is the first thing we have had that does not, by a count *(at the level of one sign; when the lines themselves are the signs, the round wins: NOTE_why_the_repeat_always_wins, 31 Dec)*:

| lines | the most it can come to | ways of laying out open lines and quotations that reach it | the judge decides | the maker keeps |
|---|---|---|---|---|
| 4 | 1.6 bits | 12 of 64 | 2.4 bits | 3.6 |
| 6 | 3.3 | 40 of 1,024 | 4.7 | 5.3 |
| 8 | 5.1 | **140 of 16,384** | 6.9 | **7.1** |

*Even climbed to the top it decides about half.* It says that the sign must follow its reason. It does not say which lines are to be open, or which sign is to be used, and those are not in the table at all: they are more freedom still. **And no tune is named by it. It is still a gate and not a score.**

## 7. For the maker
1. *Choose a few signs, and use each for one thing only.*
2. *Keep each promise at least twice before you lean on it.*
3. *Break one, once, late, if you want a thing to be noticed. Not twice.*
4. *Make the small ways your own, and borrow the large form.*

## 8. What it says that is new, about a whole song (*forecasts, before any trial; no taste asked*)
Two made-up songs of eight lines, **with the same eight lines:** in one every open line, and only an open line, is followed by one that begins alike. In the other the lines are dealt so that quoting has nothing to do with it. Stop before the last line and offer two, one that keeps the usage and one that does not. *"Which comes next?"*
- **In the first song, better than chance. In the second, chance.**
- **Boldest: with the contrary usage** (finished lines quoted, open ones not) **people come to choose the contrary line,** after six or eight lines.
- In the first song asked after *two* lines: only what custom already gives.

**Forbidden:** no difference between the two songs. The contrary usage never learned.

## 9. What it fails to give
- **Which sign he is listening for.** If there are K things he might be watching, the song must first pay log₂ K bits to say which. *With 5.1 bits in eight lines, he can be watching for about thirty.* Custom, and the body, must tell him where to look. **This is the weakest place.**
- **The arrow.** A tie is a tie both ways, and the measure itself is the same from either end (A6). The direction is in the signs: a stop, and then a beginning.
- **Room.** He is given a perfect count of what has been kept.
- **Whether the promise was worth making.** As always.
- *Its near kin has been tried.* The predictive information of real melodies ranked nothing, and research vectors' own forms of it fell on 17 December: they paid for noise and could not tell backwards. **This one does not pay for noise,** since noise ties nothing to anything. *I do not ask that it be measured on songs.*

## 10. What would break it
A slip in the count. The trials of section 8. Listeners who learn no usage in the course of one song. *And the strongest charge:* that everything here is known, as the statistics of whether two things go together. **It is.** *What is offered:* that this is where a tune gets a meaning when nothing outside gives it one; the first time nothing, the second verse, the broken promise; and the storey at which a song must begin to borrow.

**Against the prize, by my own count:** (1) three results of the ledger on the page: A53's ceiling, the loop's nothing, the learned stop. (2) New things of a whole song that made-up songs could contradict: section 8. (3) No constant from old songs, and none from people but the even-handed start. *Judging research should say whether (1) is truly three.*

**Constants from old songs:** none. **Facts about people used:** that they learn as they listen, which C11 and C13 have used already.
