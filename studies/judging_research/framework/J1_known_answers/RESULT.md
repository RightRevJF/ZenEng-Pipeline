# J1, the known-answers table: result (judging research, 9 Dec 2026)

Rule file: `PREDICTION.md`, pushed at f5e2ec74 before any measure was read on a rated row. Code: `run.py` and `../common_fw.py`. Every number is in `result.json`, and the whole table is in `table.md`. One run of record. The first attempt stopped on a crash in the construction-pair step (some of song 32's exact notes carry no time) before anything was written. The fix leaves those notes out of the rhythm clip only, as the rule's "read on those lines" allows, and the run was then made once.

## The rows that could be read
All six rated songs could be read whole, so the table has 11 counted pairs. By the rule, the chance of a measure getting all 11 right by luck is 1 in 60.

| Row | Record | Mark | Sung notes | Parts |
|---|---|---|---|---|
| S52 | rebuilt by `build_p62.py` from the committed `melody_shaped.json` (third edition) | nines (9) | 385 | 4 |
| S54 | `melody_l7_p64.py 1000 main` rerun: **reproduced** order 63a84b18e7dc, same code sha; `pick_p64.py d12c2728e6f1`; `build_p64.py` | nines (9) | 471 | 7 |
| S55 | rerun **reproduced** order 000c3f344509; `pick_p65.py 8fcba32b9784`; `build_p65.py` | nines (9) | 361 | 7 |
| S70 | `songs/p80/lyric70.run.song.json` | 6.6 | 440 | 5 |
| S76 | `songs/p86/lyric76.run.song.json` | 6.4 | 354 | 4 |
| V3 | `studies/production/song32/fourteenth_reading.song.json` | 5.5 | 250 | 3 |
| V4 | `songs/p32/v4/...v4.song.json` | not rated | 250 | 3 |

Every row is still provisional until S1 says these are the records that were rated. That matters most for S52's edition and for whether 70 and 76 went out as their `.run` records.

## Verdicts by the rule
**No column orders the rated songs as the marks do.** One column comes close ("mostly"), and 28 do not.

| Column | Pairs right (of 11; native composite of 7) | Verdict |
|---|---|---|
| the composite, native (verse 1 + refrain 1) | 0 of 7 | does not: it puts V3 (5.5) above every nine, and kills S55 (a nine) at its CMP gate |
| the composite, whole song (every section pair) | 6 | does not |
| its terms, native: spectral, CMP, memory, surprise, realness, fit | 1, 0, 3, 0, 4, 2 of 7 | all do not |
| its terms, whole song: spectral, CMP, memory, surprise, realness | 7, 4, 4, 5, 6 | all do not |
| **fit, whole song** (contour shapes and the chorus's lift over its verse) | **10** | **mostly**: its one miss is S76 over V3 |
| Module 0.4's bands: steps, leaps, gap-fill, tessitura (distance outside) | 0, 3, 3, 6 | all do not; the nines are no more inside the bands than V3 is |
| bands inside; sections inside all four | 2, 3 | do not |
| self-consistency, whole; section mean | 4, 5 | do not: S76 (6.4) and S70 (6.6) score highest, 0.96 and 0.94 against the nines' 0.78 to 0.82 |
| engine-gap readings (repeats, commonest pitch, rhythm figures, phrase range, notes a phrase, note lengths) | 7, 5, 3, 2, 6, 2 | all do not |
| engine-gap readings, mean distance from a typical hit | 1 | does not: the nines are **further** from the typical hit (0.78 to 0.91) than S70 (0.39) or V3 (0.51) |

**The construction pair** (song 32's 15 exact lines against the same 15 lines in V3, for line-level columns): the original's lines come out better on 10 of 13 columns. Its leaps band, rhythm figures and note lengths do not. Against V4 the comparison has no expected order, and most columns tie, because V4 keeps many of the original's lines note for note.

## What the table says, in plain words
1. **The composite fails on coverage, and then on direction.** Its native form reads 20% to 33% of a song's sung notes (S70 0.195, V3 0.236, S55 0.332), and none of S76's, because S76 has no chorus. Read on every section, it still gets only 6 of 11 pairs right.
2. **Self-consistency rewards sameness.** Its own note warned of this ("a line on one pitch scores 0.92"). The two songs the raters called repetitive, "the same 16 bars six times" and "the accompaniment never changes", are the most self-consistent here. On known songs, it measures the fault the raters named.
3. **Sounding like a typical hit is not what the marks reward.** It went the wrong way on covers in run 13 too. The nines sit further from the median hit than the 6s on four of the six gap readings.
4. **Module 0.4's bands do not separate a nine from a 5.5.** All six songs sit inside or near the bands. The bands are a floor (what makes something melody), not a judge of quality, which is what "outside them is outside melody" claims and no more.
5. **Nothing that exists today reads the parts.** Yet the nines carry 4 to 7 written parts, harmony voices and section-by-section arrangement. 70 and 76 carry one chord part, bass and drums, and V3 carries `parts.write`'s stock figures. Every rater's complaint (the accompaniment never changes, block triads, a figure running non-stop, the same bars six times, a mechanical turn) is about something no column here reads. This is the plan's diagnosis, now measured: **the fault is coverage**, and J2 (sameness over the whole song) and J3 (the parts) are where the marks must be found.

## How firm, and what this cannot say
- Six rated songs, from three different makings: the nines (hand production by the songwriting session), the new engine's two packages (70, 76), and one automatic V3. **Marks and making are confounded.** Any measure that separates "hand-produced" from "engine" will order these rows, whether or not it measures quality. So J2 and J3 must prove their measures on corpora first (the plan's test 2), and use these rows only as the last check (test 3).
- Ruling out is firm, because a measure that misorders 5 of 11 known pairs cannot be the judge. Ruling in is not: "fit, whole song" at 10 of 11 is a lead and no more. It is a 4-item checklist (contour shapes and the chorus's lift), and its one miss is between two of the 6s.
- The engine-gap readings were read on whole sections. The real-hit reference is 8-bar clips, and rhythm-figure repetition grows with length, so those distances lean against long sections. That does not rescue them: their order is wrong on the short-section songs too.
- Distinctness was not computed (no pools for the rated songs), as the rule said.

## For the other windows
- **Maintainer:** none of today's inside measures (the composite, Module 0.4's bands, self-consistency, the gap readings) should rank or gate songs for quality. They fail test 3 of the plan. The bands can stay as the floor they are.
- **Songwriting session (S1):** please confirm the records, especially S52's edition and whether 70 and 76 were rated as their `.run` records. If one differs, that row is rerun under this same rule.
- **Research vectors:** R1 to R3 are where the table points. Every rater's complaint falls in the space that no existing measure reads.

Credits: the songs' own build scripts (this repository); the composite's calibration (`lib/pop`).

## Addendum, after the run (12:43 to 13:15 ET): S1 and the maintainer's findings
Written after the result above; nothing in it changes a verdict.
- **The rows are the records that were rated.** S1 (`studies/production/OUTSIDE_MARKS.md`, main 37b7c763) committed the three nines as exported JSON. My S52 rebuild has the **same pickle sha256** (84dd40f1…). My S54 and S55 reruns have the **same lead, harmony and parts, note for note**, as the exports; only the run's metadata, my label for the pick rule and the last digit of two floats differ. S1 confirms 70 and 76 as their `.run` records, rated under a prompt that is on record.
- **The marks are weaker than the table's arithmetic assumes, and I say so plainly.** The nines are "into the nines" (no figure), under a prompt that is not on record. 70 and 76 were rated under a prompt that is on record. V3's prompt is not on record, and V3 carries a key confound (two editions attached). And as the maintainer found (luthier-v8-stage1 e0a3cebe), **V3's accompaniment and chords are the original Gardener's**, almost note for note (piano 473 of 478 events, strings 46 of 46). So V3's 5.5 is not a mark against automatic parts, and **song 32's original has no outside mark at all** (S1). The only real contrast in the marks is the three nines (full hand productions) against 70 and 76 (bare engine records with one chord part). Production and tune are confounded there, and there are 2 to 3 songs a side.
- **What still stands:** the ruling out. A measure that orders 70, 76 or V3 above a nine on half the pairs or more is not reading what the raters marked, however the marks were taken. **What weakens:** the one lead (fit, whole song, 10 of 11). Its one miss involves V3, the row whose mark is least sure. It is still only a lead.
- **Checked against the maintainer's `lib/luthier/whole_song.py`:** verse 1 with refrain 1 agrees (V3 0.896, V4 0.895). His whole-song pairs are each verse with the next refrain; mine are every consecutive pair of sung sections, as my rule file says. So his catch, that V3 and V4 die at the spectral gate on verse 3 with refrain 3, is not a pair in my table. His reader also follows the key change at "Mary" (D major from verse 4). Mine reads one tonic a song, which touches V3's and V4's last pairs (CMP, surprise and realness depend on the tonic). Both are differences of definition, said here. For J2 I will use one shared reader: his, extended where my rule files need it.
