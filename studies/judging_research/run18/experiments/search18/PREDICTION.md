# search18 (written before any outcome is joined)

A copy of run 17's search17 (search.py) on run 18's grammar and split.
- **Rows:** chair.md's pooled within-artist table (Hooktheory 4/4 songs + Lakh skylines). Discovery: artists with md5(artist + "run18") mod 3 != 0 (9,673 rows); held-out third: == 0 (4,824 rows), recorded in formulas_ledger.json.
- **Grammar (UNIV18, 67 features):** run 17's UNIV17 plus this pass's family (geo18.py): **near misses** nm_near, nm_near4 (the Geometer: figures that return with one note nudged by 1-2 semitones), the Inventor's peak scores **R1 (ROOM)** and **LOCK**, and the paper's two interval measures **nz_abs_int** (mean non-zero |interval|) and **leap7** (share over 7 semitones). Candidates: each feature and each difference of two (2,278).
- **Gates (notes only, already run, no outcome):** coverage ≥ 2,000 discovery rows; clip-to-clip stability ≥ 0.20; |Spearman| < 0.70 with REP, ch_rep and ln_notes in each source; not in formulas_ledger.json and |ρ| < 0.90 with every ledger formula. 1,171 pass (stability stops 1,076).
- **Discovery** (outcome of discovery rows only): the pooled model on each candidate; top three by p, mutually |ρ| < 0.70. **selected.json is committed and pushed before the held-out third is read.**
- **Confirmation:** prediction = half the discovery estimate, same sign. A pick counts only if its power is at least 0.2 at .05/5 (written into selected.json; K = 2 + counted picks). Pass: p < .05/K, both halves and the logit agreeing. Killed: prediction outside β ± 1.96 SE (counted picks); otherwise estimates. FIT reading.
- **Expected by chance:** about 1.2 formulas at p < .001 and 11.7 at p < .01.
