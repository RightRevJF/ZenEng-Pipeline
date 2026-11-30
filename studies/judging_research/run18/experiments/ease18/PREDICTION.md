# ease18: is uptake ease of reproduction by ear? (counted; written before any outcome is joined)

**Source.** This pass's paper (card_1.md; Anglada-Tort, Harrison, Lee & Jacoby 2023): melodies passed from singer to singer lose big leaps and wide spans because they are hard to sing and remember, whatever their worth. The Skeptic's sharp test (round1_skeptic.md) asks whether that route carries the project's lead (within one artist, simpler-pitched songs are taken up more).

**Measure.** EaseL3 = −z(nz_abs_int) − z(leap7) − z(phrase_range), z over Hooktheory songs (common18.tables): the mean size of the non-zero intervals (repeated notes left out, so this is not the repeated-note lead renamed), the share of intervals over 7 semitones, and the mean phrase range, each on the grammar's 8-bar window, song means weighted by window notes. Notes only: Spearman −0.36 with inf_Hpc, +0.38 with unison_share, +0.34 with gr_recip, −0.76 with range (computed before the join).

**Model.** chair.md's pooled within-artist model on Hooktheory rows only (Lakh skylines leap: their non-zero intervals average 5.4 semitones against 2.9), with z(inf_Hpc), z(unison_share), z(gr_recip) and z(beat_sec) held as extra controls; run 04's control block plus z(ln_notes) and z(ch_rep) as always. Year is not held (on Hooktheory it lives only in the outcome files). About 6,400 within-artist songs with a beat time.

**Prediction (the ease route): +0.030 per SD.** If ease of reproduction is how simpler songs are taken up, EaseL3 should carry roughly the lead divided by its correlation with it (the Skeptic: +0.05 to +0.07; +0.03 is the floor of that account).
- **Pass:** p < .05/K (K = 2, α .025), positive, both halves (md5(artist + "run18b") mod 2) positive, the conditional logit not converging against.
- **Killed:** +0.03 outside β ± 1.96 SE. A kill below says ease of singing does not carry uptake at the size the paper's route needs.
- **The "better" reading (not a verdict):** β inside 0 ± 0.01 while the lead terms keep their size.
- **Power:** SE ≈ 0.0134 (R12-4 at 6,416 songs); 0.50 at .025.
- **Readings (written first, never verdicts):** no extra controls; FIT; inf_Hpc's slope with tempo held, with and without EaseL3 held (the card's T2: the ease account predicts at least a 50% shrink); repeated notes' slope (inf_Hpc and tempo held) with and without EaseL3; pick 2 with and without EaseL3; each of the three parts alone (sign flipped so higher = easier).
- Seen, said plainly: every row has met the outcome before; run 11 found a related result for pitch spread; mean_abs_int and leap_share sat in earlier grammars and were never picked.
