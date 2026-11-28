# Round 1: the Geometer (three universal operator families)

Input: notes (onset, duration, MIDI pitch), first 60 notes of a window. All recipes use pitch differences only (key-free) and note order or log-duration ratios (no beats or bars). Check: 3,000 random Hooktheory clips; "R2_old" means how much of a feature a regression on step, unison, mean |interval|, turn, range, note count and 3-gram repetition already explains. Script: /tmp/claude-geo/geo2.py.

**1. Walk shape (path signature, level 2).** Let t = k/(N-1) be note rank and y = pitch z-scored within the window. Write dt, dy for successive differences and (tc, yc) for each point minus the first point.
- `walk_area` = 0.5·Σ(tc·dy − yc·dt). This is the signed Lévy area. It is negative for a rise-then-fall arch and positive for a dip-then-rise.
- `walk_area_pd` is the same calculation on the pair (y, z), where z = z-scored log2 of the IOI (the last note uses its duration), divided by N−1. It asks whether the high notes come before or after the long notes.
- `walk_hurst` = log((R16+1)/(R4+1))/log 4, where Rw is the mean pitch range over sliding w-note windows. Below 0.5, the melody pulls back toward its centre.
- Medians: area −0.11 (56% negative, so a slight lean to arches), hurst 0.45. R2_old is 0.00 for both areas and 0.56 for hurst.
- Universal claim: arches and mean-reverting walks show up across cultures (Huron; Savage et al.).
- Lag-1 interval autocorrelation would just rename turn share (r −0.63, R2 0.66), so leave it out.

**2. Self-symmetry under the group actions.** Take the interval 3-grams g_i.
- `sym_seq` = share of 3-grams that come back ≥3 notes later at a different pitch level (a melodic sequence).
- `sym_inv` = share whose inversion (−g, when −g ≠ g) occurs anywhere.
- `sym_ret` = share whose retrograde (reverse of −g, when different from g) occurs.
- `sym_palin` = corr(pitch, pitch reversed), which measures how mirror-shaped the whole window is.
- Medians: 0, 0.07, 0.17, −0.15. R2_old: 0.28, 0.11, 0.14, 0.02. sym_inv and sym_ret correlate at r 0.6, so keep one.
- Universal claim: repetition under transformation, not only literal repetition. The risk is that sym_seq renames contour repetition (r +0.24). Check by partialling out contour_rep3 and pitch n-gram repetition.

**3. Phrase-to-phrase voice leading.** Cut a phrase wherever IOI ≥ 2× the median IOI, or the rest ≥ the median IOI. Keep phrases of 3 or more notes (89% of clips have 2 or more phrases). For each phrase, take the duration-weighted pitch-class histogram. d(A,B) = Σ|c − median(c)|, where c = cumsum(A−B); this is the earth-mover distance on the 12-step circle.
- `vl_dist` = mean d between successive phrases (median 1.6).
- `vl_tshift` = share of phrase pairs where some nonzero transposition of B cuts d by more than 30% (median 0.5).
- `vl_drift` = |mean pitch change| / (window range + 1) (median 0.16).
- R2_old ≤ 0.15. The strongest link is pitch 3-gram repetition (r −0.33).
- Universal claim: successive phrases move by small "voice-leading" steps (Tymoczko).
- vl_dist and vl_tshift correlate at r 0.73. Test them as a pair, or residualise vl_tshift on vl_dist.

**What these might rename, and how to check.** In the discovery data, residualise each one on the existing grammar and keep it only if the residual standard deviation is at least 0.7 of the raw. walk_hurst may just be range ÷ step size, and vl_dist may be "fewer repeats". The areas and sym_palin look new; their sign depends on direction, so search both signs. Lakh has no key, so the Lakh replication uses all of these as they stand.
