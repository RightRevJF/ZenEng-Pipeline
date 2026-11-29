# lead16: result. Passed by the rule written first, then a sharper reading takes most of it back

**The question.** Run 15's search found that, among one artist's songs, those that sit on the same note a little more while each note carries a little less information are taken up a little more by other artists. Does that hold on a fresh third of artists (md5(artist + "run16") mod 3 == 0)?

| | Predicted (written first) | Came out | Verdict |
|---|---|---|---|
| Main (both sources pooled, 4,805 songs, 1,100 artists) | +0.03 per SD | **+0.0385** (SE 0.0138, p .0052; 95% range +0.012 to +0.066) | **passed** (bar .00714; power 0.22, counted) |
| Halves of artists | both positive | +0.043, +0.029 | agree |
| Conditional logit (second model) | positive | +0.169 (SE 0.067), converged | agrees |
| Hooktheory alone / Lakh alone | | +0.039 (SE 0.017) / +0.037 (SE 0.023) | both the same way |

By the rule, this is the first counted pass of a formula the search wrote itself. It is a **lead on seen songs**: 2,989 of the third's rows were in run 15's discovery set, which favours a pass.

**The readings, frozen beside it, are less kind.**
- **R2, the Skeptic's sharper fit** (Hooktheory rows of the third, adding pitch-class entropy and the beat length as controls): **−0.008** (SE 0.030, 2,264 songs; about 700 Hooktheory songs drop for lack of a beat time). By the reading rule written first (β ≤ 0) the lead is called **a renaming of pitch-class entropy and tempo**. The SE is twice the main one, so this reading is weak too, but it points the wrong way.
- **R3, the parts:** information a note alone −0.042 (SE 0.014); repeated notes alone +0.018 (SE 0.013). Most of the lead is "less information a note", which is close to run 11's passed finding (simpler pitch spread, taken up a little more).
- **R4, the age-adjusted cover rate** (546 Hooktheory songs): −0.003 (SE 0.034), nothing.
- **R5, the never-touched sample** (507 within-artist songs with only 3/4 or 6-beat clips): −0.042 (SE 0.035), the wrong sign, weakly.

**How firm.** The pass is real by the rule, but three of four readings say the formula is mostly pitch-class entropy (a known lead since run 11) and does not carry over to the second outcome or to songs in other metres. Plainly: songs whose notes carry less information are taken up a little more; whether repeated notes add anything of their own is not shown.

**Run of record.** The rerun (see ../RERUN_NOTE.md); the first run had the same OLS figures and no logit (first_run_result.json).
