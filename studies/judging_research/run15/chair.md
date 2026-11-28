# Run 15 chair (frozen before any outcome is joined; 28 Nov 2026, about 19:10 ET)

Written by the orchestrator as chair (a live pass; Jason re-keyed it at 18:45 ET: "Key on music is a universal language"; the metre work is retired). Every test below has its PREDICTION.md in experiments/<name>/, committed and pushed before its outcome is joined. The brainstorm (brainstorm.md) and the Skeptic's budget shaped the choice.

## What is counted
Counted outcome tests, K = 6, α = .05/6 = .0083 (z 2.64):
1-3. **search15**: the pooled universal search's three picks, each confirmed once on a new held-out third of artists (both sources).
4. **info_band**: closeness of total information to the universal T* = 100 bits (Listener's law 2 merged with the Inventor's O1), within artist, both sources pooled.
5. **peak_o3**: the form-matched peak score Δ (the Inventor's O3), within artist, both sources pooled.
6. **gap_phrase**: notes a phrase (an engine-gap feature never tested against uptake), within artist, both sources pooled.
A test counts only at power 0.2 or more at α .0083, from SE = 0.011 × √(9,588/N) (R12-4; Lakh's realised SE in run 14 fits the same formula: 0.0151 at N 5,788 against 0.0142 predicted). Below that it is an estimate. Second outcome (the age-adjusted cover rate FIT, Hooktheory songs with a Discogs group): a reading for every outcome test, never counted.

Not counted (no outcome read; verdict by the tolerance written first): **universals15** (six numeric laws on hit melodies, the engine read beside them) and **engine_gap15** (4/4 discriminator, gap list against run 13's, 4/4 cell table, the repeated-notes gate trial).

## Common rules
- Rows: run 04's 9,588 within-artist Hooktheory songs (C11.rows) and run 07's within-artist Lakh songs (C12.lakh_rows, near-duplicate files dropped), artists with 2+ rows carrying the value.
- Pooled model: OLS of z(y_foreign) (z within dataset) on z(x) (z within dataset) with artist fixed effects (artists of the two sources kept apart), each source's own controls (Hooktheory: run 04's block + z(ln_notes) + z(ch_rep); Lakh: run 07's base + the Skeptic's four + 5-year bins + z(ch_rep)), zero outside their source; CR1 by artist. Halves for the pass rule: md5(artist + "run15b") mod 2. Second model: conditional logit of the binary outcome, sign only.
- Pass: counted, p < .0083, the predicted sign, both halves the same sign, the conditional logit the same sign. Killed: counted and the prediction outside β ± 1.96 SE. Otherwise unsettled (counted) or an estimate.
- Universal features only in the search: no tonic-relative, beat-position or bar-table feature.
