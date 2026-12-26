# IDEA: many notes held as one

Formulas window, 26 Dec 2026, under coord/ORDER_the_reading.md, by the writer's word of 25 Dec: harmony, seventh step. HARMONY_in_one_page.md listed "three or more notes at once" as not in it. This page puts it in. Made-up frames only. No table of chords and no table of intervals. The check is `three_at_once.py`; every figure below is printed by it.

## 1. The sources, and how much of each I read

- **Stolzenburg 2015** (arXiv 1306.6458), read on 25 Dec as IDEA_two_as_one says: most of it, through the fetch tool. For a chord he counts the length of the whole repeating pattern in cycles of the lowest note. **Nothing new was read for this page.**
- **IDEA_two_as_one** (mine): the price of a pair, log₂ a + log₂ b, and its rival, a place.
- The least chain that joins a set of things at given prices is the least spanning tree. That is old arithmetic of graphs, which I did not read for this page.

## 2. The idea in three plain sentences

Three or more notes sounding at once are held the cheapest of three ways: apart, each by its place; linked, each note joined to whichever sounding note it makes the cheapest pair with; or all one pattern, counted in cycles of every note. Linking nearly always wins, so a set of notes costs the sum of its cheapest chain of pairs, and a note joins a set by its nearest relative in the set and not by the lowest note. How many notes of a set are joined, and not merely placed, grows with the number of pitches in play, as it did for pairs.

## 3. The object

k notes sounding together, the lowest taken as given; n pitches in play.

| Way | Price |
|---|---|
| **Apart** | (k − 1) × log₂ n: every other note by its place |
| **Linked** | the least chain: each note joined to some note already held, by the pair's price (log₂ a + log₂ b) or by a place, whichever is less. The cheapest such chain is the least spanning tree of the set |
| **All one** | the frequencies as whole numbers x : y : z in lowest terms: log₂ x + log₂ y + log₂ z |

**Held(set) = the least of the three.**

**What it costs to add a note x to what is sounding:** the least of a place, and its cheapest pair with any note of the set.

## 4. Made-up examples, worked by hand

**Steps 0, 4 and 7 of twelve equal steps.** The pairs, as the ear takes them: 0 and 4 as 5 : 4 (4.32 bits); 0 and 7 as 3 : 2 (2.58); 4 and 7 as 6 : 5 (4.91).

| Pitches in play | A place | Apart | Linked | All one (4 : 5 : 6) | Held |
|---|---|---|---|---|---|
| 12 | 3.58 | 7.17 | 3 : 2, and a place: **6.17** | 6.91 | 6.17 |
| 24 | 4.58 | 9.17 | 3 : 2 and 5 : 4: **6.91** | 6.91 | 6.91 |

- **With twelve pitches in play the set is a fifth and one more note that is merely placed.** With twenty-four it is joined throughout.
- **Steps 0, 3 and 7 cost exactly the same** (6.17, then 6.91). Each of the two sets has a 3 : 2, a 5 : 4 and a 6 : 5 among its pairs, and the chain takes the two cheapest. This count cannot tell them apart.

**Steps 0, 5 and 9** (3 : 4 : 5), twenty-four pitches in play. Linked: 4 : 3 and 5 : 3, 7.49. All one: log₂ 60 = **5.91**. Here all one wins, because 3, 4 and 5 share no factor: the chain names the middle number twice and the one pattern names it once.

**Every set of three among twelve equal steps** (lowest note given, within two octaves; 276 sets):

| Pitches in play | Sets that cost less than apart | Cheapest within one octave |
|---|---|---|
| 7 | 113 | every set with a 3 : 2 in it, all at 5.39 |
| 12 | 136 | steps 0 5 9 (5.91); then every set with a 3 : 2 in it (6.17) |
| 24 | 206 | 0 5 9 (5.91); 0 2 7 and 0 5 7 (6.17); 0 2 9 and 0 7 9 (6.49); 0 3 7 and 0 4 7 (6.91) |

- **The cheapest sets of all are the same at every size:** 1 : 2 : 4 (2.00 bits), 1 : 2 : 3 and 2 : 3 : 6 (2.58), 2 : 3 : 4 and 3 : 4 : 6 (3.58).
- **All one wins rarely:** in 1, 3 and 10 of the 276 sets with 7, 12 and 24 pitches in play (2 : 3 : 5, 3 : 4 : 5 and 3 : 5 : 8 among them). Everywhere else the chain is as cheap or cheaper.
- **Four at once** (24 pitches in play): the cheapest are two pairs an octave apart, 3 : 4 : 6 : 8 (4.58), then 4 : 5 : 8 : 10 (5.32).

**Two notes held under a whole tune** (the 210 tunes and the frame of BUILD_7; each note of the tune joins whichever held note is cheaper):

- **One held note saves a median 35.9 bits; the best two save 62.9,** and the second costs 3.0 to hold with the first. So 23 bits more in all.
- **The best two are two links apart in the chain the frame was built from** in 110 tunes of 210, and one link apart in only 4.
- **The reason is cover.** A held note is one thing with its own place and the place one link on (BUILD_7). Two held notes one link apart cover three places of the chain; two links apart they cover four.
- **The tune's rest is one of the two** in 164 tunes of 210.

## 5. Why it must be so

- **To hold several things as one, the listener must hold how they come round together.** If note A is tied to B and B to C, then A and C are tied; nothing more need be held. So a chain is enough, and the cheapest chain is the cheapest holding.
- **So each note is held by its nearest relative among those sounding.** The lowest note has no special place in the count.
- **The one pattern counts each note once, and the chain counts a shared note in each of its pairs.** So the one pattern wins only when the whole numbers share no factor.
- **A place is always on offer,** so no note costs more than log₂ n to add, and what is joined grows as n grows.
- This is arithmetic on any set of repeating things. It is true of music not yet written, and it would be the same for three rhythms at once.

## 6. What this would have the engine do

- **Add a note to what is sounding by its nearest relative there,** and count its price that way.
- **For the frame in hand, know which sets are joined and which are a pair and a placed note.** With seven pitches only the 3 : 2 and the 2 : 1 join.
- **Under a tune, a second held note earns most two links from the first,** where it covers two more places of the chain.
- **Three rhythms at once are counted the same way.**

## 7. What it says that our present equations cannot say

Our present equations read one line and have no notes sounding together. They cannot price a set of notes, nor say which note of a set another belongs to. In their words: effort is charged along one line; here it is charged across a moment, and the cheapest set under a tune's homecoming is the homecoming note with its nearest relatives. A going away, Q and fade have no part in this count.
