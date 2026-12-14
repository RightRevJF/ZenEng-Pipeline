# PR09's GROUP_SPAN at P1's places, at the songs' own tempos (rule file; judging research, 14 Dec 2026, 02:17 pass)

**Mantra: engine checked** (`../pr09/PREDICTION.md`, f192610f, unchanged: the voice, the boundaries, the groups and GROUP_SPAN exactly as there; `../pr09/RUNS.md` and `RESULT.md`, run 2 of record; `studies/ears_to_notes/P1/TEMPOS.json` at bda56d49, the songbooks' tempos, the same file as taken onto luthier-v8-stage1 at 2f79ee73; the maintainer's posts of 13 Dec 18:35 and 21:40: "GROUP_SPAN is then read at the writer's places under a fresh rule pushed first. It stays unsettled on B2 and failing on B4 whatever P1 says; the reading is for the record, and for song 45's place"); **goal** (the writer's own choices as the yardstick, read at the songs' real speed); **mathematics first** (this file is pushed before `pr09p.py` or `pr09_places.py` reads any record by it).

## What this window knows before the run (said plainly)
- **Run 1 of PR09 read B1 at a made-up 100 bpm and got 7 of 11, and 2 of 6 on the writer's six (void).** Both counts are known to this window; the second was looked up in `result_run1.json` while this file was being written, before it was committed, and the writer's-six prediction below takes it in. Its pair-by-pair rights are in `../pr09/result_run1.json`, which this window wrote and has seen.
- **Song 45 (pair 19), by arithmetic in `../pr09/RESULT.md`:** at ♩ = 72 the kept side's held "room" group runs about 4.2 s, over 3 s, and the set-aside line about 1.7 to 2.1 s. So pair 19 is expected **wrong** on GROUP_SPAN. This is known, not predicted.
- Nothing else has been read at these tempos.

## The reading
Exactly `../pr09.py`'s `analyse`, `place_cost` and `song_cost`, with one change, **the clock**:
- Each record's quarter tempo comes from TEMPOS.json (`quarter`), keyed by the record's file name. Song 60's records state ♩ = 116 themselves, and TEMPOS gives the same.
- **Where TEMPOS gives `by_section`** (songs 29 and 51), each bar takes its section's tempo. The bar ranges are the songbook's, 1-based, as TEMPOS states them; bars outside every range take `quarter`. A ramp ("116 to 132") takes the mean of its two ends for every bar of the section (stated, not read). Song 29's "Refrain 3 (bars 69 to 76) and coda" is bars 69 to the record's last bar. Song 51's tempos are the written ones (written at double tempo, felt at half): seconds are clock time, and the written tempo is the clock's.
- Seconds between two ticks are summed bar by bar: (ticks in the bar) × 60 / (12 × the bar's tempo).
- Checked before this file (structure only, no reading): the set-aside and kept records of songs 51 and 29 (both 29 sets) have the same form, section for section and bar for bar (194 and 80 bars). So the songbook's sections apply to both sides.

## The check
**B1, BENCH.md's count rule, unchanged:**
- Over the 11 pairs, a pair is **right** when the set-aside side's cost at the place is above the kept side's by more than 1e-12.
- **All 11: passes at 9 or more, out at 6 or fewer, else unsettled.**
- **The writer's six (1, 2, 8, 16, 17, 19): passes at 6 of 6, out at 3 or fewer, else unsettled.**
- Of record: **GROUP_SPAN** (P = 3 s). Reported beside it, deciding nothing: GROUP_SPAN_P2 (P = 2 s); the page's five "goes nowhere" pairs (8, 17, 18, 19, 20) on GROUP_SPAN; song 45's groups and spans at its places on both sides.
- OVERFULL counts groups, not seconds; it is unchanged from run 2 and not re-read.
- **Counted alpha-tests: none (K = 0).** B1 is a count rule. No power is claimed: 11 pairs.

## The guard
`pr09_places.py` refuses before reading any side unless this file, `../pr09p.py`, `pr09_places.py`, `../pr09.py`, `../BENCH.md` and TEMPOS.json are committed, unmodified and pushed on judging-research, and `/home/claude/lv8` sits at the bench's pin **803a4bb6**. (Checked: `git diff 803a4bb6 2f79ee73` on P1's records, PLACES.json and `oh_measures.py` is empty. TEMPOS.json is read from judging-research, where it was written.)

## Predictions (written before any reading at these tempos)
- **All 11 on GROUP_SPAN: unsettled (7 or 8 of 11)**, held weakly. Most of these tempos are slower than 100 (29 at 66, 45 at 72, 25 at 81, 49 at 84), so more groups cross 3 s on both sides, and ties at 0 should turn into differences of either sign. I expect the count near run 1's.
- **The writer's six: out (3 or fewer of 6)**, held weakly; pair 19 wrong (known, above); run 1 had 2 of 6 at 100 bpm.
- **The five "goes nowhere" pairs: 2 or 3 of 5**, no firmer.
- **What it can and cannot say:** P1 is the writer's choices, not a rating. Eleven pairs, several from one song (29 three times, 43 and 49 twice). A pass here would not lift B2 (unsettled) or B4 (fails); the maintainer has said so. A wrong pair 19 is a caution for GROUP_SPAN as a floor: the writer's held word makes a long group.

Run once. If the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md` here, the code is mended to this file, and both runs are reported.
