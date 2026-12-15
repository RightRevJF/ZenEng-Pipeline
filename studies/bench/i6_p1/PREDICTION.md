# I6 on P1: does the kept side's tune mark its own lines better? (rule file DRAFT; judging research, 15 Dec 2026)

**Mantra: engine checked** (test songs' I6 page and `i6_align.py` on main, blob pinned in `measure.py`; this window's `math_checks/I568_SECOND_CHECK.md`, which sent I6 to P1 under this rule; `PLACES.json` and `oh_measures.Rec`, read for structure only); **goal** (the writer's choices as the yardstick); **mathematics first** (`selftest_measure.py`: the page's ALIGN 1.0 and 0.255 through the adapter, and the seam filter on made-up pairs, 7 of 7; `dry.py`: classes only, ALIGN never computed).

PIN: 803a4bb6

## The reading (each side), `measure.py`, test songs' code unchanged
- **Blob:** `i6_align.py` 1dee4b16fd64 (main 2ae0409f; the same blob the second check read at 3ad09708). Any other blob refuses.
- **ALIGN over the whole song**, as the page defines it: TP from the song's whole length, every line start against every inside transition. The notes are every sung note. A line is the record's (section, line).
- **Tonics** (degrees only; the same on both sides of every pair): song25 A, its choruses and tag C (songbook p25); song29 and its seed D♭, E♭ from Verse 4 (the record's own turn); song43 and song51 A; song45, song49 and song49v4 G; lyric60 A; lyric60.nochant B (record keys).
- **Channels:** **NEG_ALIGN** (of record; −ALIGN, higher worse), with N_BOUNDARIES, MEAN_BOUNDARY and MEAN_INSIDE as prints.

## Which pairs count (`measure.pair_filter`, symmetric: it never knows which side is kept)
- **The place's lines:** the record's lines with more than half their notes in the place's bars. The dry pass finds these are exactly the lines `PLACES.json` names, on both sides of all 11 pairs.
- **Seam pair (counted):** the same lines and syllable counts at the place, and a changed pitch that is a line's first or last note.
- **Reported apart:** a syllable-count difference (the page's C); a note-count difference with the same syllables; inside-only changes; lines that differ. **Because ALIGN is song-wide, a seam pair also goes apart if its sides differ in syllable or note counts outside the place.**
- **Left out:** no pitch changed at the place (the page's E).
- **The dry pass (`dry_output.txt`): 5 of 11 counted** (pairs 1, 2, 3, 8 and 19). Pairs 16, 18 and 18b differ in syllable or note count at the place. Pairs 17, 20 and 21 are seam pairs at the place but differ in syllable count elsewhere. Read at the place only, 8 of 11 would count; this file does not use that reading.

## The count (`count.py`, on p1h's `result.json`)
- **Right:** among counted pairs, the kept side's ALIGN is higher by 0.005 or more. **Tie:** a difference under 0.005 (the page's own tie).
- **Verdict, as the page states:** p1h's B1 over all 11 places (passes at 9 or more right, out at 6 or fewer) and the writer's six (passes at 6 of 6, out at 3 or fewer), a pair not counted being not right. If none qualify: "P1 cannot read I6, and that is no pass."
- **Said before any reading:** with 5 counted, B1 cannot pass. All 11 can only be out (5 or fewer right). The writer's six hold 4 counted pairs (1, 2, 8 and 19; 16 and 17 are apart), so at most 4 of 6 right: unsettled at 4, out at 3 or fewer. By WHAT_P1_CAN_SHOW's correction, "out" here means short of the bar, not a kill.
- **Beside:** each pair's ALIGN on both sides with its class; apart pairs' directions are printed and not counted. Also the count among the counted pairs, against WHAT_P1_CAN_SHOW's table (at 5 pairs: pass at 5 of 5, kill at 0).

## Predictions (before any reading)
- **Predicted by the page:** the kept side has the higher ALIGN in more of the counted pairs than not.
- **Expected here:** small differences and some ties, since one changed note moves only a few transitions. Pairs 1, 2 and 8 are one song (29), so they are not independent.
- **Alpha:** no test is made. B1 is a count rule, and the table is a print beside it.

## What it cannot say
- Whether a listener finds the lines (axiom 2 rests on one study, with a failed replication in non-experts), or anything across songs.
- Which change moved ALIGN. The quantity is song-wide, and pairs 1, 2 and 3 also differ outside the place.

Run once. If the code does not do what this file says, the first run stays of record, the fault goes in `RUNS.md`, the code is mended to this file, and both runs are reported.
