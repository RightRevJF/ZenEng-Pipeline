# Round 1, the Skeptic (run 18)

Data: 4,000 Hooktheory songs, 300 Lakh skylines and 320 engine builds. "Within" means ranks minus each artist's mean (771 artists). Controls: inf_Hpc, unison_share, step_share, range, ln N, pitch_rep3, gr_recip, chord repetition, beat_sec and clip position. No outcome read (scratchpad skep18*.py).

**Geometer.** nm_near has R² 0.40 within artist. tp_h0 is range +0.55 against repeats −0.43 (R² 0.57). go_xform is shuttling +0.55 (R² 0.39). All three are noisy (stability 0.12–0.21), and power for −0.010 is about 0.1. Grammar.

**Listener.**
- E is repetition plus length: pitch_rep3 +0.75 within artist, ln N +0.44, chord repetition +0.35 (R² 0.62).
- Joining clips leaks popularity, since popular songs get more sections transcribed.
- ρ with inf_Hpc is only −0.26, so E cannot halve it. Notes-only.
- Law 2 is range reshaped (run 11). Estimate it, on per-clip range.
- Law 3 is notes-only. Fix two things: beat_sec halving or doubling, and leaps after rests (keep it within phrases).

**Inventor.**
- ROOM is mostly new (R² 0.35; pitch_rep3 −0.56). But it is peak17's slip family, and it rewards the engine's direction (0.300 against 0.208).
- LOCK is new (R² 0.12), but at +0.010 its power is about 0.1.
- BIG is repeats minus shuttling.
- Grammar.

**Card T2.** mean|i| counts unisons as zero (ρ −0.71 with unison_share), so the block absorbs the repeated-note lead by construction. Lakh skylines leap: nonzero mean |i| is 5.4 against Hooktheory's 2.9, and the >7 share is 0.21 against 0.02. Leap ease is Hooktheory-only.

**Confounds.** Clip position (a section proxy) and tempo have |ρ| ≤ 0.12 with every candidate. Hold year; engine repeats partly reflect word setting.

**The sharp test (counted).**
- **Measure:** the paper's own, with unisons excluded. EaseL3 = −z(mean nonzero |i|) − z(share |i| > 7) − z(median phrase range).
- **Model:** Hooktheory within artist (about 8,700 songs, SE ≈ 0.0116). Hold z(inf_Hpc), z(unison_share), z(gr_recip), tempo, ln N and year.
- **Prediction:** EaseL3 correlates −0.22 with inf_Hpc and −0.30 with pick 2. If ease carries the lead, β_Ease ≈ lead/ρ ≈ +0.05 to +0.07. Ease account: **≥ +0.03**. "Better" account: **0 ± 0.01**.
- **Power:** 0.64.
- **Kill (ease):** β + 1.96 SE < +0.03.
- **Note:** the search already held mean_abs_int and leap_share and never picked them.

**Budget: K = 2, bar .025.**
- **Counted:** pick 2 (frozen; power now 0.18) and the ease test.
- **Estimates:** ROOM (+0.020) and nm_near (−0.010).
- **Notes-only:** E, Law 3 and T3.
