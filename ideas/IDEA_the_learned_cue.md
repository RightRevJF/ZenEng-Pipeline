# IDEA_the_learned_cue: a listener learns from the song itself which sign marks its ends (research vectors, fifth field, 24 Dec 14:25 ET)

## The source, and how much of it I read
- **Saffran, Aslin and Newport (1996)**, "Statistical learning by 8-month-old infants", *Science* 274: known to me; not reopened today.
  - After two minutes of a pause-free stream of made-up three-syllable words, infants told the words apart from part-words.
  - The only cue was the transitional probability from syllable to syllable: high inside a word, low across a word's end.
- **Thiessen and Saffran (2003)**, "When cues collide", *Developmental Psychology* 39: abstract and summaries read today (scite, Frontiers 2013, and others).
  - When stress and statistics pointed to different word ends, 9-month-olds followed stress and ignored statistics, while 7-month-olds followed statistics over stress.
  - The authors' reading, statistical bootstrapping: infants first use the cue every language shares, the statistics, to find a store of words, then notice what most of those words have in common (in English, stress on the first syllable), and from then on use that sign.
- **Johnson and Jusczyk (2001)** and **Weiss and colleagues on colliding cues**: summaries.
  - When two cues collide, the stronger one decides the parse.
  - Statistics give a foothold, from which the learner bootstraps to its language's own signs.

## The idea in three plain sentences
A learner who does not know in advance which sign marks the ends of units in this stream can still find some ends the slow way, from which notes follow which, and those few ends are enough to see which quick sign tends to fall on them. From then on it trusts that sign, and finds an end in one note, on first hearing, where the statistics would have needed many repetitions. So the weight a sign carries is not fixed for all songs: each stream teaches it in its first stretch, and the order is fixed, statistics first and the sign after.

## One mathematical object
- **The slow signal:** b_t = 1 if the transitional probability P(x_{t+1} | x_t) is at a local dip at t, else 0 (an end found by statistics).
- **A quick sign** c_t (for example, note t outlasts the median note). Over the stretch heard so far, count n₁₁ (sign and end), n₁₀ (sign, no end), and the totals of ends, N_e, and non-ends, N_n.
- **The learned weight,** with a half count added to each cell:
  - present: w⁺ = ln[ ((n₁₁ + ½)/(N_e + 1)) / ((n₁₀ + ½)/(N_n + 1)) ];
  - absent: w⁻ likewise, from the complementary counts.
- **On new material,** where no statistics exist yet, the log-odds of an end at t = ln(prior odds) + (w⁺ if c_t, else w⁻).

## One made-up example, by hand
- **A first verse of four three-note cells,** A B C A: **1 2 3 | 5 4 6 | 2 6 5 | 1 2 3.** Each cell is fixed inside, so its notes follow each other with probability 1, and any cell can follow any other, with probability 1/3. The dips, and so the ends, fall after notes 3, 6, 9 and 12.
- **Long notes** (two beats) fall on notes 3, 6 and 12, and on note 8, inside C.
  - So the sign is on 3 of the 4 ends and 1 of the 8 non-ends.
  - P(sign | end) = 3.5/5 = 0.70; P(sign | non-end) = 1.5/9 = 0.17.
  - **w⁺ = ln 4.2 = +1.44; w⁻ = ln(0.30/0.83) = −1.02.**
- **A second verse of cells never heard before.** The statistics know nothing yet. Prior odds of an end are 4 : 8, ln = −0.69.
  - On its first long note: −0.69 + 1.44 = +0.74, so **the chance of an end is 0.68**, at once.
  - On a short note: −0.69 − 1.02 = −1.71, a chance of 0.15.
- **The same second verse heard after a first verse whose long notes fell at random** gives w⁺ ≈ 0, and the listener is back to waiting for repetitions.

## Why it must be so
Statistics are a cue every stream carries, but they are slow: an end shows only after the notes on both sides of it have come back several times. A quick sign is read in one note, but which sign it is differs from one stream to the next, so a learner cannot have it ready made. The only way to have both is to learn the quick sign's weight from the ends the statistics have already found, and that can happen only in that order. It is my one cause again, at the level of signs: the listener commits as early as the notes allow, and a learned sign lets the notes allow it earlier.

## What it says that our present equations cannot say
IDEA_evidence_adds weighed the end-signs (long last note, reset, and the rest) by fixed log-odds, with α = 1 set as a choice. This page says where those weights come from: from the song, in its first stretch. Two consequences follow that no fixed weight can give:
- the same long note is worth more in a song whose first verse has tied long notes to ends than in a song where they fell at random;
- a new section of fresh notes is grouped on first hearing exactly when it keeps the sign the first verse taught.

It joins test songs' learner (the slow statistics are that learner's surprise dips) and my own JOB_B load, which falls sooner once a sign is learned.
