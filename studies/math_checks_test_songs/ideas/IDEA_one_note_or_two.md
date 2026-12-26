# IDEA: one note or two (test songs, 24 Dec; fourth field: how an ear comes to hear pitch relations)

## Source, and how much was read
- McDermott, Lehr and Oxenham, "Individual differences reveal the basis of consonance" (Current Biology 20, 2010). Read the abstract, the summary and the authors' stimulus pages.
- Cousineau, McDermott and Peretz 2012 (PNAS) and Bones and others 2014 (Neuropsychologia): abstracts only.
- The ratios and the table below are my own arithmetic, checked by a few lines of code.
- This is written to join formulas' IDEA_the_place (how a listener finds where a pitch stands in a scale), not to repeat it: that page is about the scale; this one is about a pair of notes.

## The idea in three plain sentences
A single musical note is many frequencies that the ear binds into one thing because they are all whole multiples of one fundamental. People who most prefer such harmonic sounds over inharmonic ones are the same people who most prefer consonant intervals to dissonant ones, while the beating that was long blamed for dissonance does not predict it. An interval whose combined frequencies nearly fit one harmonic series is therefore nearly one note to the ear. It takes less room in a small memory than two notes do, and the price of an interval to a listener can be counted from its ratio alone.

## The mathematical object
For an interval approximated, within the ear's tolerance, by the ratio p/q in lowest terms, its **harmonic height** is

  h(p/q) = log₂(p · q)   bits.

This is the size of the common harmonic series the two notes must be fitted to. The interval's **slot cost** in IDEA_four_slots is then

  slots(p/q) = 1 + σ(h − θ),

with σ a smooth step from 0 to 1 and θ a listener's fusion threshold. A low interval binds into nearly one slot, and a high one takes two.

Heights of the twelve equal-tempered intervals, taking the lowest ratio within 20 cents:

| Interval | Ratio | h (bits) | | Interval | Ratio | h (bits) |
|---|---|---|---|---|---|---|
| octave | 2/1 | 1.00 | | tritone | 7/5 | 5.13 |
| fifth | 3/2 | 2.58 | | minor sixth | 8/5 | 5.32 |
| fourth | 4/3 | 3.58 | | minor seventh | 9/5 | 5.49 |
| major sixth | 5/3 | 3.91 | | major second | 9/8 | 6.17 |
| major third | 5/4 | 4.32 | | major seventh | 15/8 | 6.91 |
| minor third | 6/5 | 4.91 | | minor second | 15/14 | 7.71 |

## A made-up example, by hand
Three four-note lines over a held C. Each line's cost is the mean height of its notes against the C, over notes 2 to 4.
- **C G C G:** (2.58 + 0 + 2.58) / 3 = **1.72 bits**.
- **C F♯ C F♯:** (5.13 + 0 + 5.13) / 3 = **3.42 bits**.
- **C D E C:** (6.17 + 4.32 + 0) / 3 = **3.50 bits**.

Held together as chords:
- **C E G** (5 : 4 and 3 : 2 over C) sits on one series, 4 : 5 : 6. Its heights against C are 4.32 and 2.58, so it is nearly one slot.
- **C C♯ D** has heights 7.71 and 6.17, so it takes nearly three.

## What it says that our present equations cannot
Every one of our quantities would read a drum pattern the same as a tune. This page gives pitch a cost of its own, from the ratio of two frequencies and nothing else. It also says why that cost belongs to memory: an interval that fits one harmonic series is held as one thing, not two.

## Why it must be so
Any ear that must pull separate sound sources out of a mixture has to group frequencies that belong together. Frequencies that are whole multiples of one fundamental are almost always one source. So the ear binds them, and two notes whose frequencies share a low series are bound nearly as one. That is a fact about hearing harmonic sounds in a world of mixed sources, found here without any music in the test sounds. So it holds for music not yet written. Training strengthens the preference, as the study found, but the grouping is in the ear first.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. Here the memory's unit, the slot, is shown to be cheaper for some pairs of pitches than for others, and the cheapness is set by the ear before any learning begins.
