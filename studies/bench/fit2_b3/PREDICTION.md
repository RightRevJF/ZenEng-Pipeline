# FIT_NO_PITCH on B3, CoCoPops moments within song (rule file; judging research, 15 Dec 2026, extra pass run early by the maintainer)

**Mantra: engine checked** (`pr03.py` at c5d3a653, blob 2ed263c9, `read_line`'s `fit2` and `fit`, read unchanged; BENCH.md's B3 and bench2.py's B3 block, copied into `run.py`; J6's parse unchanged; the CoCoPops clone outside the repository, CC BY-NC 4.0); **goal** (does the lead read anything in listeners' moments, or only stress damage?); **mathematics first** (this file and `run.py` pushed before any rating is read; the dry pass, noise ratings only, is `result_dry.json`).

The maintainer, 11:15: "FIT_NO_PITCH's prediction on the rated moments, sign and size written and pushed before any rating is read, power stated."

## The reading
- Each read line's FIT_NO_PITCH (Spearman's rho of stress level against z(metric weight) + z(log duration)) at the bar of the line's nucleus, exactly where the first form's B3 placed NUCLEUS_PEAK; several lines at one bar are averaged.
- B3 as BENCH.md: response the mean of the four raters' within-song z-scored arousal at b, b+1, b+2; value z-scored within song; OLS within song; SE clustered by song; also each rater's slope.
- **Dry pass:** 2,653 rows in 96 songs. **Power 0.32** at 0.05 sd per sd, two-sided at .05: counted.

## Prediction: none (test songs' WHY_FIT_NO_PITCH.md: "Nothing in the principle ties stress fit to arousal"); size within ±0.05 sd per sd
- **Sign: none predicted. The test is two-sided, K = 1, alpha .05.**
- **Verdict:** two-sided p < .05 with the mean's sign in 3 or more of the 4 raters: **a sign**, and the prediction of none is broken (a sign would need its own reason before anything is built on it). Otherwise: **no sign, as derived.** Below power 0.2: a reading only (not the case here).
- **Reported beside, not counted:** the first form FIT on the same placement (test songs: FIT_NO_PITCH "should not move arousal within a song more than FIT does"), and whether |slope FIT_NO_PITCH| ≤ |slope FIT|.
- My own expectation, said for the record: a slope near zero; the lead is about stress damage, and the CoCoPops lines are a hit corpus where damage is rare.

## What it cannot say
- "No sign" at power 0.32 is not evidence of no effect: an effect of 0.05 would be missed two times in three. It says only that the measure does not read arousal at the size the bench looks for.
- Arousal is not "works": B3 reads listeners' moment-to-moment arousal in 100 Billboard songs, every one a hit; the lines' stress marks are CMU's and J6's, not a listener's.
- B3 never confirms a ranking; a pass of test 3 still needs places no PROSODY_FIT form has seen (songwriting's choices from song 79).

## Run once
If the code does not do what this file says, the first run stays of record, a RUNS.md says which is of record, the code is mended to this file and rerun, and both are reported.
