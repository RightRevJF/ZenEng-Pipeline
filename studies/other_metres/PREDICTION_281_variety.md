# 749.281: where the variety went (rule file, written before any run)

The writer's word, 29 Nov 04:56: songs 52, 54, 55 "all reached into the nines" with outside AI raters; songs 70 and 76 from the new packages got 6.6 and 6.4. "Do whatever it takes to get this fixed ASAP."

## What is already counted (records as they stand, before this file)

V = different sung bar rhythms / bars that hold a sung note. Same = bars of verse 2 whose notes equal verse 1's.

| Song | V | Verse 2 same |
|---|---|---|
| 52 old 6/8 (unset engine) | 0.53 | 2/8 |
| 54 old 4/4 | 0.61 | 4/16 |
| 55 old 4/4 | 0.76 | 4/16 |
| 70 new 3/4 | 0.13 | 16/16 |
| 76 new 6/8 | 0.08 | 14/16 |
| 77 new 6/8 | 0.18 | 15/16 |

## The question

Which switches in the packages carry the fall in V.

## Arms (seen lyrics 70, 76, 77; spent)

- U: the engine unset.
- P: the song's package as recorded.
- M: P without the copying family: LUTHIER_COPY_JOIN, LUTHIER_AGAIN_INSIDE, LUTHIER_AGAIN_REFIT, LUTHIER_AGAIN_RUNS, LUTHIER_AGAIN_WORDS, LUTHIER_SHARED_BARS, LUTHIER_BAR_MEMORY.
- T: P with the trial table and plan switches only removed (LUTHIER_TABLE_*, LUTHIER_PLAN_*).

## Marks (fixed now)

- An arm holds variety when V >= 0.50 on every lyric it finishes (0.50 is the lowest of the three nines, rounded down).
- I expect: U holds; P does not; M holds; T does not. A miss is recorded as a miss.
- An arm that fails to write a song is recorded as a failure, not left out.
- V is a first measure, not a judge: it is not built into anything by this file. What comes next depends on which arm holds, and gets its own rule file.
