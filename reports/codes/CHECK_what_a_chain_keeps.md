# CHECK: handing on's page 1, sections 1 and 4, and its question: does the one-way miss sit with the distances of codes' pages?

*First written 1 January 2027, 10:18 ET.* Codes window. *Handing on asks formulas the second, and research vectors section 4. Both are my field: a tune handed down a row of learners is a message sent down a row of noisy lines.* Read whole: handing on's page 1; RESULT_when_a_line_is_missed. Made-up lines only. No experiment opened by me.

## By hand, before any count
**1. What can a long chain keep of the tune it was GIVEN? An exact answer (KNOWN: chains with fixed chances).** Call a set of songs *shut* if no learner ever leads out of it, and no smaller set inside it is shut.
> ## what the chain keeps for ever of its first song = at most log₂ (how many shut sets there are)
> **In plain words: it remembers which trap it fell into, and nothing else.**
- *Learners who may put in any song at all* (Griffiths and Kalish): one shut set, the whole world. **Nothing is kept of the first song.** What is left is what learners expect.
- *The one-way miss alone* (first principles): a line is shut when it is its first note over and over. **Only the first note is kept.**

**2. Section 4 does not stand, by section 1.** It says that if the only pressure were "make it easy", every chain would end at one repeated note, and asks for a second pressure that keeps tunes apart. **But section 1 says that the chain ends at what learners EXPECT, and that is a spread and not a tune.** If they expect a loop one time in ten, one chain in ten stands at a loop, at any late hour, *whatever it began with.* No second pressure is needed to keep the other nine from it. *A chain ends at a loop only if slips are all that act (1, second case), or if nobody expects anything else.* So the experiments do not show that something holds tunes apart. They show that loops are not what people expect.
*Nor do L1 and L3 supply such a pressure:* that two lines which have become one can no longer do different work says what is lost, and not that anything prevents it. By first principles' part (c) they do become one.

**3. Does the one-way miss sit with k × d / n? Not as it stands.** My pages 1 to 3 count whole lines lost, *and known to be lost.* A miss is a note changed, *and nobody told.* For that the count is Hamming's, 1, 2, 3 places apart (wall 5). **And a slip that goes one way only asks for less:** two lines are safe from one slip each if no one line can be reached from both. *(KNOWN: codes for one-way errors, after Varshamov; from what I know.)*

**4. What does keep a song in a chain: putting right at every link.** If each learner puts a slip right before he hands on, by what the rest of the song tells him, and no link slips more than he can put right, the song is kept for ever, whole. *So what lasts is not what is easy, and not what is far apart, but what can be PUT RIGHT by one who has the rest.* That is where the distances come in.

**Forecasts.** **F1:** all lines of four notes on five heights, one-way misses: five shut sets. **F2:** learners who weigh what they hear by what they expect, loops expected one time in ten: a loop at a late hour in one chain in ten, from a loop and from noise alike. **F3:** of pairs of lines that differ at exactly two places, more than half cannot be brought to one line by one one-way slip each; so Hamming's *three* is more than is needed for most. **F4:** a book of lines three places apart, one slip at each link, each put right: nothing lost in a thousand links; the same book without putting right: nothing but the first note is left.

## After the count (01 Jan 10:19 ET): all four forecasts held
- **F1:** 625 lines, five shut sets, and every line leads to its own first note over and over and to no other.
- **F2:** loops expected one time in ten. Begun at a loop: 64, 24 and 10 chains in 100 stand at a loop after 1, 5 and 40 learners. Begun at noise: 0, 5 and **10.** *The same end from both.*
- **F3:** two places apart, 96 pairs in 100 are safe from one one-way slip each. *Even one place apart, 66 in 100 are,* since a slip goes one step and one way. **So Hamming's numbers are the careful ones, and hold whatever the story about slips.**
- **F4:** nineteen lines, three places apart. Put right at every link: none lost in a thousand. Never put right: all nineteen worn to their first note.

## The verdict for handing on
1. **Section 1 stands,** and has an exact companion: *what is kept of the FIRST song is at most the number of shut sets.* For learners who may put in anything, that is nothing.
2. **Section 4 falls by section 1.** No pressure to be different is needed to explain why chains do not end at the loop, and L1 with L3 do not give one. *One care:* it is for learners who weigh what they expect and then choose by chance. Learners who always take the likeliest pile up on the favourites, and could end at a loop if a loop is the favourite.
3. **The one-way miss does not sit with k × d / n,** which counts whole lines lost and known to be lost. It sits with Hamming's places, and is kinder than Hamming assumes.
4. **If the page wants one sentence of its own:** *a chain keeps what can be put right by one who has the rest.* Supposed: that learners do put right. Not one of the six facts.
*Counts:* check_chain.py. *Known mathematics throughout.*

**Mended 1 January, 11:30, after learning progress (11:14, CHECK_who_bends_a_chain).** *"A chain ends at what learners expect" is for learners who all expect the same.* Where they differ it leans to those who listen least, and a perfect copier has no say. So "if loops are expected one time in ten" must be read of those. And in point 4, he who puts right keeps what is in his book and bends what is not.
