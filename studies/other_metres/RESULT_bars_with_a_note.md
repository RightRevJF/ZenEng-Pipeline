# What the bars that hold a note depend on: the result

28 November 2026, 14:24 ET. Rule: PREDICTION_bars_with_a_note.md (365cbd3), before the code. Every figure from `RESULT_bars_with_a_note.json`, written by `count_bars_with_a_note.py` from the six records of RESULT_261 (no run).

| Pick | Slot bars | Silent slot bars | Spill bars | Bars with a note |
|---|---|---|---|---|
| 55, seed 13 | 142 | 21 | 0 | 121 |
| 55, seed 14 | 142 | 13 | 0 | 129 |
| 55, seed 15 | 142 | 18 | 0 | 124 |
| 49, seed 13 | 128 | 16 | 1 | 113 |
| 49, seed 14 | 128 | 11 | 1 | 118 |
| 49, seed 15 | 128 | 3 | 1 | 126 |

The identity (slot bars minus silent plus spill) holds exactly in all six.

**Where the silent bars are:**

| Slot, syllables a slot bar | Lines | Mean silent bars a line |
|---|---|---|
| 2 bars, under 2 | 3 | 0.0 |
| 2 bars, 2 to under 3 | 66 | 0.0 |
| 2 bars, 3 and over | 138 | 0.007 |
| 4 bars, under 2 | 12 | 1.25 |
| 4 bars, 2 to under 3 | 87 | 0.759 |

0.829 of silent bars are the slot's last bar; none are its first.

**The mark: missed.** The rule taken from song 55's picks predicts 107.5 bars for each of song 49's; the true counts are 113, 118, 126 (off by 4.9, 8.9, 14.7 in a hundred; the line was 4). The silent bars of a four-bar slot vary by build (song 49: 16, 11, 3 across seeds), so line counts alone do not give them.

**What it does show, and it is enough for 749.264:**
- **A two-bar slot is never silent** (one bar in 207 lines). A dense lyric's slots are all two bars (song 68's are), so for a dense lyric bars with a note are the slot bars plus a little spill, and the plan's own density is the table's figure to within the spill.
- **Silent bars are the last bar of four-bar slots.** So giving a dense line more bars (749.243's move) lowers the plan's density but, where the added bar stays silent, not the table's. The lever that lowers the table's figure on a dense lyric is fewer notes, which is the melisma share.

**Expectation:** "most silent bars are the last bar of a long slot; spill rare": right. "The mark is met": wrong.
