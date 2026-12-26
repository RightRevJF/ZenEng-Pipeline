# IDEA: familiar, then new (test songs, 24 Dec; second field)

## Source, and how much was read
- Hunter and Ames (1988), the multifactor model of infant preference. Read as described in the ManyBabies 5 preregistration and in two summaries (DePaolis and others 2016; a 2013 review on familiarity preference). The original chapter was not read.
- The large ManyBabies 5 test of the model is a registered study. Its result was not read.

## The idea in three plain sentences
When a thing is shown again and again, an infant first prefers it to something new. Only once the thing is well encoded does the preference turn to novelty, and the more complex the thing, the longer the turn takes. A listener therefore has a state at every moment: still wanting the familiar, or now wanting the new. A song is in step with its listener when it repeats while the listener still wants the familiar, and brings something new just when the old has been taken in. So a richer figure has earned more repeats than a plain one before it is left.

## The mathematical object
For each figure f, let b_f be its cost on first hearing (bits) and n_f the times it has been heard. Its **encoding** is

  ε_f = min(1, n_f · κ / b_f),

the share of the figure taken in, where κ is the bits a hearing can take in (a listener constant). The listener wants the familiar while ε_f < 1 and the new once ε_f = 1.

At each line the song either repeats the current figure or brings a new one. The **in-step share** is

  I = (lines whose choice matches the listener's state) / (lines with a choice).

From the same formula, a figure needs about **n*_f = b_f / κ hearings**: repeats scale with content.

## A made-up example, by hand
Take κ = 4 bits a hearing. X is a plain figure of 8 bits, so n* = 2. Y is a rich figure of 16 bits, so n* = 4.

| Song | Lines | Choices from line 2 on | I |
|---|---|---|---|
| In step | X X Y Y Y Y | X again (1 < 2 ✓), Y new (2 ≥ 2 ✓), Y again three times (1, 2, 3 < 4 ✓✓✓) | 5/5 |
| Plain figure overstayed | X X X X Y Y | ✓, again when new is wanted ✗, ✗, Y new ✓, Y again ✓ | 3/5 |
| Rich figure left too soon (Z and W also 16 bits) | X X Y Z Z W | ✓, ✓, Z new while Y is at 1 of 4 ✗, Z again ✓, W new while Z is at 2 ✗ | 3/5 |

## What it says that our present equations cannot
It says how many times a thing should come round, and that the answer is not a constant but the figure's own content divided by the listener's rate. A plain hook earns fewer repeats than a rich one. It also says that leaving a figure too soon is the same kind of fault as staying too long: both put the song out of step with what the listener is ready for.

## Why it must be so
A learner that has not yet taken a thing in gains most from meeting it again. A learner that has taken it in gains nothing more from it, and gains only from something new. The turning point is set by how much there was to take in and how fast it takes in. These are facts about any learner with a finite rate, which is why infants show them with shapes and faces as well as sounds. So they hold for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. Here its rate of taking in, κ, is given a name, and the song is read for whether it moves on at that rate.
