# Round 1, the Skeptic (run 17)

1,785 random 4/4 Hooktheory clips (O1 on 657), no outcome read, law medians unprinted (scratchpad skep17.py). R² = rank regression on 14 grammar features.

**Geometer.** No uptake prediction. Add all to the grammar; the search can find them.
- gr_recip R² 0.34; gr_gapV 0.39 (distinct pitches +0.54: pitch spread); sp_beta 0.34 (turn_share −0.38; sp_beta_t tracks notes a beat); gs_r_on_p 0.31 (joint_rep3 −0.42).
- Sharper: partial distinct pitches and N.

**Listener.**
- Law 1 is algebra: the residual equals −(ρ2 − ρ1²)/2(1 − ρ1) (r 0.97 on hits). It asks only whether pitch is Markov; the slope 0.5 is built in. The uptake reading follows turn_share (−0.46), beside leap_recovery. Notes-only.
- Law 2 is new (R² 0.07) but coarse: 69% of song ratios sit exactly on 1, 1.5, 2, 3 or 4; 37% of clips lack three phrases. Lengths before rests are transcribers' choices; the engine's 2.00 is its lyric-line ending. Notes-only.
- Law 3 is inf_bpb over beat_sec (r 0.94). Its uptake reading is artist-typicality of a killed number (6 bits a second), and a quarter of clips have beat_sec outside 0.4 to 0.9 s, where half/double readings live. Notes-only. Noisy 60-note entropy pulls the slope toward 0.

**Inventor.**
- O1 is not the lead (unison −0.28, inf_Hpc −0.09, joint_rep3 +0.42, R² 0.32). Too costly for the grammar: no search finds it. Transcribers snap to the scale, helping ±1 restorations. "1.5 points" is 0.09 SD: restate per SD; hold joint_rep3, N, source.
- O2's null cannot be killed at this power. Notes-only.
- O3's share restored is repetition (pitch_rep3 +0.67, R² 0.58); arrangers differ in which part is on top, not in slips. Notes-only.

**Renaming test.** Controls fit: inf_Hpc and beat_sec give R² 0.21 on unison; notes a beat, inf_Hjoint and pitch_rep3 add 0.01. Confounds lie elsewhere:
1. Every song sat in a discovery set that picked unison_share (5 of 12 ledger formulas); +0.018 was read on the run 16 third. A pass is weak: treat it as a kill test (β < −0.005).
2. Popular songs get more sections transcribed: hold log note count.
3. Skyline repeats are accompaniment: Hooktheory alone as first reading.
4. Covers accrue with age: hold year within artist.

**Budget, K = 2 (bar .025).** 1. The renaming test as frozen. 2. O1 on all songs, its per-SD prediction frozen first (power about 0.25). The rest: grammar or notes-only.
