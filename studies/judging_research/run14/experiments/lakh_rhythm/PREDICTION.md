# lakh_rhythm: run 13's lead on a second source (counted if powered; K = 4, α .0125)
Measure (frozen): FORM13 = z(rhythm_rep2) − z(step_share), z within Lakh, from the Lakh skyline melody (lakh14.py: highest pitch of tracks 1, 2, 4 at each 16th; a run of one pitch is a note; 8-bar windows; mean over windows and files). Readings: rhythm_rep2 alone; rhythm_rep3.
Songs: run 07's within-artist Lakh songs (seen for chord measures, the bass coupling, and run 12's skyline measures; never rhythm repetition).
Outcome and model: y_foreign (run 07's table, via common12.load_lakh), OLS of z(y) on z(FORM13) with artist fixed effects and the Lakh controls (ln_chg, V, ln_bars, LNEV, NPB, ACT, NFILES and five-year year bins: common12.lakh_controls), CR1 by artist; halves md5(artist) mod 2; conditional logit sign.
Prediction: +0.03 (Hooktheory: +0.055 found, +0.017 confirmed; pooled about +0.035, shrunk).
Rules: pass p < .0125, positive, both halves positive, logit positive; killed if +0.03 lies outside β ± 1.96 SE. Power before the join: run 12's Lakh SE (0.021) gives about 0.14 at +0.03: an ESTIMATE unless the printed SE on these rows says otherwise; written down now so the low power is not discovered after.
Caveat: the skyline is not the sung melody (accompaniment tops it at times), and merged repeated notes thin rhythm figures.
