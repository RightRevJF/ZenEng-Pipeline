# IDEA: the first line teaches slowly (test songs, 24 Dec; second field)

## Source, and how much was read
- Kidd, Piantadosi and Aslin, "The Goldilocks effect: human infants allocate attention to visual sequences that are neither too simple nor too complex" (PLoS ONE 7, 2012). Read the methods and results in summary through the fetch tool: the ideal learner, the stimuli, the hazard model and its coefficients.

## The idea in three plain sentences
Infants of seven and eight months watched sequences of objects appear, and an ideal learner reckoned the surprise of each event. Infants were most likely to look away when the surprise was very low or very high, and stayed with events near a middle rate (about 1.25 bits in the first study). A listener, then, leaves at a rate set by how far each note's surprise is from that middle, which makes the opening the most dangerous place in a song: there the listener knows nothing, so every note is at its most surprising.

## The mathematical object
Let x_t be the surprise of note t, in bits, under the growing learner. The **hazard of leaving** has the shape the paper fitted:

  h(x) = h₀ · exp(β (x − x*)²),

with x* near 1.25 bits and β near 0.27 per bit², the paper's squared term in its second study. The **reading** is the chance a listener is still there at the end:

  P_stay = Π_t (1 − h(x_t)).

## A made-up example, by hand
Reckoned per line from the unit costs of JOB_B, with h₀ = 0.05 per line (rough), and four notes to a line.
- **The JOB_B song** (16, 10, 12, 7, 1, 5, 1, 3 bits a line) is 4, 2.5, 3, 1.75, 0.25, 1.25, 0.25 and 0.75 bits a note. Hazards are 0.385, 0.076, 0.114, 0.053, 0.065, 0.050, 0.065 and 0.053. P_stay ≈ **0.37**.
- **Noise** has 4 bits a note in every line, so the hazard is 0.385 every line. P_stay ≈ **0.02**.
- **The opening line alone** accounts for most of what any song loses. Line 1 is "abcd", four new events at 4 bits a note, with hazard 0.385. Opened instead with "abab" (4 + 4 + 2 + 2 = 12 bits, 3 bits a note), the hazard is 0.114. Opened with "aaab" (4 + 2 + 2 + 4 = 12 bits), it is the same 0.114.
- So an opening that repeats inside itself loses about a third as many listeners as one that spends its whole alphabet at once.

## What it says that our present equations cannot
It gives the opening a law of its own: the first line must teach at the rate a listener can take. That means few distinct events, with repetition inside the line. A song may grow rich later, once the learner can afford it. Our equations read the opening like any other line.

## Why it must be so
A learner with finite resources wastes them on what it already knows and on what it cannot learn. So any such learner, an infant or an adult, should turn away from both. The paper's infants did so with plain shapes and no music. At the opening of anything, a listener knows nothing, so every new event is at its dearest. That is a fact about a learner with an empty memory, and it holds for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. This page adds the cost of keeping its attention, which is lowest where its learning runs at a middle rate.
