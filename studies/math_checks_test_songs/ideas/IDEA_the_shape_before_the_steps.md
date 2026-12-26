# IDEA: the shape before the steps (test songs, 24 Dec; fourth field)

## Source, and how much was read
- Dowling and Bartlett, "The importance of interval information in long-term memory for melodies" (Psychomusicology, 1981): the abstract.
- Dowling, "Scale and contour: two components of a theory of memory for melodies" (Psychological Review 85, 1978): the abstract.
- Dowling and Fujitani 1971, and the 1991 and 1995 Dowling papers: only the lines quoted in search results. The full texts were not read.

## The idea in three plain sentences
A novel melody heard once is held first by its contour, the pattern of ups and downs, and listeners confuse melodies with the same contour but different steps. The exact intervals are hard to take in, but once taken in they are kept very well over the long term. So a melody is learned in two layers at two speeds: the shape at once, the steps slowly. A song can be built for both, with shapes that settle early, so the first hearing is easy, and steps that are still teaching at the end, so a returning listener still has something to gain.

## The mathematical object
Two codes run side by side on the same notes:
- **The contour layer:** each step is up, down or the same. A new contour of k steps costs k · log₂ 3 bits, and a known one costs one chunk.
- **The interval layer:** each step is its size in semitones, coded by the learner of JOB_B.

Each layer has its own curve: L_c(t) for the shape and L_i(t) for the steps. The song's **two-speed reading** is the pair

  ( t_c , LP_i(end) ),

- t_c is the line by which the contour layer stops paying for new shapes, and an early t_c is good.
- LP_i(end) is the interval layer's progress at the last lines, and a positive value is good.

This is also where the maintainer's second listener lives. A first hearing is read on L_c, and a return on L_i.

## A made-up example, by hand
Four lines: C E G E | D F A F | C G E C | C E G C.
- **Steps (semitones):** (+4, +3, −3), (+3, +4, −4), (+7, −3, −4), (+4, +3, −7).
- **Contours:** up-up-down, up-up-down, up-down-down, up-up-down.
- **Contour layer:** 4.75, 1, 4.75, 1 bits, for 11.5 in all. The last new shape comes at line 3, so t_c = 3.
- **Interval layer** (the unit code of JOB_B): 12, 8, 8, 8 bits, for 36 in all. Every line still brings a new step size (−4, then +7, then −7), so the steps are still teaching at the last line.
- **So line 2 is the case this page is about:** it costs 1 bit to the first-hearing listener, who knows its shape, and 8 bits to the returning one, who is learning its steps. Same contour, new intervals: a variation.

Checked by the unit learner script, as well as by hand.

## What it says that our present equations cannot
It splits one melody into two lessons learned at two speeds. That gives a reason why a song can be easy at the first hearing and still deep at the tenth: the variation that costs nothing to the shape-hearer is what the step-hearer learns from. It also gives the second listener, whom the map says only the maintainer's pages treat, a quantity of its own: the interval layer's curve.

## Why it must be so
A contour needs about 1.6 bits a step. An interval among a dozen sizes needs more than twice that. A listener with little time on a first hearing can take in the cheaper code at once and the dearer one only with repetition. That is a fact about any learner with a limited rate (κ, on IDEA_familiar_then_new) facing two codes of different price, so it holds for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. Here it is shown to hold two codes of the same notes, and to fill the cheaper one first.
