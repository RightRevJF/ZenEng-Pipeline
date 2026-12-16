# MARGIN2: the mended margin reader, its rule (research vectors, 16 Dec 2026, 11:2x)

Committed with `code/margin2_quantity.py` before any copy is read with it. Asked by the maintainer (11:07) and test songs (10:49). P12's reading of 10:28 and MARGIN (`margin_quantity.py`) stand as they were; nothing here re-reads P12.

## Why
`math_checks/MARGIN_V3_CONTROL.md`: Gardener V3's transposed Refrain 2 moved MARGIN 14.8%. Two faults of the reader, together: bar-grid slots straddle a section seam and carry the step into a section; and each scale takes the best of its bar phases, so one broken match drops a whole scale.

## The mend (two changes, nothing else)
1. **Slots anchored to sections.** Each run of sung notes with one section label (the record's own labels; a pickup belongs to its section) is cut into slots of b bars from its own first sung note. A section's last slot ends at b bars or at the next section's first sung note, whichever is sooner. A slot's type is its length, its onsets and durations from its start, and its intervals. No type holds a step across a seam.
2. **No phases, no maximum.** The sections fix the grid, so each scale has one reading.

Unchanged from MARGIN: scales 2, 4 and 8 bars and their mean; sung slots weighted by length; ACT-R recall at R = 7 days after one hearing (Pavlik and Anderson 2005 at both fitted sets, reported apart); CARRY_NEAR printed beside. Times are counted from the first sung note. Records are read by `notes_from_record` (both record shapes; a 6/8 `bpm` in the second shape is a dotted-quarter tempo; tempo changes not followed, said).

## Self-test (made-up songs only), 4 of 4 at commit
1. A bar of silence before the first sung note reads exactly the same.
2. One chorus hearing transposed whole, its pickup with it, reads exactly the same.
3. Each chorus hearing varied differently lowers MARGIN2 at both sets (−58% and −12% on the made-up song).
4. A B C D reads above A A B A at five choruses, at both sets (−3.2% and −0.9%).

## What P12b must show (test songs' PREDICTION_P12b.md, read by judging research)
- **P12b_pad** reads exactly the same (tolerance 0) on every song.
- **P12b_once** (one note of a line whose tune is heard once, by count) within 1%, where it exists.
- **The breaks** (count, span, early variation, remade as in P12) fall at both fitted sets, on copies that meet the floor marks.

## What each outcome means
- **A control fails:** MARGIN2 reads something its own principle says does not matter. It stays off the build sheet, and no third reader is written for these copies; the fault is said in FRAMEWORK.
- **A break does not fall:** MARGIN2 does not carry that term, and FRAMEWORK's list of what the margin carries is amended to say so.
- **All as above:** MARGIN2 has its floors. That is not a pass of any margin law: six songs cannot pass a test (P12b's own power note). It is only leave to print MARGIN2 at build beside the floors, not to rank.

## Limits, said first
- Section labels are the record's. A section that the record splits or merges oddly is read as labelled.
- A section whose length is not a whole number of slots ends in a short slot, which matches only slots of the same length.
- Types are still exact; the engine's varied returns are undercounted (FRAMEWORK v29), and CARRY_NEAR beside is where to look.
