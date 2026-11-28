# info_band: songs nearer the universal amount of information are taken up more (within artist; counted)

Written before the outcome is joined. The Listener's law 2 merged with the Inventor's O1 (brainstorm.md); the Skeptic's fixes adopted.

**Derivation (first principles, before looking).** A melody learned by ear in one hearing holds about 4 chunks of 7 ± 2 items, about 25 to 35 new notes; at about 3.5 bits a note that is about 100 bits; the folk band of total information is 80 to 144 bits (card_1). T* = 100 bits on a 60-note window, fixed now.

**Measure.** T60 = H(pitch class, duration in 12ths of a beat) × L_NR (features15.strip_len on the joint token) over a song's first 60 notes (notes15.json; songs with fewer than 60 notes give no value). x = −|ln(T60 / 100)| (closeness; larger = nearer the universal value).

**Test.** The pooled within-artist model of chair.md (both sources; Hooktheory controls + ln_notes + ch_rep; Lakh controls + ch_rep). **Prediction β = +0.10 per SD of x** (the Listener's stated claim; his honest prior was +0.04). Counted at power ≥ 0.2 (α .0083). Pass: p < .0083, β > 0, both halves, conditional logit positive. Killed: +0.10 outside β ± 1.96 SE.

**Readings (not counted).** Each source alone; the inverted U: z(ln T60) and its square in one model, peak location exp(−b1/(2 b2)) in bits (the Listener's claim: 75 to 130 bits, a downward bend); FIT for Hooktheory rows.
