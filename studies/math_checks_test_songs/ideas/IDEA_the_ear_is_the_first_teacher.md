# IDEA: the ear is the first teacher (test songs, 24 Dec; fourth field)

## Source, and how much was read
- Loui, Wessel and Hudson Kam, "Humans rapidly learn grammatical structure in a new musical scale" (Music Perception 27, 2010): the abstract.
- Loui's dissertation summary pages: the finding that a warped, inharmonic version of the scale was learned as well.
- Loui, "New music system reveals spectral contribution to statistical learning" (NSF repository copy): the abstract.
- Griffiths and Kalish 2007: as on IDEA_the_chain_from_noise.

## The idea in three plain sentences
After half an hour of hearing melodies in a scale they had never met, people recognised them, generalised the grammar to new melodies and came to prefer them. Grammar was learned even when the scale was warped to be inharmonic, but how well the scale's own pitches were learned depended on the sounds' spectra. So a listener starts with two codes: the ear's fixed code for pitch (IDEA_one_note_or_two), which holds before any song is heard, and the learned code that grows with every note. The ear's code is the learner's first knowledge, K₀. Passed down through chains of learners, music drifts toward what the ear already finds cheap.

## The mathematical object
In JOB_B, a new event cost a flat 4 bits. Now the first hearing of a pitch event e against the reference r already held costs

  c(e | K₀) = a + h(e, r)   bits,

where h is the harmonic height of IDEA_one_note_or_two and a is a constant for the rhythm part. Learning then lowers the cost of e as before, whatever its height.

In the chain T of IDEA_the_chain_from_noise, any interval the learner cannot hold is replaced by the nearest one it can hold cheaply. By Griffiths and Kalish, the chain then comes to rest on the ear's prior, π(e) ∝ 2^(−h(e)).

## A made-up example, by hand
Eight random intervals above a held reference (in semitones): 1, 6, 11, 2, 8, 3, 10, 4.
- Their heights are 7.71, 5.13, 6.91, 6.17, 5.32, 4.91, 5.49 and 4.32, a mean of **5.75 bits**.

One passing, with the learner holding only intervals of height ≤ 5 bits and replacing each other interval by the nearest one it holds (ties going to the lower height):
- 1 → 0, 6 → 7, 11 → 12, 2 → 3, 8 → 7 and 10 → 9. The intervals 3 and 4 stay.
- The result is 0, 7, 12, 3, 7, 3, 9, 4: unison, fifth, octave, minor third, fifth, minor third, major sixth and major third.
- Mean height **3.03 bits**. A second passing changes nothing.

From noise, in one generation, the chain has come to the fifth, the octave and the triad's thirds: the ear's cheap intervals.

## What it says that our present equations cannot
It puts pitch into the learner's curve at the right place, as the starting knowledge, not as a rule about songs. A song whose new material is harmonically cheap costs less at its first hearing (IDEA_the_first_line_teaches_slowly), even before anything is learned. It also explains why the intervals of many cultures' music lean the same way, without copying any of it: chains of learners that share an ear come to rest where the ear is.

## Why it must be so
Every listener comes to a song with an ear already built, and an ear that groups harmonics will find some intervals cheaper than others before it learns anything. A learner who learns from other learners copies best what costs it least, so over a chain the cheap intervals survive and the dear ones are worn into cheap ones. Grammar can be learned on any pitches, which is why the learned code and the ear's code are two codes, not one. Both facts hold for any listener of this kind, and so for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. Its knowledge now starts from the ear, K₀, rather than from nothing. That is the one place where pitch enters this system.
