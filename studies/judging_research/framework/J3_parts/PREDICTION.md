# J3, the parts: rule file (judging research, 9 Dec 2026)

Written and pushed **before** any of these measures is computed on Lakh or on our songs, and before any outcome is joined. The plan is `coord/PLAN_the_framework.md`, J3: which properties of an accompaniment separate the productions marked high from V3's and V4's: movement, independence from the voice's rhythm, change across sections. Lakh's whole-song arrangements are the proof set, if they can carry it; if they cannot, I say so. J2 left one more question: is Lakh's register-contrast lead the voice's, or the band's?

## The proof set
The same Lakh songs and outcome as J2 (run 07's within-artist songs; y_foreign; run 15's model with run 07's Lakh controls plus the Skeptic's and ch_rep; standard errors clustered by artist; halves md5(artist + "J3") mod 2; the conditional logit blocks a pass only when it converges with the wrong sign). The files are LPD **cleansed, unmerged** (Zenodo 5646574, `lpd_cleansed`), the same songs as LPD-5 cleansed but with every original MIDI track kept, its name and program, and drums flagged. A song's value is the mean over its kept files.

**The voice, by a fixed rule.** In each file, among non-drum tracks with at least 100 notes: (a) a track whose name contains vocal, voice, vox, melody, sing or lyric (any case) is the voice, the one with most notes if several; else (b) the most monophonic track: at least 90% of its sounding 16ths carry one pitch, its mean pitch is 60 or more, its program is not a bass (32 to 39), and it has the most notes among such tracks. A file with no voice by (a) or (b) is skipped. The report says how many were found by name and how many by (b).

**The accompaniment:** every other non-drum track. Drums are left out of every measure.

## The measures (on the span from the voice's first note to its last)
Times are in beats; bars are counted from the bar of the voice's first note (Lakh: 4 beats; ours: the bar in quarters). The windows are consecutive 8-bar stretches of that span, and a window counts if the voice has 12 or more notes in it or the accompaniment has 12 or more onsets.

1. **OFF_VOICE** (independence): the share of the accompaniment's distinct onset times (to 1/12 beat) that are not onset times of the voice.
2. **TEXTURE_CHANGE** (instruments entering and leaving): the standard deviation, across windows, of the number of accompaniment tracks sounding at least one note in the window.
3. **ACC_REGISTER_CHANGE** (the band moving between registers): the standard deviation, across windows, of the median pitch of the accompaniment's notes in the window.
4. **VOICE_REGISTER_CHANGE** (J2's register contrast on the voice alone): the standard deviation, across windows, of the voice's median pitch, windows with 12 or more voice notes only.

Estimate, not counted:
5. **MOVE**: the accompaniment's distinct onsets a beat over the span. It has no predicted direction, because the raters faulted both a figure that never stops and an accompaniment that never changes. So it is reported two-sided as an estimate.

## Predictions (written now)
| Test | Direction (why) | Prediction | Counted |
|---|---|---|---|
| P1 OFF_VOICE | + (parts with their own rhythm; the nines' piano "stays off the tune's rhythm") | +0.03 | if power ≥ 0.2 |
| P2 TEXTURE_CHANGE | + ("the accompaniment never changes") | +0.03 | if power ≥ 0.2 |
| P3 ACC_REGISTER_CHANGE | + (J2's register contrast, if it is the band's) | +0.03 | if power ≥ 0.2 |
| P4 VOICE_REGISTER_CHANGE | + (J2's register contrast, if it is the voice's) | +0.03 | if power ≥ 0.2 |
| E5 MOVE | none | (two-sided) | no |

K = 4, α = .0125. Power before the join from the realised within-artist N, by run 15's rule (SE ≈ 0.011 × √(9,588 / N)). A test counts only at power ≥ 0.2, which needs N ≥ about 4,100; below that it is an estimate. Verdicts follow J2's rule: **passed**, a lead on seen songs (p < .0125, the predicted sign, both halves agreeing, the logit not converging with the wrong sign); **killed** (the prediction outside the 95% range); otherwise **unsettled**.

**The Skeptic's checks (notes only, before the join):** Spearman with ln_bars, LNEV, NPB (texture density), ACT (active tracks) and ch_rep. Any |ρ| ≥ 0.70 is flagged. TEXTURE_CHANGE may lean on the number of tracks: ACT is in the controls, and the correlation is reported.

**What the J2 question gets:** if P4 lands near +0.03 and P3 near 0, J2's lead is the voice's. If P3 lands and P4 does not, it is the band's. If both are near zero, the skyline's result came from mixing the two, and it is said.

## Then on our songs (test 3, a reading)
The same measures on each J1 row: the voice is the sung lead; the accompaniment is every part, with drums left out and harmony voices included (they are part of what was rated). Each is placed at its Lakh percentile, and J1's rule is applied (all 11 counted pairs). The original Gardener and V4 are read but are in no pair. V3 and the original Gardener share almost all their parts (the maintainer's e0a3cebe), so their readings should nearly agree. That checks the reader, not a verdict.

## Limits said first
- A Lakh voice found by rule (b) may be a lead instrument and not a singer. MIDI files of songs often give the tune to an instrument.
- Lakh MIDI files are fan transcriptions. Their arrangements are the transcriber's, not always the record's.
- Seen songs again, as in J2: a pass is a lead to take to the McGill hold-out, not a discovery.
