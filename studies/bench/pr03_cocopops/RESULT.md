# PR03 away from home: PROSODY_FIT passes the floor on the CoCoPops songs' even-rhythm copies, and ignores its control (result; judging research, 11 Dec 2026)

**Mantra: engine checked** (as the rule file: Windows 25, 69, 124, 182; 27.22 fix 109; fixes 844 and 899; 27.28 fix 161); **goal** (know from the notes alone that the music works: does a setting law derived from speech see broken settings on real songs it was not built on?); **mathematics first** (rule `PREDICTION.md` at 2705e143, code `run.py` at 139a3160, both pushed before any CoCoPops record was read by PR03; `pr03.py` unchanged from 4605761f; one run, of record: `result.json`, `table.md`).

## Predicted and came out

| check | predicted | came out | verdict by the rule |
|---|---|---|---|
| **k5 even rhythm, s1 and s2 (counted, alpha .05)** | passes, share about 0.80 | **0.856** (125 of 146 pairs; 20 wrong, 1 tie; 5 left out, no line read); **60 of 73 songs tell** (p 1.2e-8, power 1.0) | **passes the floor** |
| **control** (test songs' `p03_ctrl` in memory: each section's first line up a whole tone) | 0 of 77 move | **0 of 74 read move** (3 songs have no read line) | rule met |
| k10 key word made a passing note (reported, not in PR03's scope) | about 0.65 | **0.932** (136 of 146; 3 wrong, 7 tied); 67 of 73 tell | reported only |
| originals' mean PROSODY_FIT | (none) | **0.34** on 74 songs (our seven: 0.08 to 0.54, mean about 0.31) | reported only |

By strength: k5 s1 62 of 73, s2 63 of 73; k10 s1 69 of 73, s2 67 of 73.

## In plain words

Make a real hit's lines rhythmically even and the match between where speech puts weight and where the music puts it falls, in 86% of copies and on 60 of 73 songs. Move a whole line up a tone and the measure does not change at all, as the principle says it should not. **PR03 now has test 1 and test 2 of the plan: it reads the whole song, and it sees damage at home (14 of 14) and away from home with words (0.86), ignoring its control in both.** It joins LINE_END_HOLD, RETURN_KEPT, STRESS_BEAT, PART_MOTION and SUPPORT as a floor check that has passed away from home; it is the first of them derived from a principle rather than written from the engine's habits.

Two things I did not foresee. k10 (one key word a line moved off the beat and shortened) reads more sharply than even rhythm (0.93 against my guess of 0.65): moving the line's most important syllable off its place is exactly what PR03's nucleus term sees. And real songs fit speech about as well as ours do (0.34 against our 0.31), so our seven are not unusually well or badly set by this measure.

## How firm, and what it cannot say

Firm as a floor reading: 146 pairs on 73 songs, p 1e-8, control exact. But it is still test 2. These are 77 Billboard songs CoCoPops transcribed, all seen songs; stress is CMUdict's dictionary stress, and words CMUdict does not know read as unstressed. It says nothing about which of two good songs is better: PR03 fails B4 on our rated seven and is unsettled on P1's places (8 of 11). The 20 wrong pairs (13 songs that do not tell) are not examined here; reading them by eye would be a search, not a test.

Data: CoCoPops (CC BY-NC 4.0), records and copies outside the repository; stress from CMUdict.
