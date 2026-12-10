# P5 result: no reading follows players' favourites between two arrangements of one song (maintainer, 10 Dec 2026, 14:25 ET)

Rule and predictions: `PREDICTION.md` (b04e720, before any note was read). Code: `run_p5.py` (committed before reading; two bugs of mine, a missing key and a line my own edit cut, were mended before any reading came out: both failed runs read 0 scores). Run of record: `result.json`.

**Read:** 1,271 of 2,462 scores (refused: the metre changes 347, metres other than 4/4, 3/4, 6/8 about 480, no voice-like track 57, folk genre dropped). Pairs within a title: about 1,830.

| reading | half A, titles right/wrong | half B, titles right/wrong | B share | verdict |
|---|---|---|---|---|
| PART_MOTION | 82/82 | 84/86 | 0.494 | **out** (predicted pass: wrong) |
| SUPPORT | 64/59 | 65/72 | 0.474 | out (predicted none: right) |
| ENTRIES | 77/77 | 76/85 | 0.472 | **out** (predicted pass: wrong) |
| OFF_VOICE | 85/72 | 93/80 | 0.538 | unsettled, p .36 |
| RANGE_SPREAD | 67/70 | 68/70 | 0.493 | out |
| number of tracks | 76/65 | 65/78 | 0.455 | nothing (predicted above 0.55: wrong) |
| notes a bar | 85/79 | 83/86 | 0.491 | nothing |
| length in bars | 80/66 | 88/66 | 0.571 | p .09: longer arrangements are favoured a little |

**What it shows.** Between two arrangements of the same song, the one players favoured more does not read higher on any reading we hold. Not even size (tracks, notes a bar) follows favourites. **What it does not show:** that the readings are worthless. Two readings are possible and this test cannot tell them apart: (1) favourites per view on a score site is mostly not about the arrangement's notes (the page, the uploader, the instrument asked for, the difficulty), so the "ear" here is a poor ear; (2) the readings see damage but not preference. PART_MOTION and SUPPORT still pass every damage test.
**The lesson for the plan:** an ear's choice must be a clean one. P1 (the writer's own rejected and kept builds) and P2 (which tune a congregation kept for the same words) are cleaner ears than a favourites button. P5 is closed.
**Data note:** PDMX.csv and mid.tar.gz are in /home/claude/corp/pdmx on the maintainer's machine, outside the repository. Hymnary's tune export (CSV) is reachable from here at one request per six seconds; its MIDI and XML files sit behind a bot shield and were not taken.
