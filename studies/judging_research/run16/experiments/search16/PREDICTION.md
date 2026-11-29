# search16: the pooled universal search, with the repeat-geometry, Z12-Fourier, phase and barcode operators; confirmed once on the run 16 third

Written before any outcome is read this pass. Counted in K (= 7, α .00714); by power they are expected to be estimates (chair.md).

**Rows.** As run 15 (common15.tables(), song means over 4/4 clips' 8-bar windows for Hooktheory, skyline windows for Lakh), plus this pass's family (geo16.py) joined by clip key / Lakh key. Held-out third: md5(artist + "run16") mod 3 == 0. Discovery: the other two thirds, both sources pooled.

**Grammar (58 features, key-free and metre-free).** Run 15's 47 (common15.UNIV) plus this pass's operator family (geo16.py; recipes on an 8-bar window, notes (on, dur, pitch) sorted by onset, N notes):
- **Z12 Fourier magnitudes** z12_1 … z12_6: h = duration-weighted pitch-class histogram (pitch mod 12), normalised to sum 1; F = FFT_12(h); z12_k = |F[k]|. Unchanged by transposition.
- **Fifths-circle phase drift** fz_drift5: m = N // 2; Fa, Fb = F of notes [0, m) and [m, N); fz_drift5 = circular distance of angle(Fa[5]) and angle(Fb[5]) divided by π (0 to 1); NaN if |Fa[5]| or |Fb[5]| < 1e-9. Unchanged by transposition (both phases turn by the same angle).
- **Contour barcode** ph_jitter: x = pitches with consecutive repeats merged; bars = the finite 0-dimensional sublevel persistence of x (union-find in value order; when two basins merge the one with the higher minimum dies, bar = current value − its minimum; zero bars dropped); ph_jitter = sum of bars under 3 semitones / sum of all bars (0 if no bars).
- **Repeat geometry** (add-one shares, so every window has a value): U = IOIs (on[i+1] − on[i]) of steps with equal pitch, in order; rp_ioi_same = (count of k with U[k+1] ≈ U[k] (numpy isclose) + 1) / (max(len U − 1, 0) + 2). Runs = maximal i..j (j > i) of one pitch: rp_end_long = (count of runs with dur[j] > median(dur[i..j−1]) + 1) / (runs + 2); rp_exit_step = (count of runs with j + 1 < N and |p[j+1] − p[j]| ≤ 2 + 1) / (runs with j + 1 < N + 2).
Song value: Hooktheory, the window-note-weighted mean over its 4/4 within-artist clips; Lakh, the mean over 8-bar skyline windows (32 beats, 12+ notes) and kept files (as geo15). The chant score (chant16) is NOT in the grammar: it is tested on its own.
Candidates: each feature and each pairwise z-difference: 58 + 1,653 = 1,711.

**Notes-side gates (as run 15):** coverage (at least 2,000 finite discovery rows); clip stability (Spearman of clip 1 against clip 2 at least 0.20, Hooktheory discovery songs with 2+ clips); renaming: |Spearman| under 0.70 with REP, ch_rep and ln_notes (Hooktheory discovery rows) and with REP_L, ch_rep and LNEV (Lakh discovery rows); not in formulas_ledger.json and |Spearman| under 0.90 with every ledger formula (pooled discovery rows, where computable).

**Discovery** (reads the discovery rows' outcome only): the pooled model of chair.md for each gated candidate; selection = the top three by p, mutually |Spearman| under 0.70 (pooled discovery rows). Printed: how many at p < .001 and < .01 against the number expected by chance. selected.json committed and pushed before the held-out third is read.

**Confirmation** (once, the run 16 third, both sources pooled): prediction = half the discovery β, same sign; power from SE = 0.011 × √(9,588/N_held); counted at power ≥ 0.2 at α .00714. Pass: p < .00714, sign, both halves (md5(artist + "run16b") mod 2), conditional logit sign. Killed: prediction outside the 95% range. Readings: each source alone; FIT. Every pick goes into formulas_ledger.json with its split; all confirmations on seen songs are leads at most.
