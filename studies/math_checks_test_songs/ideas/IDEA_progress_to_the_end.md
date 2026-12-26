# IDEA: progress to the end (test songs, 23 Dec, at the writer's word 18:10)

Field, taken because no window holds it: **machines that learn for their own sake** (artificial curiosity, compression, learning theory). The three pages here are one family: a song read as a lesson for a small learner whose knowledge only grows.

## Source, and how much was read
- Schmidhuber, "Driven by compression progress" (arXiv 0812.4360, 2009). Read in part: the abstract and sections 2.3, 2.4, 2.6 and 2.11 (music), through the ar5iv copy. Not read: the formal appendix, past the point where the copy was cut off.
- Oudeyer, Kaplan and Hafner, "Intrinsic motivation systems for autonomous mental development" (IEEE Trans. Evol. Comp. 11, 2007). Read the abstract and summary only.

## The idea in three plain sentences
A listener is a small learner that gets better at predicting the song while it plays. What holds the ear is not how predictable the song is, but how much better at predicting it the learner is still getting. A great song keeps handing the learner new material it can learn, right up to the last line, while a loop teaches everything in its first bars and noise teaches nothing at all.

## The mathematical object
Let the learner's knowledge after line k be K_k, which only grows. Let c(x | K) be the bits it needs to code line x given knowledge K. The **learning progress** on line k is what the learner gained from the line just before it, measured on this line:

  LP_k = c(x_k | K_{k−2}) − c(x_k | K_{k−1}).

The song's reading weights progress by how late it comes:

  S = Σ_k LP_k · (k / n),   n = number of lines.

This is Schmidhuber's interestingness (the time derivative of compressibility), read along the song rather than at its end.

## A made-up example, by hand
Toy learner: an unknown note costs 4 bits; a known note out of context costs 2; a whole earlier line used as an opening chunk costs 1.

| Song (6 lines) | Cost per line | Progress events | S |
|---|---|---|---|
| Loop: ab ab ab ab ab ab | 8, 1, 1, 1, 1, 1 | 7 bits at line 2 | 7 · 2/6 = 2.3 |
| Noise: ab cd ef gh ij kl | 8, 8, 8, 8, 8, 8 | none | 0 |
| Building: ab ab abcd abcd abcdef abcdef | 8, 1, 9, 1, 9, 1 | 7 at line 2, 8 at line 4, 8 at line 6 | 2.3 + 5.3 + 8.0 = 15.7 |

The loop is the most compressible of the three and reads low. Noise is the most surprising and reads zero. The building song reads highest, because its learner is still gaining at the last line.

## What it says that our present equations cannot
Our equations read what a song holds and how it resembles itself. None of them carries a learner whose knowledge only grows. So none can say that a song is good because the listener is still learning at the end. They also cannot say why the most compressible song and the most surprising song can both be dull, for the same reason.

## Why it must be so
Anything heard in time is heard by a listener with finite memory that must predict, or else it pays full price for every note. Bits the listener can never learn to predict carry nothing it can keep, and bits it already predicts carry nothing new. So the only part of a song that changes the listener is the part that improves its prediction. That is compression progress, and it holds for any listener that learns, whatever the style or the century of the music. A song read as finished at its last line has given that progress for its whole length, or it has not.

## The one cause under all three pages (rule 11)
The listener is a learner with finite memory whose knowledge only grows. All three pages read one curve: L(t), the bits that learner has spent by time t.
- This page reads how steep the curve still is near the end.
- IDEA_the_order_teaches reads how the curve depends on the order of the lines.
- IDEA_how_much_it_teaches reads the part of the curve that does not grow in step with the song.
