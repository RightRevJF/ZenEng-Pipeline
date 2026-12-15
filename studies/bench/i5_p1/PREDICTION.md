# I5 on P1: does the kept side keep its colour off the costly words? (rule file DRAFT; judging research, 15 Dec 2026)

**Mantra: engine checked** (test songs' I5 page and `i5_share.py` on main, blobs pinned in `measure.py`; this window's `math_checks/I568_SECOND_CHECK.md`, which sent I5 to P1 under this rule; `PLACES.json` and `oh_measures.Rec`, read for structure only); **goal** (the writer's choices as the yardstick); **mathematics first** (`selftest_measure.py`: the page's I5-a, I5-b, I5-c through the adapter, 6 of 6; `dry.py`: classes only, no CO read).

PIN: 803a4bb6

## The reading (each side), `measure.py`, test songs' code unchanged
- **Blobs:** `i5_share.py` 61e76991a632, `i1_frame.py` a35d703d3c30 (main 5839383e / 2ae0409f; the same blobs the second check read at 3ad09708). Any other blob refuses.
- **The place's lines:** the record's lines (section, line) with more than half their notes in the place's bars. The dry pass finds these are exactly the lines `PLACES.json` names, on both sides of all 11 pairs.
- **Words:** pr03's rule for plain records (all P1 records are plain): a new word where the text or the line changes; a note with no text continues the word before it. T is read on each word's last note, as the page states. Each section is parsed whole by spaCy 3.8 `en_core_web_sm`.
- **Keys** (the same on both sides of every pair): song25 A minor, its choruses and tag C major (songbook p25); song29 and its seed D♭ major, E♭ major from Verse 4 (the record's own turn); song43 A minor (songbook p45; the record gives no mode); song45, song49, song49v4 G major (the records hold G throughout); song51 A major; lyric60 A major; lyric60.nochant B major (record keys).
- **Channels** (summed over the place's lines): **CO** (of record; lower kept), NEG_AVOID (−AVOID over the place's lines), CO_SQ, CO_MIN, E, T_SUM.

## Which pairs count (`measure.pair_filter`, symmetric: it never knows which side is kept)
- **Counted by CO:** the words the same at the place, the same line breaks, the same parse, **each line's multiset of tonal costs the same**, and a word with S > 0 whose tonal cost differs.
- **Counted by AVOID:** the same notes at the place, different words.
- **Reported apart:** line breaks differ; tonal total differs (the main effect); same totals but a different multiset.
- **Left out:** words and notes both differ; nothing at a costly word differs.
- **The dry pass (`dry_output.txt`), before any reading: 0 of 11 counted.** All 11 pairs have the same words at the place and equal line breaks, and in every one the tonal total of some line differs: the colour was added or removed, not moved. This is the second check's warning, now counted.

## The count (`count.py`, on p1h's `result.json`)
- **Right:** kept side's CO below the set-aside side's by more than 1e-12 (AVOID higher for the AVOID kind).
- **Verdict, as the page states:** p1h's B1 over all 11 places (passes at 9 or more right, out at 6 or fewer) and the writer's six (passes at 6 of 6), a pair not counted being not right. **If none qualify: "P1 cannot read I5, and that is no pass."**
- **Beside, per pair (the second check's list):** class and why, CO, CO_MIN, E, CO_SQ, NEG_AVOID on each side, line breaks equal or not; and for counted CO pairs, how many CO_SQ orders as CO does.

## Predictions (before any reading)
- **No reading. P1 cannot read I5, and that is no pass**, fixed by the dry pass: no pair qualifies.
- The run is made only to print the values the second check asked for, beside the verdict. They are prints and decide nothing.
- **Alpha:** no test is made. With 0 counted pairs there is nothing to test; B1 is a count rule, not an alpha test.

## What it cannot say
- Whether the writer weighs how easily sung words are understood (axiom 5). P1's choices change which notes are sung, not where a colour falls.
- Anything across songs (the page's own limit), or about colour moved onto a word's inner note (only the last note is read).

Run once. If the code does not do what this file says, the first run stays of record, the fault goes in `RUNS.md`, the code is mended to this file, and both runs are reported.
