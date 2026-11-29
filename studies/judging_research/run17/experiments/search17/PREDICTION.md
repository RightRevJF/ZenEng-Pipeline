# search17: the pooled universal search, with the pitch-transition graph and the 1/f slope; confirmed once on the run 17 third

Written before any outcome is read this pass. A copy of search16 (run16/experiments/search16/PREDICTION.md) except as marked.

**Rows.** common17.tables(): run 16's pooled table (Hooktheory song means over 4/4 clips' 8-bar windows; Lakh skyline windows) plus geo17. **Held-out third: md5(artist + "run17") mod 3 == 0.** Discovery: the other two thirds, both sources pooled. Said plainly: these discovery rows overlap runs 15 and 16's discovery rows heavily.

**Grammar (61 features, key-free and metre-free).** Run 16's 58 (UNIV16) plus this pass's operator family (geo17.py, the Geometer's recipes):
- gr_recip: the share of moves between two different pitches whose reverse move also occurs in the window (the line shuttling back and forth on one edge of its pitch graph).
- gr_cyc: independent loops in the undirected pitch graph, per pitch ((edges − pitches + 1) / pitches).
- sp_beta: minus the log-log slope of the power spectrum of the pitch sequence over note index (1/f slope: high = slow drifts that travel, low = noise-like wiggle).
Candidates: each feature and each pairwise z-difference: 61 + 1,830 = 1,891.

**Gates, discovery, selection:** as search16 (coverage 2,000; clip stability 0.20; |Spearman| under 0.70 with REP, ch_rep, ln_notes / REP_L, ch_rep, LNEV; not in formulas_ledger.json, |Spearman| under 0.90 with every ledger formula; top three by p, mutually under 0.70). selected.json committed and pushed before the held-out third is read; it also records K.

**K (chair.md).** A pick is counted only if its power is at least 0.2 at .05/5 (prediction = half its discovery β; SE 0.011 × √(9,588/N_held)). K = 2 + counted picks.

**Confirmation:** prediction half the discovery β, same sign; pass at p < .05/K with both halves (md5(artist + "run17b") mod 2) and the conditional logit agreeing; killed if the prediction lies outside the 95% range (counted picks only; uncounted picks are estimates). Readings: each source alone; FIT. Every pick goes into formulas_ledger.json with its split.
