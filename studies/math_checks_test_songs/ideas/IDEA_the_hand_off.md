# IDEA: the hand-off (test songs, 23 Dec)

## Source, and how much was read
- Oudeyer, Kaplan and Hafner, "Intrinsic motivation systems for autonomous mental development" (IEEE Trans. Evol. Comp. 11, 2007). Read about three quarters of the full open copy: the mechanism (Intelligent Adaptive Curiosity), its regions and its Playground results. The equations' symbols were lost in the copy, so the formula below is rebuilt from the text.

## The idea in three plain sentences
The curious robot splits its world into regions, keeps a separate predictor for each, and goes wherever its error is falling fastest. It never compares raw error across different regions, and so it moves through a sequence of stages: looking, then biting at random, then bashing, then aiming at the objects. A song is heard the same way, as several regions (the pitch line, the rhythm, the chords, the line lengths), and it holds a listener as long as some region is still being learned, handing the learning on to another region as each one is mastered.

## The mathematical object
For each region r, let e_r(t) be the listener's prediction error on that region at time t. The region's learning progress is the fall in its own error over a recent window w:

  LP_r(t) = ē_r(t − w) − ē_r(t),   with ē_r the error averaged over the window.

The song's teaching edge at time t is the largest of these, A(t) = max_r LP_r(t). The reading is the share of the song in which some region is still teaching, with a hand-off counted whenever the region that gives A(t) changes:

  H = (1/T) · |{ t : A(t) > ε }|,   hand-offs = number of changes of argmax_r LP_r(t).

## A made-up example, by hand
Both songs are 32 bars, with the regions rhythm (R), pitch line (P) and chords (C). In each, a region is learned over 8 bars of fresh material and then stays learned.
- **All at once:** R, P and C are all new in bars 1 to 8, and bars 9 to 32 repeat them. A(t) > 0 only in bars 1 to 8, so H = 8/32 = 0.25, with no hand-off.
- **Relay:**
  - R is new in bars 1 to 8.
  - P is new in bars 5 to 16, over the learned rhythm.
  - C is new in bars 17 to 24, a chorus whose chords are fresh.
  - The second verse's pitch line changes its last 4 bars, 29 to 32.
  - A(t) > 0 in bars 1 to 24 and 29 to 32, so H = 28/32 = 0.88, with hand-offs R → P → C → P.
- **A loop:** H = 4/32 at most.
- **Noise:** no region's error ever falls, so H = 0.

## What it says that our present equations cannot
Our equations add up what a song does in pitch, chords and rhythm as if those were one budget. This says the dimensions take turns. The same material, all revealed at once, gives the listener less than when it is revealed one region at a time. That is a statement about the timing of the regions relative to one another, which a sum over regions cannot make.

## Why it must be so
Any learner's error on a source that stays the same falls and levels off: learning curves flatten. So no single region can keep a listener learning for long. The only way to keep the learning edge above zero for a whole song is for a new region to open as an old one closes. This follows from learning curves flattening, whatever the style, so it holds for music not yet written. Oudeyer's finding that raw error must not be compared across regions gives the second half: each region must be read against its own past, or a jump between regions would look like learning when it is not.

## The one cause (rule 11)
The same as on IDEA_progress_to_the_end: a listener with finite memory whose knowledge only grows. This page reads that listener's curve L(t) split by region, and asks how the regions share out its slope.
