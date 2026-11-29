# chant16: are repeated notes that chant on an even pulse taken up more? (counted)

Written before any outcome is read this pass. Rules: ../../chair.md. From the Listener's Law 1 merged with the Geometer's rp_ioi_same (brainstorm.md).

**Measure (per 8-bar window of features13.window, notes (on, dur, pitch) in beats, sorted by onset):** IOI of step i = on[i+1] − on[i]. U = the IOIs of steps with pitch[i+1] == pitch[i], in order; V = the IOIs of all other steps, in order. su = number of k with U[k+1] equal to U[k] (relative tolerance 1e-5); sv the same for V.
chant = (su + 1) / (max(len U − 1, 0) + 2) − (sv + 1) / (max(len V − 1, 0) + 2).
Song value: Hooktheory, the window-note-weighted mean over its 4/4 within-artist clips; Lakh, the mean over 8-bar skyline windows (32 beats, 12+ notes) and kept files, as geo15. Every window has a value (no song is dropped for having few repeats).
Controls (z within source): unison_share (the song's value as in run 15), npb = notes per beat (window notes / 32, song mean), beat_sec (Hooktheory: median clip beat period; Lakh: 60 / the file's median tempo).

**Rows:** all within-artist rows of both sources with chant, npb and beat_sec finite (about 14,300).
**Prediction:** β = +0.02 per SD. SE ≈ 0.011 × √(9,588/N) ≈ 0.0090; power at α .00714 about 0.32: counted.
**Pass:** p < .00714, β > 0, both halves positive, the conditional logit positive where it converges, AND Hooktheory alone positive (the Skeptic: Lakh skylines follow the band's top line). **Killed:** +0.02 outside β ± 1.96 SE. Otherwise unsettled.
**Readings:** each source alone; the first term alone (rp_ioi_same, same controls); without the three extra controls; FIT.
**What it cannot say:** the songs are seen; chant has never met an outcome.
