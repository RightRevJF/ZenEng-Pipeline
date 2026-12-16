# FORMULAS' range law, as judging research reads it (rule mapping; judging research, 16 Dec 2026, 02:17 pass)

**Mantra: engine checked** (`reports/formulas/rules/RANGE_RULE.md` on branch formulas at 3d08040d, written 15 Dec before any reading, with research vectors' 23:4x addition; the maintainer 22:00 and 01:04: the rule taken as written, the hymnal's licence first, PD or CC0 only, never Hymnary or TheSession); **goal** (one derived fact of FORMULAS read on a bench that could kill it); **mathematics first** (this file, `range_law.py`, `crowd_classes.json` and `LICENCE_openhymnal.md` committed and pushed before any span is read; `--run` refuses otherwise).

**Already seen before this file:** the hymnal's headers (licence lines, folders) and the note counts of each tune (`dry.json`: CROWD 266 tunes, median 52 notes; SOLO 77, median 311). No span, highest or lowest note has been computed on either class. CoCoPops spans: PR06 and P-b read section heights and bands on the same records (12 and 15 Dec), never whole-song spans.

## The rule, clause by clause
| RANGE_RULE.md clause | How it is read here |
|---|---|
| CROWD: every tune in the Open Hymnal Project as the project holds it, public domain | The files of the OHP mirror (d35811b2) whose own header states the tune public domain (`LICENCE_openhymnal.md`); 299 files. **Each tune counted once** (the first file by path for each tune name, 266 tunes): "every tune" read as tunes, not settings, since the same tune under two texts is one tune. Every file is printed beside (`beside_every_file`), not read for the verdict. |
| The tune is the top line of each setting | Voice S1V1, or S1 where the book writes the treble staff as one voice; the top note of any chord; tied notes one note; repeats as written, not expanded (`top_line`, selftest 9 of 9). |
| Left out by the book's own labels: choir alone, solo, descant, round | The Choir folder (4 files) is left out. No other score carries such a label in its title or topic lines. "Tallis' Canon" is the name of a tune the book sets for the congregation, not a label of use; it stays. |
| Licence | Two scores whose headers name a copyrighted tune are left out (above); decided from headers only. |
| SOLO: every one of the bench's 77 CoCoPops records; the lead vocal line as the record gives it | `bench_ok` (77 of 100, as every bench reading); sung notes by pab.py's rule (the lead spine names a voice, or the note carries a syllable), graces kept (a performance's ornaments are confound 4, named by the rule). |
| A second SOLO collection of the hymnal's era, printed apart | Not held lawfully this pass; none read. |
| A tune under 12 sung notes is dropped | None is (dry count). |
| S_full; S_matched with 200 windows, lengths from CROWD's note counts, seed 20261216 | As written (`matched`), one `random.Random(20261216)` over the SOLO tunes in file order. |
| d90 (90th percentile, numpy's linear), permutation 10,000, seed 20261216, one-sided, α .05 | As written (`perm`; p = (count of shuffled d ≥ observed + 1) / 10,001). |
| Pass: d90 > 0 with p < .05 on S_full, and d90 > 0 on S_matched. Kill: d90 ≤ 0 on S_full. Else unsettled. Under 30 in a class: no pass | As written. Both classes hold more than 30. |
| Printed beside | Medians and their differences (full and matched), 75th/90th/95th percentiles and the largest span, the common window (99th percentile of highest notes minus 1st percentile of lowest, over the class's 95th-percentile span), the CROWD top and bottom IQRs, the share over 12 semitones. |

## Prediction (FORMULAS' own; this window adds none)
The law predicts d90 > 0 (crowd tunes narrower at the wide end), with p < .05, and d90 > 0 on S_matched. **A pass is weak** (confounds 1 to 4 all push toward it: style and era, trained voices, editors, transcribed ad-libs); **a kill is strong.**

## What it cannot say
A 19th-century hymnal against 20th-century singles differs in far more than who sings. Written pitch in the hymnal is sounding pitch for a congregation; CoCoPops' transcriptions follow the record. A pass says the direction held against one contrast with the confounds on its side; it derives no level. Nothing here ranks songs.

## Run once
If the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this rule, rerun, and both are reported.
