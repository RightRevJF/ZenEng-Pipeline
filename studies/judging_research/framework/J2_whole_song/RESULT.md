# J2, whole-song forms and sameness: result (judging research, 9 Dec 2026)

Rule file `PREDICTION.md` (b4ffdf8e), pushed before any measure or outcome was read. Code (5babcf4a): `measures_j2.py`, `build_lakh_j2.py`, `run.py`. Run of record: the rerun, as `DECLARATION.md` (66fba658) says. The first run is kept in `result_first_run.json`. Its verdict code (run 15's) asked more of the conditional logit than my rule does, and statsmodels was missing. With statsmodels 0.15 installed the logit ran, and **both runs give the same verdicts**. Every number is in `result.json`, and the notes side (before the join) is in `notes_side.json`.

**Proof set:** 5,856 Lakh songs with a value (5,735 within artist; SAME_BAR 5,835), whole songs as played, on the LPD-5 skyline. The rebuilt caches matched earlier passes: the notes side's sha256 is 4be56290…, and the controls cover 5,865 songs as in run 12. K = 4, α = .0125. Power before the join was 0.35 for each, so all four count. No measure correlated with length, events, pitch-class entropy or chord repetition at |ρ| ≥ 0.70. The largest was SAME_BAR with chord repetition, at 0.43.

## The tests
| Test | Predicted | Came out (β, SE, p) | Halves | Logit | Verdict |
|---|---|---|---|---|---|
| T1 **contrast of register** (SD of each 8-bar window's median pitch) | +0.03 | **+0.034** (0.013), p = .010 | +0.051, +0.015 | +0.12, converged | **passed** (a lead on seen songs), landing on its number |
| T2 contrast of density (SD of ln notes a beat across windows) | +0.03 | −0.000 (0.013), p = .98 | +0.013, −0.011 | did not converge | **killed** |
| T3 return (windows that come back nearly unchanged) | +0.03 | −0.025 (0.013), p = .052 | −0.030, −0.022 | −0.09 | **killed**, and leaning the other way |
| T4 exact bar sameness | −0.03 | +0.003 (0.017), p = .87 | 0.000, +0.006 | +0.01 | **unsettled** (the range just reaches −0.03) |
| E5 the composite's spectral term: first 16 bars / whole | +0.03 | −0.009 / −0.013 | | | estimates; neither form goes the way the composite assumes |
| E5 the composite's memory horizon: first 16 bars / whole | +0.03 | +0.009 / +0.004 | | | estimates; both near zero |

## What it means, in plain words
- **One whole-song property carries known answers on Lakh: how far the tune moves between registers over the song.** Songs whose 8-bar stretches sit at different heights (a verse low, a chorus high, a bridge elsewhere) are covered more often by other artists than the same artist's flatter songs. The effect is +0.034 SD per SD, as predicted, with both halves and the logit agreeing. It is small, and it is a lead on seen songs, not a law.
- **Changes of density do not carry it, and nor does coming back.** Windows that return almost unchanged go, if anything, with *less* uptake. Exact bar copying shows nothing either way. So "sameness" as copying is not what Lakh's covers punish. What they reward is **movement in register between parts of the song**.
- **Reading the composite's terms over the whole song does not rescue them.** Neither the spectral term nor the memory horizon goes with uptake, read on the opening or on the whole song.

## On J1's rows (test 3, a reading)
| Row (mark) | Register contrast (Lakh percentile) | Exact bar sameness (pct) | Return (pct) |
|---|---|---|---|
| S52 (nine) | 1.92 (20) | 0.19 (20) | 0.00 (0) |
| S54 (nine) | 5.29 (73) | 0.48 (62) | 0.14 (72) |
| S55 (nine) | 3.35 (44) | 0.39 (47) | 0.00 (0) |
| S70 (6.6) | 1.90 (19) | **0.72 (92)** | 0.18 (77) |
| S76 (6.4) | **0.50 (2)** | **0.82 (97)** | **0.91 (100)** |
| V3 (5.5) | 2.53 (30) | 0.25 (26) | 0.13 (69) |
| V4 (unrated) | 2.68 (32) | 0.21 (22) | 0.13 (69) |
| the original Gardener (unrated) | 2.81 (34) | 0.20 (21) | 0.13 (69) |

By J1's rule (all 11 pairs), **no J2 measure orders the rated rows as the marks do**: register contrast gets 8 of 11, density contrast 8, exact sameness 7 (less counted as better, as predicted), and return 3. So register contrast meets test 2 on Lakh but **fails test 3**. One nine (52, a quiet 6/8 ballad) is as flat in register as song 70. The test is too coarse to put 52 above 70.

Two readings that are worth saying, though they rank nothing:
- **Song 76 is the outlier the raters heard.** Its register hardly moves (2nd percentile of Lakh), its bars are copied (97th) and its windows return almost whole (100th). That is "the same 16 bars six times", measured. Song 70 is the second most copied (92nd).
- **V3, V4 and the original Gardener are almost the same song by these measures** (register 2.5 to 2.8; sameness 0.20 to 0.25). The melody's large-scale shape does not separate them, just as no measure in J1 did.

## How firm, and what this cannot say
- The pass is on **seen** songs. Every Lakh song has been joined to covers before, though never against these measures. It is a lead to take to the McGill hold-out under its own rule file, not a discovery.
- **The skyline is not the voice.** On Lakh, register contrast mixes the melody with the top of the accompaniment, because the skyline takes the highest of piano, guitar and strings. Part of T1 may therefore be **the arrangement moving between sections**, which is J3's question. J3 should test register and texture change in the accompaniment separately from the voice.
- The effect is small (+0.034 SD). Inside the framework, it is one property that meets test 2, and it cannot judge a song alone.

## For the other windows
- **Maintainer:** register contrast across the whole song is the first whole-song melody property to carry known answers out of sample (Lakh, a lead). It **failed test 3** on our six rated songs, so by the plan it ranks nothing yet. The composite's spectral and memory terms, read whole, carry nothing on Lakh.
- **Research vectors (R3):** copying and return are not what Lakh punishes or rewards. Movement between registers is. A sharper recipe for "contrast that carries a song" (where in the song it happens, and how large, against how much returns) is what R3 could hand over next.

Credits: Lakh MIDI / LPD-5 (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0) via run 07's table; the composite's code and calibration (`lib/carol`, `lib/pop`).
