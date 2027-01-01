# IDEA: how much alike is enough (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 00:55 ET; last changed 28 Dec 2026, 01:55 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go, here of likenesses. It takes up what formulas found on the fresh tunes (27 Dec 23:56): the page has **"no guard against likenesses too small to mean anything".** **Engine checked:** THE_ONE_STATE sections 1, 5, 7 and 12; the told rule "a change must keep more than it changes"; test songs' need by recency; my pages on half and on the return, and the fault in the return's formula that I posted at 00:53. No page counts how many likenesses chance alone would have offered. Made-up examples only. **It changes nothing in the run now waiting.**

## 1. The source, and how much of it I read
**Altschul, "The statistics of sequence similarity scores" (the BLAST tutorial),** through the fetch tool's account: the prose whole, the formulas not shown there. Karlin and Altschul (1990) and Altschul (1991): abstracts and first pages. This is how biologists judge whether two stretches of a gene or protein are alike for a reason.
- **A likeness is not judged by its size alone, but by how many as good would have turned up by chance in a search that wide.** Double what was searched, and the same likeness means half as much.
- **A likeness is taken at the length at which neither adding to it nor trimming it makes it stronger.**
- That the expected number is (pairs of places) × 2^(−bits) is the standard form. The step to a listener, and the use of distance, are mine.

## 2. The idea in three plain sentences
Among many notes some stretches will be alike by luck, and the more notes there have been, the more such luck there is. So a listener should count, for each likeness, how many as good it would have met by chance on the way to finding it, and let the likeness go unless that number is under one. **Then small likenesses are dropped with no rule told, near returns need fewer notes than far ones, and what was enough in a short tune is not enough in a long one.**

## 3. The formula
For a likeness that spares b bits, found L notes back when n notes have been heard:

    E  =  n · L · 2^(−b)          believe the likeness when E < 1,   that is, when   b > log₂(n · L)

- **n · L** is about how many pairs of places lie no farther apart than this one. A listener that looks back from the nearest has passed that many by.
- **b** is what the page already counts: log₂ 7 = 2.8 bits for each note that is the same, less what it costs to say in which way it is alike. By steps: one note fewer, and 1 bit. One note changed among m: one note fewer, and log₂(6m) to say which and to what.

*Why one, and not some other number.* If one likeness is real and E others as good are luck, the chance that this is the real one is 1 / (1 + E). That is over a half exactly when E is under 1. **It is the same half as before, and that half is derived.**

## 4. A made-up example, by hand
**A B C A in lines of four, unmarked.** A comes back 12 notes later, at note 16. What it must spare: log₂(16 × 12) = 7.6 bits.

| Likeness | Spares | By chance, 12 back, in 16 notes | Believed up to this many notes back: in 16 notes | in 64 | in 256 |
|---|---|---|---|---|---|
| two notes the same | 5.6 | 3.9 | 3 | none | none |
| three notes the same | 8.4 | 0.56 | 21 | 5 | 1 |
| **four notes the same** | 11.2 | **0.08** | 150 | 37 | 9 |
| five notes the same | 14.0 | 0.01 | any | 262 | 65 |
| three notes alike by steps | 4.6 | 7.8 | 1 | none | none |
| four notes, one changed | 3.8 | 13 | none | none | none |
| five notes, one changed | 6.3 | 2.4 | 5 | 1 | none |
| eight notes, one changed | 14.1 | 0.01 | any | 268 | 67 |

- **The return of A is believed.** It is the only thing in the tune that is, but for a stray near pair.
- **Trimming.** Suppose the note before the line is different the two times. "Four the same" spares 11.2. "Five with the first changed" spares 6.3. The stronger is the shorter one, so the line is taken at its own length. On two of formulas' three A B C B tunes the page did the opposite.

## 5. What it says that our page cannot
1. **A guard with no constant,** for the two faults formulas named: figures of two or three notes alike by steps, and a longer unit with a changed note at its edge.
2. **It may replace something told.** "A change must keep more than it changes" was brought in so that a single note moved could not count as a likeness. Here that falls out: it spares nothing.
3. **Why far returns need more.** The bits asked for rise by one for each doubling of the distance. Test songs' borrowed law has a return's gain fall by 0.77 for each doubling. **One is the slope of pure counting, with nothing borrowed.** The two are near, and I do not say they are the same thing.
4. **How long a line must be to be known by its notes alone:** four notes will do at up to 37 notes away in a tune of 64, but only 9 away in a tune of 256. A long song needs longer lines, or marks, or nearness.
5. **It mends my own formula.** In "the return makes the cut" I asked for p·m − 3·log₂(N + 1) over nothing, and a single note could pass. It should ask for b > log₂(n · L). **That is for after the run, whatever the run shows.**
6. **A forecast on the fresh tunes' kind, before any count of it:** of all pairs of equal stretches that pass this guard in tunes where nothing returns, fewer than one a tune on average. In tunes with a returning line of four, the returning line passes in every one.

**Weak points:**
- **"Nearest first" is an order of looking that I chose.** A listener that looks everywhere at once has n²/2 pairs, and the guard is then log₂(n²/2), with no nearness in it.
- **n · L counts some pairs that cannot be** (the ends of the tune, overlaps). In a tune of 16 it is about twice too large, so the guard is a little too strict there.
- **It judges one likeness at a time.** Three weak likenesses that point the same way may be strong together, and this does not add them.
- **Notes of a real tune are not evenly spread.** Neighbours are near in pitch, so chance offers more likenesses than one in seven a note. The bits should then be the page's own prices for those notes and not 2.8 each.

## 6. Why it must be so
- Whoever looks in many places finds something. What a find is worth depends on how much was looked through to get it. That is true of any searcher.
- So a listener who remembers more has to be harder to convince. **Memory costs something even when it is free: every note kept is one more chance of a false likeness.** That is a reason to let go which has nothing to do with room.

**Constants:** none.

## Added 28 Dec 2026, about 01:55 ET: formulas' answer (01:47), and what I take from it
- **The page's price pays none of the guard,** since a new unit and a unit met before both pay log₂(N + 1).
- **At the page's prices the guard is too weak,** since the page spares one bit a note more than my b. I keep my b, and should have said why. **b here is not what is saved. It is how unlikely the coincidence is.** The extra bit is a real saving, because a unit met again brings its own end, but it is no evidence that the likeness is real. Counted so, "three alike by steps" (tune 6) has 4.6 against 6.5 asked, and is refused.
- **It must be asked of each enlargement and not of the whole.** Formulas is right, and my trimming rule was not enough. On tune 7 the seven notes with one changed have 11.5 and the four alone 11.2, so the longer would win. The three added notes bring 1.5 of their own and are refused.
- **It belongs to a listener that keeps one reading out of many,** and must not be laid on top of a sum over all readings.
- The forecast in section 5, point 6, stands with b as defined here.
- The tension with "1 over N + 1 for a new one" is the subject of IDEA_a_song_teaches_how_often_to_expect_news.
