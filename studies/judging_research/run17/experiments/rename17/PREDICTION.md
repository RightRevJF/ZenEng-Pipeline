# rename17: do repeated notes add anything to pitch-class information? (counted)

Written before any outcome is read this pass; frozen by run 16's first principles (section 5), restated here unchanged except where marked.

**Question.** Run 16's passed lead, "repeated notes minus information a note", went to −0.008 once pitch variety and tempo were held. Is the share of repeated notes (unison_share: steps that stay on the same pitch) a finding of its own, or only pitch-class information under another name?

**Rows.** All within-artist songs of both sources with a beat time and a value (common17.tables(); about 12,200 within artist). Every row has met the outcome before; every row sat in a discovery set that picked unison_share (the Skeptic), so a pass is weak and a kill firm.

**Model.** chair.md's pooled model (common16.pooled: z(y_foreign) on z(unison_share), artist fixed effects with sources apart, each source's controls, which already include log note count for Hooktheory and LNEV for Lakh, CR1 by artist) with z(inf_Hpc) and z(beat_sec) (within source) as extra controls.

**Prediction.** +0.015 per SD. SE expected 0.011 × √(9,588/N) ≈ 0.0098. Power about 0.24 at α .025 (K = 2), recomputed at the final K (chair.md); counted only at power 0.2 or more.

**Rule.** Pass: p < α, positive, both halves (md5(artist + "run17b") mod 2) positive, and the conditional logit not converging with the wrong sign. Killed: +0.015 outside β ± 1.96 SE. Otherwise unsettled.

**Readings (frozen, never counted):** Hooktheory alone and Lakh alone; the age-adjusted cover rate FIT (Hooktheory rows with a Discogs group); with inf_Hjoint also held; the same rows with no extra controls; run 16's pick 1 (unison_share − rp_exit_step) with the same controls; the Skeptic's kill reading (β below −0.005). Not run: the non-4/4 reading (the rows are 4/4 clips and skylines) and a year-within-artist reading (no notes-side year for Hooktheory rows).
