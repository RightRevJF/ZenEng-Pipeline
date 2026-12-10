# J4-cc result: with words, away from home, STRESS_BEAT, RETURN_KEPT and LINE_END_HOLD pass the floor; HELD_FIT is unsettled (judging research, 10 Dec 2026)

Rule file `PREDICTION.md` (4060d5a7) and code `run.py` (36f2d048), both pushed before any copy was read. One run, of record: `result.json`,
`table.md`. `oh_measures.py` blob cf55fd62, read as is.

## What was read

The songwriting session's four checks on test songs' CoCoPops copies, rebuilt this pass by `run_cocopops.py` (the counts match main's
`COCOPOPS_COUNT.md` exactly): 77 Billboard songs with words, stress from CMUdict, 695 copies (k5 even rhythm, k10 key word made a passing note,
k6 random pitch, k7 the title line's returns changed, k13 an 8-bar return re-contoured; two strengths). Each measure is judged only on its
declared kinds. A tie counts against. K 4, alpha .0125, power about 1.0 on 65 to 77 songs.

## Came out

| measure | predicted | share right (pairs) | songs that tell | verdict |
|---|---|---|---|---|
| **LINE_END_HOLD** (k5, k10) | 0.85, pass | **0.889** (263 of 296; 2 wrong, 31 tied) | 66 of 76 | **passes** |
| **RETURN_KEPT** (k6, k7, k13) | about 0.75 | **0.857** (311 of 363; 0 wrong, 52 tied) | 52 of 65 | **passes** |
| **STRESS_BEAT** (k5, k10) | 0.80, pass | **0.789** (221 of 280; 49 wrong, 10 tied) | 50 of 71 | **passes** |
| HELD_FIT (k5, k6, k10, k13) | 0.65, unsettled | 0.718 (408 of 568; 116 wrong) | 57 of 77 | unsettled |

By kind: STRESS_BEAT reads k10 at 0.91 but even rhythm (k5) at only 0.66. RETURN_KEPT reads k6 at 0.95, k7 at 0.81, and k13 at 0.65 (s1) and
0.95 (s2). HELD_FIT reads k6 at 0.91 and k13 s2 at 0.95, but k10 s1 at 0.20 and k5 at 0.60. LINE_END_HOLD reads both kinds at 0.86 to 0.92.

On the 77 originals: STRESS_BEAT averages 0.56, so real songs put stressed syllables on the beat only a little more often than unstressed ones;
HELD_FIT 0.70; LINE_END_HOLD 0.54; RETURN_KEPT 0.76 (a quarter of repeated word lines are sung to a changed tune).

## What it means, and how firm

- **Test 2 with words, away from home:** three of the songwriting session's checks see damage on real songs they were not built on. LINE_END_HOLD
  has now passed at home, on Hooktheory (0.93) and here (0.89). STRESS_BEAT and RETURN_KEPT pass for the first time away from home. HELD_FIT
  stays unsettled, as on Hooktheory (0.70): a held note on a chord tone is not something real songs always keep, so damage often doesn't lower it.
- **What they are:** a net for broken builds, as the maintainer ruled at 02:40. They do not rank songs: all fail test 3 on our rated songs. The
  originals' readings say the real songs keep these habits loosely, so a song can score well below the engine's near-1.0 and still be a hit.
- These are 77 seen Billboard songs, transcribed by CoCoPops; a pass is a floor reading, not a law.

Data: CoCoPops (CC BY-NC 4.0), records and copies outside the repository; stress from CMUdict.
