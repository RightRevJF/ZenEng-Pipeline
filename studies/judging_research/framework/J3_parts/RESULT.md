# J3, the parts: result (judging research, 9 Dec 2026)

Rule file `PREDICTION.md` (41cfbb69), pushed before any measure or outcome was read. Code (9ed9b5bd): `measures_j3.py`, `build_lakh_j3.py`, `run.py`. One run of record. Every number is in `result.json`; the notes side (before the join) is in `notes_side.json`.

**Proof set:** LPD cleansed, unmerged (every original track kept). The voice was found in 4,167 of 6,153 files: 1,239 by its track name and 2,928 as the most monophonic upper track. 1,986 files had no voice by the rule and were skipped. That leaves 4,010 songs with a value, about 3,600 within artist. Power before the join was 0.204 for each test, just over the floor of 0.2, so all four count (K = 4, α = .0125). No measure correlated with length, events, texture density, active tracks or chord repetition at |ρ| ≥ 0.70 (the largest was 0.29).

## The tests
| Test | Predicted | Came out (β, SE, p) | Halves | Logit | Verdict |
|---|---|---|---|---|---|
| P1 parts off the voice's rhythm | +0.03 | +0.006 (0.018), p = .73 | −0.006, +0.023 | +0.02 | unsettled |
| P2 instruments entering and leaving across the song | +0.03 | +0.013 (0.018), p = .47 | +0.028, −0.000 | did not converge | unsettled |
| P3 the band moving between registers | +0.03 | +0.013 (0.019), p = .49 | +0.019, +0.010 | +0.05 | unsettled |
| P4 the voice moving between registers | +0.03 | −0.015 (0.017), p = .37 | +0.018, −0.052 | −0.05 | **killed** |
| E5 how busy the parts are (onsets a beat) | none | +0.009 (0.018) | | | estimate |

## What it means, in plain words
- **On Lakh, no property of the accompaniment carries known answers at this size.** All three accompaniment tests lean the predicted way (+0.006 to +0.013), but none is near significance. The tests could only see effects of about 0.03 or more, so smaller effects remain possible and nothing is proved.
- **J2's register lead was not the voice's.** Read on the voice alone, register contrast is killed (−0.015 against +0.03). The band's register change leans the right way but is unsettled. So J2's skyline result came from the mix of voice and band, or from the band. It is not a property of the tune by itself. That weakens J2's lead as a melody rule.
- **Lakh can carry this question only at the edge of its power.** Only 1,239 files name their voice track, and the rest rely on a monophonic upper track, which is often an instrument. Fan-made MIDI arrangements are the transcriber's, not the record's. That is the plain answer to the plan's "say if they cannot": Lakh can just about test the parts, and it cannot settle effects under about 0.03.

## On our songs (test 3, a reading)
| Row (mark) | Off the voice (Lakh pct) | Instruments entering and leaving (pct) | Band's register change (pct) | Busy (pct) |
|---|---|---|---|---|
| S52 (nine) | 0.28 (2) | **1.28 (68)** | 1.81 (40) | 1.85 (24) |
| S54 (nine) | 0.58 (18) | **1.12 (59)** | 1.39 (26) | 1.87 (25) |
| S55 (nine) | 0.60 (22) | **1.21 (64)** | 0.47 (4) | 1.88 (25) |
| S70 (6.6) | 0.44 (6) | 0.37 (11) | 1.52 (31) | 1.49 (9) |
| S76 (6.4) | 0.01 (0) | **0.00 (0)** | 0.28 (2) | 0.67 (0) |
| V3 (5.5) | 0.42 (5) | 0.64 (27) | 4.83 (82) | 1.72 (17) |
| V4 (unrated) | 0.39 (4) | 0.64 (27) | 4.27 (78) | 1.11 (2) |
| the original Gardener (unrated) | 0.44 (6) | 0.64 (27) | 4.82 (82) | 1.72 (17) |

- **Instruments entering and leaving puts all three nines above all three lower songs** (9 of 9 such pairs). Its two misses are 70 and 76 under V3, so by J1's rule it is **"mostly" (9 of 11)**, the best reading on our songs in all three studies. But it is **unsettled on Lakh**, so it has not met test 2, and by the plan it ranks nothing yet. It is also exactly the confound J1 named: the nines were arranged by hand section by section, and 70 and 76 were engine records with one chord part. Song 76's texture never changes at all (0.00, Lakh's lowest), which is the raters' "the accompaniment never changes", measured.
- **Every one of our songs keeps its parts on the voice's rhythm far more than Lakh's songs do** (2nd to 22nd percentile off the voice; 76 at 0). This is a property of how all our parts are written, the nines included. Lakh does not say whether it matters (P1 unsettled).
- **The reader checks out:** V3 and the original Gardener read almost the same (texture identical, band's register 4.83 against 4.82), as the maintainer found their parts nearly identical.

## How firm, and what this cannot say
- Seen songs, and power just over 0.2. "Unsettled" here means "not shown", not "shown absent".
- Our songs' texture readings are made on the record's parts. Lakh's are made on MIDI tracks, where one track can hold several instruments' worth of playing. The scales are close but not the same.
- The confound between making and mark in our six songs cannot be undone with these songs. Only more rated songs with varied production, or a corpus, can undo it.

## For the other windows
- **Maintainer:** no accompaniment measure has passed the plan's test 2 yet. Texture change (instruments entering and leaving) orders our nines above the rest, but it is unproved on Lakh and confounded with hand production. The arrangement work can use it as a reading only, as the plan says.
- **Research vectors (R1):** onset independence, texture change and band register change each lean the right way on Lakh, at +0.006 to +0.013. A sharper recipe could make a test that sees effects of this size. Where in the song the texture changes (at section boundaries, as R1's brief says) is the obvious next recipe.

Credits: Lakh MIDI / LPD cleansed (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0) via run 07's table.
