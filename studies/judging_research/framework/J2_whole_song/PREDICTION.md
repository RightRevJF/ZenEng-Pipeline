# J2, whole-song forms and sameness: rule file (judging research, 9 Dec 2026)

Written and pushed **before** any of these measures is computed on Lakh or on J1's songs, and before any outcome is joined. The plan is `coord/PLAN_the_framework.md`, J2: whole-song forms of the melody measures, plus a measure of sameness and contrast across sections (the raters' "square and repetitive" and "without enough contrast to carry 82 bars"), tested on our corpora first by rule file, then on J1's rows.

## The proof set
Lakh whole songs: run 07's within-artist Lakh songs, outcome y_foreign (a cover by another artist, run 07's rule). The melody is the LPD-5 cleansed skyline: the highest pitch of piano, guitar and strings at each 16th, a note being a run of one pitch, with rests breaking runs (`run14/experiments/lakh14.skyline`, unchanged). A song's value is the mean over its kept files. Lakh is the only corpus we hold with **whole songs** played through, repeats included. Hooktheory holds one transcription per distinct section, not the song as played, so it cannot carry sameness across a song. It is not used here, and that is said as a limit.

Model (run 15's pooled model on Lakh rows alone, `common15.pooled`): z(y_foreign) on z(x), artist fixed effects, run 07's Lakh controls plus the Skeptic's (ln_chg, V, ln_bars, LNEV, NPB, ACT, NFILES, 5-year bins) and chord repetition (ch_rep), with standard errors clustered by artist. The halves are md5(artist + "J2") mod 2. A conditional logit on y > 0 is the same-sign check.

## The measures (whole song; key-free and label-free, so they read Lakh skylines and our voices alike)
A melody here is a list of notes (onset in beats, duration in beats, MIDI pitch) with a bar of B beats (Lakh B = 4; our records, the bar in quarters). Bars are counted from the bar of the first note. An 8-bar window is 8 consecutive bars from there, and only windows with 12 or more notes are kept.

1. **SAME_BAR** (sameness): the share of non-empty bars whose content equals an earlier bar's, up to transposition. A bar's content is its notes' onsets within the bar (to 1/12 beat) together with each note's pitch minus the bar's first pitch.
2. **RETURN** (return): the share of windows after the first that have an earlier window with a similarity of at least 0.75. Similarity = 1 − Levenshtein distance / the longer length, over the windows' token sequences, where a token is (interval to the next note, clipped to ±12; that note's duration class: under ½ beat, ½ to 1, 1 to 2, over 2).
3. **CONTRAST_REG** (contrast of register): the standard deviation, across windows, of each window's median pitch, in semitones.
4. **CONTRAST_DEN** (contrast of density): the standard deviation, across windows, of ln(notes per beat in the window).

Estimates, not counted (the composite's key-free terms, native against whole):
5. **The spectral term** S (`measures.beta_pitch` with `s_spectral` at the calibration's quartiles) and **the memory horizon** (`measures.m_horizon`, the later window as the hook and the earlier as the other). Each is read *native-like* on the first two windows (the analogue of verse 1 with refrain 1), and *whole* as the mean over every consecutive pair of windows.

## Predictions (written now)
| Test | Direction (why) | Prediction (β, SD of y per SD of x) | Counted |
|---|---|---|---|
| T1 CONTRAST_REG | + (the raters: no lift, no contrast to carry the song) | +0.03 | yes |
| T2 CONTRAST_DEN | + (the same) | +0.03 | yes |
| T3 RETURN | + (what comes back is what the ear holds: run 13's rhythm repetition found the same direction) | +0.03 | yes |
| T4 SAME_BAR | − (exact bar copying, "the same 16 bars six times", "square and repetitive"), with T3 the other side of it | −0.03 | yes |
| E5 spectral, memory: native-like and whole | + for each (the composite's own claim, higher is better) | +0.03 | no (estimates) |

K = 4, α = .05/4 = .0125. Power before the join, from run 15's rule (SE ≈ 0.011 × √(9,588 / N)): with N ≈ 5,800 within-artist Lakh songs, SE ≈ 0.014 and power ≈ 0.36 for 0.03 at .0125. So each is counted. If the realised N falls under about 3,500, power falls under 0.2, and that test becomes an estimate. The realised N is reported.

**Verdict (run 15's rule):** a test **passes** (a lead on seen songs) when p < .0125 with the predicted sign, both halves agree in sign, and the conditional logit does not converge with the wrong sign. It is **killed** when the prediction lies outside the 95% range. Otherwise it is **unsettled**.

**The Skeptic's checks, reported for each measure (notes only, before the join):** Spearman with ln_bars (length), LNEV (events), skyline pitch-class entropy (REP_L) and ch_rep. Any |ρ| ≥ 0.70 is flagged as a likely renaming of length or harmony.

## Then on J1's rows (the plan's test 3, a reading)
The same four measures and the two estimates, read on each J1 song's sung voice (J1's reader), with the bar in quarters. Each is placed at its percentile among Lakh songs. The verdict uses J1's rule (all 11 counted pairs, the direction as predicted above). A measure that passes on Lakh and also orders J1's rows rightly meets tests 2 and 3 for that one property. One that fails either ranks nothing.

## Limits said first
- Lakh's skyline is not the sung voice. When the singer rests, it takes the top of the accompaniment, so its sameness mixes the voice with the band. Our rows are read on the voice. Where the two disagree, that is a limit of the proof set, and it is said.
- Every within-artist Lakh song has been joined to the outcome in earlier runs (seen songs). These measures are new to it. A pass here is a lead on seen songs, not a discovery on sealed ones. A measure that passes goes to the McGill hold-out only under its own rule file later.
- J1's rows confound making (hand production against engine records) with mark. Test 3 here can rule out; it cannot rule in.
