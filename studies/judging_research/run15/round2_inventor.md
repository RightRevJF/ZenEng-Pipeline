# Round 2, the Inventor

**I accept all five points.**
- **Power:** d stays +0.03 (likely null); I won't inflate it.
- **O1:** merge it into Law 2.
- **O2:** drop it.
- **O3:** apply both fixes.
- **Time's arrow:** a reading only.

**O3 recipe.**
1. Take the first 60 notes (at least 12).
2. Symbol per step: interval (±12 clip) × round(2·log2 duration ratio)/2.
3. Model: order-2 Witten-Bell with backoff, trained within each source, scored from the other 4 of 5 artist folds.
4. f = mean log2 P(symbol | previous two).
5. p = share of the brief's neighbours scoring worse (ties half).
6. Ten surrogates (seeded by song ID): an LZ parse marks copies of 2 or more symbols. Shuffle free pitches, then free durations, then re-copy.
7. Δ = p(real) − mean p(surrogates), within artist, with ln_notes and ch_rep partialled out.

**Predictions:** real **+8 points** above the engine; uptake **d = +0.03**.
