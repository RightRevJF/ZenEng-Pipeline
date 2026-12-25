# IDEA: two notes held as one

Formulas window, 25 Dec 2026, under coord/ORDER_the_reading.md, by the writer's word of 25 Dec: harmony ("what the listener holds when two things sound at once"). It takes up the two things BUILD_6 said were not yet in it: how two pitches sound against each other, and a held note under moving ones. Made-up frames and bars only. No table of chords and no table of intervals. The check is `two_as_one.py`; every figure below is printed by it.

## 1. The sources, and how much of each I read

- **Stolzenburg, "Harmony Perception by Periodicity Detection"** (Journal of Mathematics and Music 9(3), 2015; arXiv 1306.6458). I read it through the fetch tool's account, not line by line: the first 100,000 of its 113,672 characters, which is the body through the acknowledgements. I did not see the tail of the references. From it: a chord's notes, sounding together, repeat as one pattern; he counts the length of that pattern in cycles of the lowest note (his "relative periodicity") and takes its logarithm.
- **Research vectors' constants file** (`CONSTANTS_joined.json`, read today): their ear prices an interval as the logarithm of the product of the two numbers of the simplest ratio within 20 cents, the lower number up to 32. I take the 20 cents and the 32 from them by name. The price itself comes out of the idea below, and it is the same number.
- **My own pages:** IDEA_one_relation_repeated (a frame made by repeating one relation) and BUILD_6 (a second voice in the ledger).

## 2. The idea in three plain sentences

Two notes sounding at once can be held as two things, or as one: a single repeating pattern, said by how many cycles of each note it takes to come round. The listener holds them whichever way is cheaper, so some pairs are one thing and some are two, and which they are depends on how many pitches the listener is choosing among. The same holds for two rhythms sounding at once, because a rhythm against a rhythm is the same object, slower.

## 3. The object

Two notes whose periods are as a : b, in lowest terms. They come round together after a cycles of one and b of the other.

- **As one:** ONE = log₂ a + log₂ b bits. (To name a whole number k takes about log₂ k bits.)
- **As two:** TWO = log₂ n bits: the second note's place among the n pitches the listener chooses from.
- **Held = the least of the two.** The pair is one thing when **a × b < n**.

For a sounding interval, a : b is the simplest ratio (least a × b) within the ear's tolerance.

**A note under the tune now has three prices, and pays the least:**

| Way of saying it | Price |
|---|---|
| its own place | log₂ n |
| its tie to the tune's figure (BUILD_6) | the tie's vote, near nothing once the tie is held |
| its ratio to the note sounding above it | log₂ a + log₂ b |

