# IDEA: the mark left behind (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 14:44 ET; last changed 27 Dec 2026, 14:45 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. **Engine checked:** THE_ONE_STATE sections 1, 5 and 13 (the price of a line met before; need in place of count); test songs' DROPPING_RULE; formulas' IDEA_what_comes_back; my IDEA_the_wait_is_the_price and IDEA_what_no_listener_can_keep. Every dropping rule we hold is told to the listener. None is learned from the song. Made-up examples only.

## 1. The sources, and how much of each I read
Through the fetch tool's account, not by eye.
- **Megiddo and Modha, "ARC: a self-tuning, low overhead replacement cache"** (2003): the whole paper. A small store that also keeps the bare names of things it has thrown out. When a name comes up again it knows it threw out the wrong thing, and shifts its rule. With nothing set by hand it does about as well as a fixed rule tuned in advance to each job. The authors call this a finding and not a proof.
- **On approximate membership** (Carter and others 1978, as reported in later papers): search excerpts only. To tell "seen before" from "not seen", wrongly once in 1/ε times, takes at least log₂(1/ε) bits for each thing, **however large the thing is.**
- **Recognition without recall** in people: search excerpts only. People can know that they have met a thing and not be able to say more.
- The steps to a listener and to a song's plan are mine.

## 2. The idea in three plain sentences
When a listener lets a line go it can keep a mark, far too small to give the line back but enough to know it again. With the marks it can tell, at every return, how far back that return came from, even when the line itself is gone, and so it can learn from the song in hand how this song goes away and comes back. **So the rule for forgetting need not be told or borrowed: the song teaches it, by showing the listener where it was wrong to forget.**

## 3. The formulas
**The mark.** To know that a line has been met, mistaking a new one for an old one no more than once in 1/ε times, and to know which of M lines it was:

    at least  log₂( 1 / ε )  +  log₂ M   bits a line,  whatever the line's own size S

For 8 lines and one mistake in sixteen that is 4 + 3 = 7 bits, against 27 for a seven-note line.

**What is learned.** A return's **rank** k is the number of different lines heard since that line last came, counting itself (IDEA_the_wait_is_the_price). Marks kept in order give the rank of every return, known or strange. Let n lines have been heard and let c_k be how many of them were returns at rank k, with "new" counted as a rank of its own. Start from the wait's own price as one imagined line:

    chance that the next line is the one at rank k  =  ( c_k  +  1/(k H) ) / ( n + 1 )

These add to one. There is no constant beyond the one imagined line, which the page already uses for its signs.

**What to let go.** The line that will be wanted latest, as this song has shown it: if this song's returns come from rank K, the line at rank j is wanted after K − j more.

## 4. A made-up example, by hand
**(a) A song that goes round: A B C D, four times over. Room for three lines.** There are twelve returns.

| Listener | Returns known | Returns met as strangers |
|---|---|---|
| Keeps the last three lines heard | **0** | 12 |
| Keeps marks, and learns | **9** | 3 |
| The best any listener could do, even knowing the song | 9 | 3 |

- The first listener always throws out the line it is about to need. Without marks it cannot find this out, since every return looks new.
- The second loses A at the fifth line. The mark says: that was A, and it came from rank 4. From then on it holds the lines nearest to rank 4 and lets go of the one just heard. **It has learned the opposite of the usual rule from one mistake.**

**(b) A plan learned, with no line in common: A B A B C D C D.** The price of saying which line comes, in bits:

| | A returns (3rd) | B returns (4th) | C returns (7th) | D returns (8th) |
|---|---|---|---|---|
| The page (count) | 1.58 | 2.00 | **2.81** | **3.00** |
| Learned | 3.46 | 1.65 | **1.66** | **1.31** |

- **For the page the second section's returns are dearer than the first's. For this listener they are cheaper,** though C and D were never heard in the first section. What it knows is the plan: two new, then each from rank 2.

**(c) Whole tunes,** in bits:

| Tune | The page | The wait as price | Learned |
|---|---|---|---|
| A A A A B B B B C C C C D D D D | 33.9 | 18.2 | **14.2** |
| A B C D four times | 33.9 | 45.4 | **18.5** |
| A B A B C D C D E F E F | 28.8 | 27.4 | **15.5** |
| A A B A C C D C | 13.3 | **12.8** | 13.7 |
| A B A C A D A B A C A D | **21.9** | 27.2 | 24.3 |

It mends the wait's bad case. It is not always the cheapest, and on a short tune the learning may not pay for itself.

## 5. What it says that our page cannot
1. **Forgetting that is learned.** No exponent, no fixed order of dropping. What a listener keeps in one song it would let go in another.
2. **Two kinds of strange.** The page has new and known. There is a third: known to have been heard, and not known. That return teaches the most, and it costs the listener the line again.
3. **A song's plan, apart from its lines.** The run of ranks (new, new, 2, 2, new, new, 2, 2) is the form with the names taken out. Two sections with nothing in common but their plan are kin to this listener. The page needs a whole level above the line to say so, and pays for each new line in it.
4. **A clean row for a reading:** in A B A B C D C D, is C's return dearer or cheaper than A's was? The page and this idea say opposite things.
5. **It gives ChatGPT's missing piece one honest source.** A chance that a section stops here cannot come from its own notes. It can come from the sections already heard, with nothing told about music. I have not worked that.

**What it does not do:**
- **It does not say why anything must be dropped.** The room k is given. Its size still has no source.
- **It learns how often each rank comes and not in what order.** So it does not know that new, new, 2, 2 goes round as a four.
- Marks fill room of their own. They grow in number with every new line, so in a long song they too would have to be let go.

## 6. Why it must be so
- **A listener that keeps nothing of what it dropped is in the same state when a dropped line returns as when a new line comes.** From the same state nothing different can be learned. So with no mark, no listener could ever find out that its forgetting was wrong. This is certain, and it is true of every listener.
- The mark is cheap because "have I met this?" is one yes-or-no question whatever is asked about, while giving the thing back means answering every question about it.
- Songs differ in how far back they reach. A rule fixed beforehand is wrong for some of them, and only the song in hand can say which.

**Constants:** none new. One imagined line to begin the count, as the page does for its signs.
