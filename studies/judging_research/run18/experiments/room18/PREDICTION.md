# room18: room to sing it your own way (counted; part 4, a song as a peak; written before any outcome is joined)

**Source.** The Inventor (round1_inventor.md, round2_inventor.md). A coverer changes notes, and a tune survives if those changes stay inside its own moves. Objective M = the number of distinct pitch transitions (what an ear-learner stores); neighbourhood = every one-note slip of ±1 or ±2 semitones; **ROOM (R1) = the share of slips that add no new transition.** A drone or a random line scores near 0. It is the opposite of the realness objectives that failed (run 13, run 15 peak_o3, run 17 O1): it rewards a tune whose moves forgive a slip, not one that pulls a slip back to a sharp peak.

**Measure.** peak18.py (copied unchanged from the Inventor's round 2) on the grammar's 8-bar window (geo18.py; top note per onset, first 60 notes); song means weighted by window notes (Hooktheory), window means (Lakh). The Inventor piloted on the first 60 notes of 300 clips; the window is the grammar's, a small change said here.

**Model.** chair.md's pooled within-artist model, both sources, all songs with R1 (about 14,350 within artist), with z(inf_Hpc), z(unison_share) and z(pitch_rep3) held (the Skeptic: ROOM is −0.56 with pitch_rep3).

**Prediction: +0.020 per SD** (the Inventor's, with these controls).
- **Pass:** p < .025 (K = 2), positive, both halves positive, conditional logit not against. **Killed:** +0.020 outside β ± 1.96 SE.
- **Power:** SE ≈ 0.0090; 0.49 at .025.
- **Readings:** no extra controls; FIT (Hooktheory); O1 also held; EaseL3 also held (Hooktheory).
- Seen, said plainly: all rows have met the outcome; on the notes the engine scores higher than hits (pilot 0.30 against 0.21), so this rewards the engine's direction.
