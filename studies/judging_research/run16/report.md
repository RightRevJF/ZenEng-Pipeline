# Judging research, run 16

29 November 2026, the 02:17 ET pass (scheduled, unattended), notes first, no paper (run 16 is not a paper pass; the inbox is empty). Rules: d51e3513 (chair and predictions, before any outcome), 2e53b2be (test code), 054358ec (the search's picks, before the held-out third), 31bac6ad (rerun note), 3c7b68fe (results). K = 7, α .00714. Doc: https://claude.ai/artifact/NfQJdom9mzafseqMhP7yvo. Fix list Doc: https://claude.ai/artifact/19uTuHRXcEcrMQGAjjbuEy.

## In three sentences
For the first time, a formula the search wrote by itself passed its counted test: on a fresh third of artists, songs whose notes sit on one pitch more while each note carries less information were taken up more by other artists (+0.039 against +0.03 predicted, p .005, both sources and both halves). But a sharper check, frozen beforehand, takes most of it back: hold pitch variety and tempo steady and the effect is gone (−0.008), so the lead is mostly "less information a note", close to run 11's finding that simpler pitch spread is taken up a little more. The engine has not changed since run 15 and every gap is the same size on fresh builds; the strongest fix a gate can make now is to keep builds whose rhythm repeats more than their pitch (+0.63 log-odds of sounding real).

## The tests
| Test | Prediction (written first) | Result | Verdict | Power |
|---|---|---|---|---|
| lead16: run 15's lead, repeated notes minus information a note, on a fresh third | +0.03 | +0.039 (SE 0.014, p .005) | passed (a lead on seen songs) | 0.22 |
| chant16: repeats on an even pulse, all songs | +0.02 | −0.002 (SE 0.009) | killed | 0.26 |
| search16 pick 1: repeated notes minus runs that leave by step | +0.019 | +0.021 (SE 0.012) | estimate | 0.07 |
| search16 pick 2: steps minus information ratio | −0.018 | −0.017 (SE 0.013) | estimate | 0.06 |
| search16 pick 3: pitch information minus the walk area | −0.017 | −0.016 (SE 0.014) | estimate | 0.05 |
| gap16: rhythm repeating more than pitch | +0.02 | −0.004 (SE 0.012) | estimate | 0.09 |
| gap16: the arch | −0.02 | −0.013 (SE 0.012) | estimate | 0.09 |
| engine_gap16, universals16, peak16 (no outcome) | see below | see below | by tolerance | |

**lead16.** It passed every part of the rule: the bar, both halves of artists (+0.043, +0.029), the second model (+0.169), and both sources alone (Hooktheory +0.039, Lakh +0.037). It is a lead, not a discovery: 2,989 of the third's songs were in run 15's search. The readings frozen beside it point the other way: with pitch variety and tempo held (Hooktheory only, 2,264 songs) −0.008 (SE 0.030); "less information a note" alone −0.042, repeated notes alone +0.018; the age-adjusted cover rate −0.003; songs in other metres −0.042.

**chant16.** How repeated notes are timed does not mark the songs others take up. Killed on 12,207 songs.

**search16.** 13 formulas at p < .001 where about 1 was expected (984 gated). All three picks came out almost exactly at their predictions, both halves the same way; estimates by power.

**gap16.** Rhythm over pitch, what hits share and the engine lacks, does not go with uptake. The arch leans the predicted way in both sources and both halves.

The first runs of lead16 and the search's confirmation lacked the second model (statsmodels missing on a fresh machine); the fix was declared and committed before the rerun (experiments/RERUN_NOTE.md); the OLS figures are identical in both runs.

## What the search found
Its plainest pick, and the one thing no imaginer proposed: **among one artist's songs, those with more repeated notes, whose runs of repeats do not step away to a neighbouring note, lean toward more uptake.** Worked example: two songs by one artist; in A a quarter of the steps stay on the same note and each run ends with a leap or the phrase's end; in B a tenth repeat and every run slides to the next note. The formula scores A higher; on held-out artists each SD toward A went with 0.021 SD more uptake (predicted +0.019), too weak to count. Caution: this pass's discovery set shares most of its songs with run 15's.

## What the engine still lacks
Nothing has narrowed (engine lib unchanged since run 15; AUC 0.983 on two fresh seed sets). Real against engine medians: repeated notes 0.18 against 0.39; commonest pitch 0.34 against 0.45; rhythm figures heard before 0.54 against 0.36; phrase range 9 against 5.75; notes a phrase 18 against 9.25; note lengths 4 against 6; rhythm over pitch +0.125 against 0. Rule trials: five gaps a gate can narrow now (rhythm over pitch +0.63, repeated notes +0.52, commonest pitch +0.52, phrase range +0.50, note lengths +0.39); only the generator can fix rhythm figures again, notes a phrase and repeat timing. The combined gate +0.67 (predicted +0.72). New: hits repeat phrase heads (1.71 against the engine's 0.84), their figures return after 5.3 s (engine 10.9 s), and their pitches are placed where the song implies them (+3.2 points beyond repetition).

## The numbers (universals16, 4,085 hit melodies)
| Law | Predicted | Hits | Verdict | Engine |
|---|---|---|---|---|
| Repeats chant on an even pulse | +0.04 to +0.20 | +0.037 | killed, narrowly | +0.02 |
| Figures return in seconds, not bars (tempo slope below 1 in both halves) | interval excludes 1 | 0.24 and 0.53 | held | 1.85 and 1.38 |
| Heads repeat, tails move | at least 1.5 | 1.71 | held | 0.84 |
| Repeats sit early in a phrase | 0.45 or less | 0.448 | held, narrowly | 0.494 |
Missed values, reported: the 2.4 s span came out 5.3 s (and was fitted to a seen number); 53% of figures return within 4.8 s.

## Peaks (peak16, against the song itself)
| Check | Predicted | Came out | Verdict |
|---|---|---|---|
| Hits against the engine, share of one-note edits beaten | 8 ± 3 points | +6.0 (0.827 against 0.767) | held, near the low edge |
| The same after taking out repetition | at least +3 | +3.2 | held, by a hair |
| Form: swapping 8-note blocks | at least 8 | +2.2 | killed |
| Rhythm: swapping adjacent lengths (reading) | 4 ± 2 | 0.0 | no gap |

## The mathematics added
Fourier magnitudes on the circle of twelve pitch classes; phase drift on the circle of fifths; a contour barcode (persistence of the line's valleys); repeat geometry (how repeated notes sit). The Fourier magnitudes reached the top 25 without being picked; repeat geometry gave the first pick; the phase drift and the barcode did nothing; the chant score, tested on its own, was killed.

## Brainstorm
See brainstorm.md (its table): Geometer (repeat geometry, phase drift, barcode), Listener (chant, figure return, heads and tails), Inventor (self-consistency peak, rhythm peak, form peak), Skeptic (the lead is pitch-class entropy in disguise; the sharper fit agreed).

## First principles
first_principles.md. The plainest form left: songs whose notes carry less information are taken up a little more; repeated notes add nothing yet shown. Next killing test (run 17, the one counted test at .05): repeated notes with pitch information and beat length held, all songs with a beat time, predicted +0.015; not run tonight because, written after seeing results, it could only be an estimate. Then the arch on all songs (−0.013).

## Coming passes
Run 17 (notes first): the test above, the arch, the engine comparison. Run 18 (paper): counter-evidence (why simpler-pitched songs might be taken up more without being better: ease of singing or arranging). The way out of the seen-songs trap: new within-artist melodies with covers (R11-3). No paywalled papers this pass.

Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0); the Luthier engine, run read only.
