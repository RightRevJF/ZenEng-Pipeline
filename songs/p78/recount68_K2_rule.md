# Song 68: K2 read again on the table's own denominator. A description, written before the count

28 November 2026, 13:41 ET. Songwriting session.

**Why:** the maintainer found (a045328a, 13:27) that K2 ("notes a bar") was read in `pool_count.py` as notes over the plan's slot bars (108 for song 68). The table it is marked against counts notes over bars that hold a note (`AB.readings`, "notes a bar"). Song 68's pick is 3.89 on the first and 3.78 on the second, against a line at 3.85.

**What is done:** the same pool count, at the same engine (992a687e), package (`run68_package.env`), lyric copy (`lyric68.run.json`), seed and PYTHONHASHSEED. The only change is K2 = `AB.readings(...)["notes a bar"]` in place of notes over slot bars. It is a re-read of builds already made: the draws are identical, and the pick's fingerprint must equal bc986befea6b. Printed: K2's pool median and how many in 100 meet it; the six-mark share; the pick's K2. The script is a copy in `songs/p78/recount68_K2.py`.

**What it decides: nothing.** Song 68 ran once under the rule written before it (09f5d466). Its result, a six-mark share of 45.5 (missed), stands as recorded, and the song stays spent. This count says only how much of the miss was the measure and how much the melismas. That sizes 749.264 before its marks are written.

**What I expect:** the six-mark share rises but stays under 76.2. The melisma share drawn (16.2) still puts many builds over 3.85 on either denominator.
