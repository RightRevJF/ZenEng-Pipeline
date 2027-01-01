# IDEA: an end heard at once costs no more than an end heard late (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 14:08 ET; last changed 28 Dec 2026, 14:08 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go, here of a line: when may the listener close it? The larger strand, seventh piece. It speaks to the ledger's first open question, F1: **what makes a listener hear that a phrase has ENDED, and not only that a new one has begun?** **Engine checked:** ledger A2, A3, A4, A10, B2, C3 ("a return is heard as a beginning"), D1 (the wait), F1 and F3; THE_ONE_STATE sections 1 and 7; searched for "Kraft", "prefix" and "uniquely decodable" on every branch, and found nothing. Made-up examples only.

## 1. The sources, and how much of each I read
- **Kraft (1949) and McMillan (1956), on codes whose words can be told apart:** the theorem as stated in six sets of lecture notes and papers, in excerpts. It is textbook knowledge.
- **Davis, Marslen-Wilson and Gaskell (2002), on "cap" and "captain":** abstract. A short word that is also the start of a longer one ought to leave a hearer unsure until later. It troubles hearers less than it should, because the short word is not said quite like the start of the long one.
- **Salverda, Dahan and McQueen (2003), on "ham" and "hamster":** abstract. The difference that hearers use is how *long* the sound is.
- The step to lines of a tune is mine.

## 2. The idea in three plain sentences
A line can be heard to end at its own last note only if no other line of the song's stock begins with that whole line and then goes on. You might think that to spare the listener this doubt the maker must give something up, but a theorem of 1956 says he need not: **any set of line lengths that can be told apart in the end can also be had with every end heard at once.** So where a listener is made to wait to know that a line was over, or is led astray, that was the maker's choice (or his gift), and not the price of having many lines.

## 3. The formulas
K pitches. The *stock* is the set of lines the song may use, with lengths ℓ₁, ℓ₂, … notes. Any line may follow any other. The listener knows the stock and begins at the beginning.

**(1) If every tune made from the stock can be parted into its lines in only one way,** even by someone who waits until the tune is over, then (McMillan)

    Σ over the lines   K^(−ℓ)   ≤   1

**(2) If that sum is 1 or less,** there is a stock with *the same number of lines of each length* in which no line begins another (Kraft). In such a stock every end is certain at the line's last note. **So hearing ends at once is never dearer than hearing them late.**

**(3) How much of an end a listener has at the last note of line w,** when w does begin other lines:

    E(w)   =   p(w)  /  Σ over all lines u that begin with w   p(u)

E is 1 when no other line begins with w. The doubt left is −log₂ E bits. If the line then goes on, the surprise is −log₂(1 − E).

**(4) Three ways to be heard, and their price:**

| The border is heard | What the stock must be | Price |
|---|---|---|
| in the end, looking back | parted in one way only | the sum in (1) is at most 1 |
| **at once** | no line begins another | **the same** |
| even by one who came in late | no line hidden across a join (ledger A4) | log₂ k bits a line more |

When all lines have one known length the sum may be exactly 1: every line is allowed, nothing is paid, and the listener just counts. The price of being *found* by a latecomer is real. The price of being heard *on time* is nothing.

## 4. A made-up example, by hand
**Two stocks of three lines, of 2, 3 and 4 notes. Each keeps pitch 2 for one place only.**

| | Lines | When the listener knows the line is over |
|---|---|---|
| Kept for the **first** note | 2 4,  2 4 4,  2 4 4 4 | **one note late,** when the next 2 comes (only the longest, 2 4 4 4, is known by its length). If the tune ends on a shorter one, never |
| Kept for the **last** note | 4 2,  4 4 2,  4 4 4 2 | **at once,** every time |

Both can be parted in only one way (checked by machine for all tunes up to 12 notes). They have the same lengths, the same number of lines and the same kept pitch. In the first, 2 4 begins both other lines, so at its last note E = 1/3. In the second no line begins another, so E = 1.

**Each stock is the other played backwards.**

**The price of lines of different lengths.** With 7 pitches there are 343 lines of three notes and 16,807 of five. If a tenth of the short ones are in the stock (34), then all but a tenth of the long ones may be (15,141). A short line shuts out every long line that begins with it, 49 of them, and nothing else.

## 5. What it says that our page cannot
1. **An answer to F1, in form.** *A beginning* is heard when something comes that only begins lines. *An end* is heard when what has come is a whole line and the start of no other. **They are different facts about the stock, and a song can have either without the other.** Our listener cuts before a returning line and not after it (C3). That is a listener finding beginnings.
2. **Where to put the sign.** A pitch, a leap or a wait kept for the *first* note of a line closes the line before it, late, and can never close the last. Kept for the *last* note it closes its own line, at once. So of two songs that spend the same on their borders, the one that spends it at the ends has ends. **The engine's wait falls at the end.** That is the right side.
3. **This is where time's direction gets in.** Turned round, a stock heard at once becomes a stock heard late. A listener that takes the tune whole cannot tell the two apart, and one that hears it in order can. It is one more thing of the kind A6 asks for.
4. **The garden path is in the stock.** When no line begins another, a listener that knows the stock and holds only *one* reading is never led astray at an end, and has nothing to mend. So for a song with such a stock the four mends that failed were never needed. And when a listener *is* led astray, a line has been made that begins like another and goes on.
5. **A10 needs a condition.** I wrote that no listener can be certain a tune is over, since the same tune with a line added is the same up to then. That holds only if the longer tune is one that might be sung. **Among people whose songs never go on past a certain sign, the end is certain.** A closing formula that is used for nothing else is just such a sign, and it is kept true by everyone's not misusing it.
6. **For a writer:**
   - If a short line is to sound finished, let no longer line in the song begin with it.
   - Or do it on purpose. Sing the short line until it is known, and then let it go on. That is a surprise of −log₂(1 − E) bits, and it comes just where the listener had let go.
   - Speech does what the engine does: where one word begins another, the length of the sound says which it is.

**A forecast that could fail** (not asked for): lines of *unequal* lengths, one pitch kept, twenty tunes with it on last notes and the same twenty backwards. Heard whole, the pair of 07:01 finds the borders equally well in both. Heard note by note, the chance it gives to "the line ends here", at a line's last note and before the next has come, is higher in the first set than in the second on at least 16 of 20.

**Weak points, the largest first:**
- **The listener is given the stock.** At a first hearing the lines are new, and no list of them can be known. What can be learned early is a *rule* for the stock ("a line ends on a held note"), and the theorem covers such rules. How the rule is learned is not here.
- **"There is a stock" is not "your stock".** The theorem trades lines for others of the same lengths. It does not say that a given line can be kept.
- **A closed line is not a finished thought.** This is hearing that a line is over. Whether it feels at rest is another matter, and F1 may mean that too.
- **Any line may follow any other here.** In real songs what follows is not free, and that helps the listener more than this allows.

## 6. Why it must be so
- To know at once that a thing is over is to know that nothing you have heard so far could still become something else.
- Think of a tree, each pitch a branch. A line is a place where you stop. Close off all that lies beyond each stopping place, and what is closed off is exactly the room that lines of that length would take up in any case. That is why it costs nothing more.
- **So doubt at an end is never forced on a maker by riches.** A song can have as many lines as it likes and still let each one go in its own time.

**Constants:** none.
