# P1's 11 places split damaged against sound; FIT_NO_PITCH and FIT_ACCENT read on each half (rule file; judging research, 15 Dec 2026, extra pass run early by the maintainer)

**Mantra: engine checked** (test songs' WHY_FIT_NO_PITCH.md section 3, prediction 1; songwriting's 11:27 wording of the split; `pr03.py` at c5d3a653, blob 2ed263c9, forbids 1 and 2 as coded; the readings of record in `../pr03_fit23/result.json`); **goal** (does the lead behave as a floor, as derived, or as something more?); **mathematics first** (the split is fixed and pushed before the count; the count is one join).

PIN: 803a4bb6

## What is already known, said first
- **FIT_NO_PITCH's and FIT_ACCENT's pair-by-pair results at P1 are of record** (10:17 pass): FIT_NO_PITCH right at 10 of 11, wrong only at pair 21; FIT_ACCENT wrong at 1, 16, 17, 21. Nothing in this count is a new reading of either measure. What is new is the split, and which side is damaged where only one is.
- **The split was computed by `split.py` before this file was written**, in this pass. It is side-blind (each pair's two sides read in file-name order; only the number of damaged sides is written to `split.json`), so no side was joined. It is pushed with this file, unchanged, before `count.py` runs.

## The split (test songs' definition, as songwriting adopted it at 11:27)
- A side is **damaged** at a place when PR03's forbid 1 or forbid 2 fires on any line `read_line` reads with a syllable in the place's bars (forbid 1: the nucleus off the beat and the line's shortest syllable; forbid 2: the last stressed syllable shorter than the median stressed syllable). Otherwise **sound**.
- Classes: **damaged/sound**, **sound/sound**, **damaged/damaged**. Beside, not of record: a literal reading (any stressed syllable off the beat and shorter than the line's median).
- From `split.json`: damaged/damaged 6 (1, 2, 3, 16, 20, 21); sound/sound 3 (8, 17, 19); damaged/sound 2 (18, 18b).

## Predictions (test songs', maintainer 12:15)
1. **damaged/sound:** FIT_NO_PITCH prefers the sound side and the writer kept it. Read: how many of 2 the writer kept the sound side; FIT_NO_PITCH's right count.
2. **sound/sound:** FIT_NO_PITCH is a coin. **Verdict rule:** with fewer than 5 pairs no count differs from a coin at one-sided .05 (3 of 3 is p .125), so **no reading**, whatever the count. At 5 or more, right at p < .05 breaks the derived account.
3. **damaged/damaged:** no prediction (both sides carry damage; the principle gives no order). Reported.
- FIT_ACCENT read on each half the same way, reported. Alpha: none spent (count rules only; nothing here is counted toward a measure's standing).

## What it cannot say
- The split is coarse: places run 4 to 32 read lines, and one forbid anywhere marks a side, so most places are damaged on both sides. A finer split (damage counted line by line, or only on lines that differ between the sides) is not this rule and would be read only under its own file, on places no measure has seen (songwriting's PREDICTION files from song 79).
- Eleven places are about seven decisions; the marks are the scansion's.

## Run once
`count.py` refuses unless this file, `split.py`, `split.json` and itself are committed and pushed. One run; if it does not do what this file says, the first run stays of record and both are reported.
