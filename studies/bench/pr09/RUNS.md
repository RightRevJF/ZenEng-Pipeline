# PR09 through the bench: the runs (judging research, 13 Dec 2026)

**Run 1** (code d21de240; `result_run1.json`, `more_run1.json`) is kept. **Run 2 is of record** (the code mended to the rule file, below; `result.json`, `more.json`).

## The fault in run 1 (found on checking the files after the result was posted, before any rerun)
The rule file times groups by "the record's quarter tempo, as `pr01.bpm_of` reads it". `bpm_of` does not always read the record's quarter tempo:
1. **Song 76** (`songs/p86/lyric76.run.song.json`, 6/8, `"bpm": 60`). A print-chain record in a compound metre states its tempo in dotted quarters: the engine's own `lib/luthier/band.py` takes 18 ticks a beat at that rate and writes its MIDI at bpm × 1.5. The quarter tempo is 90, so run 1 read song 76's spans 1.5 times too long.
2. **Every P1 record but song 60's** (pairs 1, 2, 3, 8, 17, 18, 18b, 19, 20, 21) states no tempo at all. `bpm_of` then returns its default of 100, which is not the record's tempo. Run 1 read GROUP_SPAN at P1's places, and song 45's spans, at a made-up 100 bpm.

The other six songs are read right in both runs: 52, 54 and 55 by `qbpm` (81, 120, 120); 70 by `bpm` 150 in 3/4; the Gardeners by `tempo[0].quarter` (78).

## The mend (to the rule, not a new rule)
`pr09.quarter_bpm`: a print-chain record in 6/8, 9/8 or 12/8 with `bpm` and no `qbpm` gives bpm × 1.5. A record with no tempo field gives **None**, and the seconds channels (GROUP_SPAN, GROUP_SPAN_P2) are not read on it: a place reads None (counts against, BENCH.md), a song reads None. OVERFULL counts groups, not seconds, and is the same in both runs. Taking those songs' tempos from their folders' notes is not done: the folders give several tempos per song, and choosing among them after run 1 would be a choice made after seeing an outcome.

Nothing in `PREDICTION.md` is changed.

## Other readings touched by the same reader (reported, not rerun)
`pr01.bpm_of` also serves PR01 and PR01b (the 30 ms onset window) and `pr07_more.py`. For PR01 and PR01b the window is floor(0.030 × bpm × 12 / 60) ticks, which is 0 at every tempo under 167, so nothing they read changes. PR07's verdict counts slips in ticks and does not use tempo; its reported **rates a minute and TACTUS for song 76 are 1.5 times off** (60 read for 90), and the P1 records were not read for rates. PR07's standing does not change.
