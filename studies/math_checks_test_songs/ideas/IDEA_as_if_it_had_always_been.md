# IDEA: as if it had always been (test songs, 24 Dec; third field)

## Source, and how much was read
- Fehér, Wang, Saar, Mitra and Tchernichovski, "De novo establishment of wild-type song culture in the zebra finch" (Nature 459, 2009): the abstract and press summaries. The paper itself was not read.
- Ravignani and others (2016): as on IDEA_the_chain_from_noise.

## The idea in three plain sentences
Zebra finches raised alone sing an odd, broken song. Their pupils copied it, but changed parts of it each time, and the changes added up, so that within three or four generations the colony sang close to the wild song that none of them had ever heard. The wild song is where finch learners go when left to pass song on, and the distance of any song from that place can be counted in generations. A new song that is already nearly where the chain would take it, and is still rich, is a song that sounds as if it had always existed.

## The mathematical object
With T the passing-on of IDEA_the_chain_from_noise, the **age** of a song s is how many passings it takes to come to rest:

  g(s) = min { k : T^{k+1}(s) = T^k(s) }   (in generations; or, more softly, the k at which F reaches 0.95).

The reading joins age to what the song teaches (S₁ of JOB_B):

  **Timeless** = S₁(s) / (1 + g(s)),

which is high for a song that teaches much and needs no wearing.

## A made-up example, by hand
The toy T of IDEA_the_chain_from_noise: keep the four most frequent events, and sing the rest as the most frequent.

| Song | Passings to rest, g | S₁ (taught, unit code) | Timeless |
|---|---|---|---|
| The JOB_B song | Counts are f 8, g 6, a 4, b 4, c 4, d 3, and e, h, i 1 each. Kept: f, g, a and b (c ties a and b and loses on order of first hearing). The rest become f: abff abff fgfg fgff. One passing, then at rest, so g = 1 | 47 (after passing, 26) | 47/2 ≈ 23.5 |
| A song on four events only, built the same way (abcd abcb dcdc dcda abcd abcc dcdc dcdb) | T changes nothing, so g = 0 | line costs 16, 8, 8, 5, 1, 3, 1, 3 = 45, less 8 on a second hearing = 37 | 37 |
| A loop (abcd eight times) | g = 0 | 16 + 7 = 23, less 8 = 15 | 15 |
| Noise | many | about 0 | about 0 |

(Every number in this table was checked against unit_learner_check.py, as well as worked by hand.)

Under this listener, the second song, which uses only what four slots can keep, is the timeless one.

## What it says that our present equations cannot
It gives "sounds as if it had always existed" a number: how little a song would change if it were passed down. That is a property of the notes against the listener's limits, not a memory of songs heard. It also explains how a song can feel old at its first hearing.

## Why it must be so
Whatever a chain of learners changes, it changes toward what those learners can hold, and finches with no wild song to copy still arrived at it. So the end point is set by the learners, not by tradition. A song already at that point has nothing left for any passing-on to wear away. That is a fact about finite learners in a chain, and it holds for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. This page counts how many such learners, one after another, a song would need before it came to rest.
