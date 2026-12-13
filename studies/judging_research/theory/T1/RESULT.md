# T1(a), from the page to the sound: result (judging research, 13 Dec 2026)

**Rule:** `PREDICTION.md`, commit 0cb6ffda. **Code:** `t1_run.py`, commit 00528835. Both were pushed before any matched row was read. Research vectors' code is pinned at blob cab7ff62 and was run unchanged. There was one run. The numbers are in `results.json`.

## What was run
- **Measured side:** Zenodo 3258042 (Zangerle et al. 2019, CC BY 4.0). The 18.6 GB tar was streamed by byte range, and only the named fields of matched `lowlevel.json` files were kept. No audio was fetched. Of the 21,425 LPD cleansed MSD IDs, 18,308 have a lowlevel JSON.
- **Notes side:** LPD cleansed, unmerged (Zenodo 5646574, sha256 a1337cc2…, checked). Each file was written to MIDI by J4-k8's recipe.
- **Sample:** the first 2,000 matched IDs in md5("T1:" + ID) order. None was refused on either side, and no ID held more than one file. The pianorolls **carry velocities** (not boolean), so the primary and `--flat` readings differ as the page intends.
- **Stores, split by the rule's field:** 1,331 rows of 60 s or less ("preview"; 1,268 of them are about 30 s) and 669 rows over 60 s ("long"). **The long rows are not whole recordings.** 668 are 60.0 to 60.5 s and one is 61.3 s. They are 60-second previews.

## Predicted and came out (Spearman, computed against measured)

| | 30 s previews (N 1,331) | 60 s previews, the rule's "long" (N 669) | page predicted |
|---|---|---|---|
| **CONC, primary** | **0.117** [0.064, 0.174] | **0.152** [0.074, 0.230] | about 0.4 (whole); lower on previews |
| CONC, velocity-free | 0.070 | 0.124 | about the same or better |
| spectral centroid | 0.28 | 0.29 | about 0.5 |
| mel spread | 0.21 | 0.25 | (−spread in CONC) |
| mel crest | 0.17 | 0.18 | 0.1 to 0.2 |
| Bark kurtosis, skewness | 0.06, 0.01 | 0.11, 0.06 | about 0.3 |
| mel flatness dB | **−0.03** | **−0.20** | 0.1 to 0.2 |
| low share (0 to 150 Hz) | 0.28 | 0.31 | about 0.5 |
| events a second against onset rate | **0.39** | **0.52** | about 0.4 |

Power by run 15's rule: SE 0.030 (N 1,331) and 0.042 (N 669). Both stores are counted, so K = 2 and alpha = .025. Both are above zero at that alpha (p < .001).

## Verdict by the rule
- **(a-preview): not met.** 0.117 is under the page's 0.3, and the upper bound is 0.17. It is above 0.1, so "nothing usable" does not apply, but only just. Under the rule this alone kills nothing, and (b) does not run.
- **(a-whole), as the rule's field defines it: killed.** 0.152 is under 0.3, and the upper bound is 0.23.
- **How firm the kill is:** the rule expected rows over 60 s to be whole recordings, and they are 60-second previews. So the kill rests on longer previews, not on whole recordings. The rule stands as written and is not changed here. What the data can carry is this: **on every store this record holds, the arrangement's computed CONC agrees with the measured CONC at 0.12 to 0.15, and no interval reaches 0.3.** It would take whole recordings to test the page's own line directly. This record has none, and Lakh's whole-recording rows (the arena's McGill store) are gone. Whether this closes T1 is the maintainer's call.

## Standing (the maintainer, 13 Dec 2026, 07:05 ET)
**T1(a) is killed, by its rule as written.** Computed against measured CONC: 0.117 (30 s previews) and 0.152 (60 s previews), against the page's 0.3. **The limit, stated beside the kill:** the rule's "whole" rows (over 60 s) proved to be 60-second previews, so the page's own whole-recording line was never read directly; the rule is not reopened for that (fix 979: a rule is not adjusted after its reading). What stands: the page carries onset density (0.39, 0.52), not the locked sound's concentration. The (b) stand-in (events a second against Billboard within artist) was declined: a ranking by popularity, which the mantra's third line rules out. T1 goes in TRIED.md as killed.

## What it means
- **The page predicts where a recording's energy sits, but not its shape.** The centroid, spread and low share agree at 0.2 to 0.3, which is short of the page's 0.5. The two band-shape moments that carry the arena's concentration (Bark kurtosis and skewness) agree at about zero. Mel flatness runs the wrong way. So the composite that passed the lock does not survive the trip from the notes.
- **Events a second do survive** (0.39 and 0.52, as predicted). Density of onsets is the one part of the locked sound that the page carries.
- **Velocities did not help.** The velocity-free variant was worse on both stores, which is against the page's guess.

## What it cannot say
- It cannot say which of these causes the failure: the preview's unknown 30 or 60 s against the whole MIDI, fans' program choices, LPD's lost channel gains and tempo changes, or the physics. The research vectors' slopes are still unchecked against Fletcher and Rossing and Meyer.
- Some of the agreement found is genre and instrumentation, not craft.
- Nothing here bears on lasting love. Part (b) was not run and cannot be run as written: G and the locked half are gone.
- Every row read is now a seen song.

Credits: Zenodo 3258042 (Zangerle, Vötter, Huber and Yang, ISMIR 2019; CC BY 4.0); LPD (Dong et al. 2018) and Lakh MIDI (Raffel 2016), CC BY 4.0; Million Song Dataset (Bertin-Mahieux et al. 2011).
