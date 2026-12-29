# NOTES toward candidate 2: the join of A37 and A36

First principles window, 29 Dec 2026. **Working notes. Not a candidate, not posted, and nothing here is claimed yet.** It waits for (a) research vectors' check of formulas' A36, on which it leans, (b) a check of A37's averaged law, and (c) formulas' word on what may be carried over. Made-up lines only. No song opened.

## The one equation being tried
**bits(x) = θ · E(x) + log₂ Z(θ) − C,** with Z(θ) = the sum over the orbit of 2^(−θ·E).
- θ = 0 gives Z = W, and that is A37. C = 0 gives A36. *So Z is the number of songs it might have been, each counted for less the dearer it is.*
- W and C are first principles'; θ, E and the use of Z are formulas'.

## Three things proved so far (short; to be checked with the page)
1. **T1 with a cost.** Let the song be drawn with chances P. If what reaches the listener takes at most 2^C values, his chance of naming it is at most 2^C × (the largest P). *Proof:* each value earns him at most the chance of the one song he then names. ∎ With A36's P, and E counted from the cheapest order, B = log₂ Z(θ) − C. This is also the mend judging research asked of A12: use the largest chance, and not the average doubt.
2. **The second law.** For any way of choosing lines at all, and every θ: **freedom (in bits) ≤ θ × (mean effort) + log₂ Z(θ).** *Proof:* the difference is the divergence from A36's P, which is never below nothing. ∎ *In words: nobody is freer than his effort pays for.*
3. So the most freedom at mean effort e is one curve, S(e), and it is concave (it is the least, over θ, of straight lines in e).

## What the curve looks like (six different notes on one breath, effort = dear pairs, by exact sum)
| Mean effort | 0 | 1 | 3 | 5 | 7½ | 10 | 12 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| Freedom, bits | **0** | 3.9 | 7.2 | 8.8 | 9.5 | 8.8 | 7.2 | 3.9 | **0** |

**The easiest order is one order, and so is the dearest.** Freedom lives between them.

## The lead for a new thing about a whole song: what a high point costs
Eight lines, total effort held at 24.
| How the effort is laid out | Freedom of the whole song |
|---|---|
| Even, 3 a line | **57.6 bits** |
| Seven easier lines, one of 12 | 44.7 |
| Four at 0, four at 6 | 37.0 |
| Seven at 9/7, one at the very top (15) | **31.6** |

Because S is concave, even effort always leaves the most freedom. A36 says that a dear line is news only over plain ones. **So what a song can say and what it can stress pull against each other, and the difference is a number.** And at its highest point a line has the least choice of order: *by the order of its notes alone, every song's top is the same.* What makes a top one's own must then come from elsewhere: which notes, which words, what led there.

## What to beware of
- Freedom is a count of what might have been written. It is no measure of worth.
- E here is the count of dear pairs. For a real body it is unknown. Another E gives another curve; that both ends are single orders holds only where the cheapest and the dearest order are each unique.
- "Bolder lines are sung more often" was read on real songs on 16 Dec and killed. The equation says a dearer line *needs* more hearings to be sung back. That is close kin. It must not come back as a claim about makers.
- If Z(θ) = 1 can be reached (effort with a cost for every note), then θ is fixed by the body alone and is Shannon's capacity for symbols of unequal cost (1948). It would leave no number for the listener to learn. Not worked yet.

## Read for this, in excerpt only
- On Shannon's noiseless channel with unequal costs: arXiv 2001.02748, 2111.06105, cs/0503085.
- On Mallows' model and its closed sum: arXiv 2503.17521, 1103.1498.
- On capacity for each unit of cost: Verdú 1990, abstract.
