# IDEA: four slots (test songs, 23 Dec)

## Source, and how much was read
- Cowan, "The magical number 4 in short-term memory" (Behavioral and Brain Sciences 24, 2001). Read the abstract and the opening of the paper; also his 2010 review "The magical mystery four" (abstract and summary).
- Brady, Konkle and Alvarez, "Compression in visual working memory" (J. Exp. Psych.: General, 2009). Read the abstract.
- Brissenden, Awh and Ngiam's 2019 reply: abstract only.

## The idea in three plain sentences
The focus of attention holds about three to five chunks at once, whatever is in them. When the input has regularities a person has learned, each chunk can carry more, and more items fit in the same few slots. So a song does more than teach things: it builds chunks that let the listener's same four slots reach further back and hold more of the song at once, until, if the song is built well, the whole of it fits in the hand.

## The mathematical object
Let K_t be the chunks the listener has learned by time t, where a chunk is a stretch heard at least twice, possibly made of other chunks. The **reach** at t is how far back four slots can cover:

  ρ(t) = max { ℓ : the last ℓ notes parse into ≤ 4 chunks of K_t }.

The **content held** is the size of the smallest grammar, built from K_t, that writes out the reached stretch:

  H(t) = |G(h_{t−ρ(t)..t})|   (symbols on every right-hand side, plus the top line).

The reading is H at the song's end, or its whole curve H(t).

## A made-up example, by hand
Each song is 32 notes. A line is 4 notes: A = abcd, B = efgh, C = efgi.
- **Song: A B A C, A B A C.** Chunks A, B and C are learned, then S = ABAC once it is heard twice. At the end, two slots (S S) reach all 32 notes. H = A(4) + B(4) + C(4) + S(4) + top(2) = **18**.
- **Loop: A eight times.** Chunks A, then X = AA, then Y = XX. Two slots reach all 32 notes. H = 4 + 2 + 2 + 2 = **10**.
- **Noise: 32 unrelated notes.** Nothing is learned, so four slots reach 4 notes. H = **4**.

The loop reaches as far as the song but holds little. Noise holds nothing beyond its last four notes. The song reaches the whole and holds the most.

## What it says that our present equations cannot
Our equations have no number that belongs to the listener. This one has one, about four, and it gives a song a scale: it says why there must be levels (notes, figures, lines, sections), each of a few units. It also says what the levels are for: each one lets the same few slots hold more of the song. It reads a song by how much of itself it lets a listener hold at once, which no sum over moments can say.

## Why it must be so
The limit of three to five chunks is a fact about the human focus of attention, found across tasks, senses and kinds of material. It is not a habit of any music. A listener cannot hold more separate things than that, so the only way to hold more of a song is for its material to be built into chunks. A song can only be held whole if it is made of parts that can be learned and put together. That holds for any listener with this limit, and so for music not yet written.

## The one cause (rule 11)
The same listener as on the other pages, a learner with finite memory whose knowledge only grows. Here the finite memory is given its number, and the growing knowledge is what lets that number reach further.
