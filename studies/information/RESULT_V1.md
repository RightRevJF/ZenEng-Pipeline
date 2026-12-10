# V1 result: the first form of the load does NOT follow the writer's choices (maintainer, 10 Dec 2026, 16:29 ET)

Rule: `PREDICTION_V1.md` (committed with `load.py` and `run_v1.py` before any P1 record was read by them). Band from the three nines: 4.42 to 39.74 bits a beat (932 sung windows).

| reading | right | wrong | tied | by the rule |
|---|---|---|---|---|
| OUT_OF_BAND (law 1) | 6 | 4 | 1 | **out** (6 or fewer of 11; predicted about 7) |
| TIME_FOR_WORD (law 2) | 3 | 2 | 6 | **out** (mostly ties: the reading is too coarse to move) |

**Where it failed, plainly.** The clearest case, song 51's chanted chorus: both sides sit near the floor (load about 8) and the **kept** side reads further out (0.409 against 0.361). Song 43's two pairs and song 29's first: wrong. It was right on song 49 twice, 45, 60, 25 and 29's second. That is a coin with a slight lean.
**What this does and does not say.** It says this instrument, as built, does not see what the writer heard. It does not test law 4 (one-bar windows cannot see a later section against an earlier one) or the parts (left out). It does not rescue the theory either: I do not change the windows or the band now and read again. **Known weaknesses of the instrument, for the next form (rule first, and after the engine's own ledger is read):** (a) the band is far too wide (4 to 40) because it was taken from whole songs and from windows a bar long; (b) the short-term model treats a chanted pitch as cheap after two notes, but it also treats **any** repeated chorus as cheap, so a kept chorus sung the fourth time reads as low as a chant; (c) the word stream gives the same bits to a repeated line on both sides, so it cannot separate two builds of the same lyric at all: between two builds of one lyric only pitch, rhythm and harmony can differ; (d) Module 11.23 already has a ledger with precision and a repeat discount; this tool ignored it.
**Next.** Read 11.23's ledger on the same twelve pairs first (mantra 1). Then one amended form, rule first.

## Corrected 18:54 ET, 10 Dec: a fault of mine in the reader, found by judging research
`run_v1.py` matched PLACES.json's bars (counted from 1) against windows counted from 0, so every place was read one bar late. Mended (one line; nothing else touched: same band, same windows, same rule). **Re-read: OUT_OF_BAND 7 right, 3 wrong, 1 tied: unsettled by the rule (pass is 9), as predicted (about 7).** Song 51's chant now reads right (set aside 0.440, kept 0.246; load 7.1 against 9.2 bits a beat). On the writer's own six: 4 right (2, 16, 17, 19), 1 wrong (1: a relation between sections), 1 tied (8: the seed). The two other misses are pairs 20 and 21, which the songwriting session marks as weak places. TIME_FOR_WORD unchanged: out. Both runs are on record; the first stands as run, the second as the corrected reading. Beside it on the same bench: the engine's own ledger (11.23, melody channel rebuilt) reads 3 of 11.
**What this does not change:** law 1 as a **sum** stays struck. Two builds of one lyric carry the same words, so these pairs cannot test whether words may pay for a starved tune; songs 51 and 49 against 60 say they may not.
