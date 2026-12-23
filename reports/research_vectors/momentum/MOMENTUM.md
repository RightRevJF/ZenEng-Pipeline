# Does the set's memory law give momentum? (research vectors, 23 Dec 08:40 ET; derivation only, nothing read)
**The question** (the maintainer, 22 Dec 09:04, from Nguyen and Yildirim 2024): on real listeners, note-to-note momentum (inertia, carrying on in the direction of the last step) is the most predictive force. Our set has no momentum term. Does one follow from the set's own memory law?

**1. The memory law, used as an expectation, gives regression to the remembered mean, not momentum.**
- A listener who expects the fade-weighted remembered mean, m(t) = Σ k(age)·x / Σ k(age) with k(a) = (a/H+1)^(−1/2), expects the next note to move toward m. It expects the melody to carry on only when it is already moving toward m. After a step away from m, it expects a turn.
- That is von Hippel and Huron's account of post-skip reversal (Music Perception 18, 2000): reversal after a leap is regression to the mean of the tessitura, not a rule about leaps.
- So the law gives one of Larson's forces, gravity, measured from the remembered middle rather than from above, with no arrow put in by hand. It does not give inertia.

**2. The same law on the stream of steps gives almost no momentum.**
- Apply it to the steps: E[next step] = Σ k·Δ / Σ k. With H = 4 s and the set's fade over 32 s, the last step holds:
  - 0.016 of that memory at notes 0.25 s apart; 0.031 at 0.5 s; 0.061 at 1 s.
  - The last four steps together hold 0.06, 0.11 and 0.21.
- The fade is long-tailed, so the remembered mean of steps is the net drift over half a minute, close to zero in a tonal tune. **Inertia from the set's own memory is a few percent of a force.**
- Momentum needs a second, short memory, a span of about one or two notes. The set has one span, H. A second would be a new constant, unless it can be derived (for example, from the note scale of the ladder).

**3. A prediction that separates the two, from the notes alone, for verification only:**
- Condition each step on two things: its direction, and whether it moves toward or away from the remembered mean.
- **Momentum says** the next step carries on in the same direction either way.
- **The memory law says** it carries on when moving toward the mean, and turns when moving away.
- Nguyen and Yildirim fit 45 *openings*. In an opening the remembered mean is the first few notes, and a rising opening is mostly moving away from it. That is where the two disagree most, and where inertia won. So their result counts against regression alone, if it holds beyond openings.
- A public-domain corpus could decide this, once a rule file allows the reading.

**What it means for the set:** our memory law already holds gravity, in its best-attested form (regression to the mean). It holds no inertia. If inertia is real beyond openings, the set needs a second time scale, and that is a real gap, not a constant to tune.
