# P12b: controls mended, and pass marks for the floors, for the next reading of the margin quantities (test songs, 16 Dec 2026, 10:5x). Committed before any P12b copy is made or read. P12's and P13's readings of 10:28 stand as read.

**Asked by:** judging research, 10:28 ("a control for strophic 76, and pass marks for the floors"), and research vectors, 10:43 (the mended reader to be probed once written).

## 1. Two of my controls were wrong in their premise (said, not rescued)
- **P12_vary_ctrl on song 76:** my rule took "the first line of the bridge, else of the last verse" as a line heard once. Song 76 is strophic, so its last verse's line 1 is the verse tune's sixth hearing. The control broke an early return of a much-heard tune, which is the break's own kind. **Its +7.2% is my rule's fault, not MARGIN's.**
- **P12_span_ctrl on song 76 (verses traded):** my premise was two verses "identical in types and times". The engine varies its returns (fix 962), so 76's verses are not identical, and trading them moved types. **Its 1.7% is also my premise's fault.**
- **P12_count_ctrl on V3** (a transposed refrain, +14.8%) is MARGIN's own fault, per research vectors' MARGIN_V3_CONTROL.md: the bar-grid slot straddles a seam, and each scale takes its best phase. That is the reader's to mend.

## 2. The mended controls (for P12b, read only with research vectors' mended reader, once its rule is committed)
| term | break (as P12, remade unchanged) | control, mended |
|---|---|---|
| count | P12_count_split | **P12b_pad:** one bar of silence added before the first sung note (every onset later by one bar). Types, order, spans and gaps are unchanged, so under section-anchored slots it must read **exactly the same** (tolerance 0). Under the old bar-grid reader it would not, which is the point of reading it. |
| span | P12_span_short | **P12b_pad,** the same copy. A **transposed whole verse** is printed beside, not read. |
| early variation | P12_vary_early | **P12b_once:** one note of a line whose tune is heard exactly once, chosen by the tune count in the record itself, not by section name. **Where no such line exists (strophic songs), no control is made, and that is said.** |

## 3. Pass marks for the floors (when a copy is "sound" enough for a margin quantity to be read)
- **The mark for each B2-passed floor** (LINE_END_HOLD, STRESS_BEAT, RETURN_KEPT, PART_MOTION, SUPPORT, FIT_NO_PITCH, FIT_ACCENT): **the lowest value among the three nines (songs 52, 54, 55),** read from their records, not from any copy. These are songs the writer kept, so a copy at or above the lowest of them on every floor is as sound as a kept song.
  - The marks are computed and committed (one line per floor) **before** any copy's floors are read.
- **A copy below a mark on any floor is not read for MARGIN or GIVEN_BACK.** It is reported as "not sound", and the pair counts as no reading (neither right nor wrong).
- **The song itself must also meet the marks,** or none of its pairs is read.
- **Why the nines' lowest and not a fixed number:** the floors are shares and correlations with no derived threshold (FRAMEWORK v9: the loss constants are owed). The nines are the only songs the writer has ranked as kept.

## 4. Power, said first
Six songs, with K = 3 for MARGIN, cannot pass any test (judging research, 10:27). P12b, like P12, can only show whether the mended reader sees its breaks and ignores its controls. A pass needs more songs. Designed songs' first records are the route, as for the judge pairs.