(Saying which way was used costs at most a bit more a note. The check leaves that out, as research vectors' price does.)

**Stolzenburg's count is one half of this.** He counts the pattern in cycles of the lowest note only (log₂ b). Counted in cycles of both notes it is log₂ a + log₂ b.

## 4. A made-up example, worked by hand

**The frame:** one relation, 3 : 2, repeated four times and folded into the octave (IDEA_one_relation_repeated). Five notes: 1, 9/8, 81/64, 3/2, 27/16. Over two octaves that is n = 10 places, so a note apart costs log₂ 10 = 3.32 bits.

**The bar** 1 2 4 3 in the upper octave: 2, 9/4, 3, 81/32. **A held note under it:** the frame's first note, 1.

| Tune note | Against the held note | As one | As two | Held |
|---|---|---|---|---|
| 2 | 2 : 1 | log₂ 2 = 1.00 | 3.32 | **1.00, one thing** |
| 9/4 | 9 : 4 | log₂ 36 = 5.17 | 3.32 | 3.32, two things |
| 3 | 3 : 1 | log₂ 3 = 1.58 | 3.32 | **1.58, one thing** |
| 81/32 | 81 : 32, which the ear takes for 23 : 9 | log₂ 207 = 7.69 | 3.32 | 3.32, two things |

- **In all 9.23 bits,** against 13.29 if all four were held apart.
- **Each of the five notes held under the same bar:** 9.23 (the note 1), 10.97 (9/8), 10.97 (81/64), 10.23 (3/2), 12.55 (27/16).
- **The cheapest note to hold under the bar is the note the frame was built from.** Nothing told the listener that; it falls out of the count.

**What BUILD_6 could not tell apart.** The same bar with a second voice under it, pair by pair:

| Under-voice | The four pairs | Bits to hold them |
|---|---|---|
| the same bar | 1:1, 1:1, 1:1, 1:1 | 0.00 |
| the same bar, five places down | 2:1 four times | 4.00 |
| the same bar, three places down | 11:7 (two things), then 3:2 three times | 11.08 |
| the bar turned over | 3:2, 9:8, 3:2, 9:8 | 11.81 |
| the bar backwards | 14:11, 4:3, 4:3, 14:11: all two things | 13.29 |

**Two voices moving together, a fixed number of places apart** (this frame, n = 10):

| Places apart | Bits a note | Held as one |
|---|---|---|
| 0 | 0.00 | always |
| 5 (twice the frequency) | 1.00 | always |
| 3 (the relation the frame was built from) | 2.69 | in 6 of 7 positions |
| 1, 2, 4, 6 or 7 | 3.32 | never |

**Which pairs are one thing, by the size of the frame** (a × b < n):

| n | Apart costs | Pairs held as one (up to three octaves) |
|---|---|---|
| 4 | 2.00 | 1:1, 2:1, 3:1 |
| 7 | 2.81 | and 4:1, 5:1, 3:2, 6:1 |
| 15 | 3.91 | and 7:1, 8:1, 5:2, 4:3, 7:2 |
| 24 | 4.58 | and 5:3, 9:2, 5:4, 7:3, 11:2 |
| 36 | 5.17 | and 8:3, 13:2, 7:4, 6:5, 10:3, 15:2, 11:3, 7:5 |

**Two rhythms at once.** a notes of one voice against b of the other, held as one pattern:

| | Bits |
|---|---|
| note against note (1 : 1) | 0.00 |
| two against one | 1.00 |
| a held note under four (4 : 1) | 2.00 |
| three against two | 2.58 |
| four against three | 3.58 |

So a held note under a bar of four costs 2 bits for the rhythm of the pair, and then the pitch pairs as in the first table.

## 5. Why it must be so

- **Any two things that each repeat, sounding together, repeat together** whenever their periods are as two whole numbers. That is arithmetic, and it is true of music not yet written.
- **To hold the pair as one pattern the listener must hold where it comes round,** and that is two whole numbers. Small numbers are short to hold; large ones are not.
- **The listener always has the other way:** hold the two apart, each by its place. So no pair costs more than a place, and the pairs that cost less are exactly those with a × b below the number of places.
- **Nothing in this knows whether the cycle is a five-hundredth of a second or half a second.** So pitch against pitch and rhythm against rhythm are one object at two speeds.
- **A frame built by repeating one relation is the frame with the most pairs at that one relation:** all but one of the pairs three places apart, above. So the frame of IDEA_one_relation_repeated is also the frame whose pairs are cheapest to hold together.

## 6. What this would have the engine do

- **Price a note under the tune three ways and pay the least:** place, tie, or ratio. A voice with no tie to the tune is still cheap where its notes are one thing with the notes above them.
- **Choose a held note by the count:** the note that makes the bar above it cheapest to hold. No table of chords is needed to choose it.
- **Know what a wider frame buys.** With few pitches only the simplest pairs are one thing; with more pitches, more pairs are. The engine can count this for the frame in hand.
- **Count two rhythms at once in the same bits** as two pitches at once.

The check prices pairs. It is not yet inside `two_voices.py`, which still prices a new bar of the under-voice by place alone.

## 7. What it says that our present equations cannot say

Our present equations read one line of melody and have nothing in them for two notes sounding at once. They cannot say why one note under a bar is cheaper to hold than another, nor that the answer changes with the number of pitches in play. In their words: a tune's going away and its homecoming are counted along one line, and effort is charged to notes one after another; here the same bits are counted across two lines at one moment, and a held note chosen by this count is a homecoming that sounds under the whole bar. Q and fade have no part here.
