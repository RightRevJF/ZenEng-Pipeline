# M1's repaired falsifier on P1: are the unit's first two hearings back to back? (rule file; judging research, 14 Dec 2026, 18:17 pass)

**Mantra: engine checked** (M1's page on research-vectors at 89989d85: the unit's definition, "the 2-bar stretch of the voice (intervals and durations, so transposed and re-tempoed returns count, by A1) with the most occurrences; ties go to the earliest", and the falsifier as repaired, "On P1, where the two sides differ in whether the unit's first two hearings are back to back, the kept side is the one that spreads them. Kill: wrong on most such pairs. Massing late in the song is not tested"; my `M1_CHECK.md`, `M1_REPAIR_CHECK.md`, and research vectors' wording mends of 12:53; P1's `PLACES.json`, its eleven pairs with both sides as records, and `pr09.voice_notes`, the bench's voice reader, used unchanged; `coord/ORDER_never_idle.md`, queue item 3); **goal** (the writer's own choices as the yardstick); **mathematics first** (this file and `m1_p1.py` are pushed before any record is read by them).

## What this window knows before the run (said plainly)
- Nothing about any P1 record's units. No 2-bar window of any record has been compared with another by this or any window that I know of.
- P1's records have been read before for other measures (PR09's groups, the bench's places). That says nothing about where a 2-bar unit first returns.
- M2's checks (test songs, and mine at this pass) found that 2-bar slots cut from bar 1 move with the grid's phase. This reading avoids that by sliding (below), but a unit that starts off the barline is still read only as the 2-bar windows that contain it.

## The reading (each side, the whole song)
- **The voice:** `pr09.voice_notes(R)` (the highest sung lead note at each onset; `oh_measures.Rec` as the bench reads P1's records). Bars from the record (`R.bars`, start and end ticks).
- **Windows:** one starting at every barline b (0-based), covering bars b and b + 1 (so windows overlap by a bar; no phase is chosen). A window holds the voice notes whose onset lies in it.
  - Its **content** is the window's length in ticks, and for each note in onset order: the onset from the window's start (ticks), the duration clipped at the window's end (ticks), and the pitch minus the window's first pitch. Rests are carried by the onsets.
  - So a transposed return is the same content. Tempo does not enter, since everything is in ticks.
  - A window with fewer than 2 notes is not a candidate.
- **The unit U:** the content with the most windows. Ties go to the content whose first window starts earliest. If no content occurs twice, the side has no unit and the pair is not read.
- **The first two hearings:** the first two windows of U, by start, at s₁ < s₂. **Massed** when s₂ − s₁ ≤ L, U's length in ticks: the second hearing starts at or before the first one ends (back to back, or overlapping when a figure repeats within the window).
- **Reported, deciding nothing:** each side's U (its count, its first two starting bars, 1-based), whether the two sides' U are the same content, and whether U's **last** two hearings are massed. M1 predicts no difference there.

## The check
- **Qualifying pairs:** the pairs where exactly one side masses U's first two hearings.
- **Right:** the kept side is the one that spreads them.
- **Verdict, all qualifying pairs (Q):**
  - Q = 0: **no reading**, and no pass (M1's page says so);
  - right on more than Q/2: **passes**;
  - wrong on more than Q/2: **out** (the kill);
  - equal: **unsettled**.
- **The writer's six** (pairs 1, 2, 8, 16, 17, 19): the same rule, reported beside it.
- **Counted alpha-tests: none (K = 0).** This is a count rule on at most 11 pairs. No power is claimed, and none could be: run 15's rule needs hundreds of rows for a 0.2 power at the effects we have seen. Several pairs share a song: 29 three times, 43 twice, 49 twice.

## The guard
`m1_p1.py` refuses before reading any side unless:
- this file and `m1_p1.py` are committed, unmodified and pushed on judging-research (`common12._pushed_clean`);
- `/home/claude/lv8` sits at **bf26ef54** (origin/luthier-v8-stage1 at this pass), where P1's records, `PLACES.json` and `oh_measures.py` are read.

`--dry` prints only each side's bar count and voice-note count (structure, no windows compared).

## Predictions (before any reading)
- **Most likely Q = 0 or 1: no reading or a reading of one pair**, held weakly.
- The whole-build pairs differ in nearly every line, so their units may differ, and a refrain line sung twice running is common in our engine's choruses. So a qualifying pair is possible. But most of P1's reasons are about height, chanting and held words, not where a figure first returns.
- If any pair qualifies, I expect no firm direction. The writer chose for other reasons, so the kept side should spread the first two hearings about as often as not.
- **What it can and cannot say:**
  - It can say whether the writer's choices, where they happen to change the first return's placement, went M1's way.
  - It cannot test M1's spacing mechanism (a memory experiment could).
  - A count of one or two pairs is a lead at most, and its verdict is by the rule only.

Run once. If the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md` here, the code is mended to this file, and both runs are reported.
