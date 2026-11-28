# peak_o3: a song as a peak, with repetition cancelled by a form-matched control (the Inventor's O3)

Written before any outcome is joined. The objective never reads covers.

**Melody.** A song's first 60 notes (at least 12; notes15.json; the engine: each build's first 60 notes). Symbols per step k ≥ 1: (interval p_k − p_{k−1} clipped to ±12, duration ratio round(2·log2(d_k/d_{k−1}))/2 clipped to ±3).

**Objective f.** Mean log2 P(symbol | previous two) under an order-2 Witten-Bell model with backoff to order 1 and 0 (add-one at order 0 over the symbol alphabet), trained WITHIN each source on the songs of the other 4 of 5 artist folds (fold = md5(artist + "run15f") mod 5), on the training songs' first 60 notes. Engine builds are scored with the model trained on all Hooktheory songs.

**Neighbourhood.** Every one-note pitch edit (±1, ±2 semitones) and every swap of two adjacent durations. p = share of neighbours with f strictly lower than the original's, ties counted half.

**Control (cancels repetition).** A greedy parse marks each symbol as copied (inside a run of 2+ symbols equal to an earlier run, no overlap) with its source, or free. Ten surrogates (seeded by the song id): the free intervals are permuted among the free places, then the free duration ratios separately, then every copied place is refilled from its source; the melody is rebuilt from the first note. Δ = p(real) − mean p(surrogates).

**Predictions.** (a) Notes only, not counted: the median Δ of real Hooktheory songs exceeds the engine's median Δ by at least 8 percentile points (the Inventor: +8). Readings: Lakh's median Δ; time's arrow (share of melodies whose forward f beats their retrograde's: hits 62%, engine 55% predicted). (b) Counted: within artist, the pooled model of chair.md with x = Δ: **β = +0.03 per SD**. Pass: p < .0083, β > 0, both halves, conditional logit positive. Killed: +0.03 outside β ± 1.96 SE. Readings: each source alone; FIT.
