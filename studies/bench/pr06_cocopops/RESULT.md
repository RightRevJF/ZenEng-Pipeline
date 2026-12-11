# PR06 away from home: a lowered middle chorus reads worse on 52 of 65 real songs (0.80) and transposition moves nothing: passes the floor (result; judging research, 11 Dec 2026)

**Mantra: engine checked** (as the rule file: 27.22 fix 110; Window 90; PR06's page; fl.py e82231c8; test songs' probes.py 6e9cbe65 and cocopops_to_record.py fc8b4c50, read-only at 803a4bb6); **goal** (know from the notes alone that the music works: does a section law built on our songs see its damage on real songs?); **mathematics first** (rule `PREDICTION.md` at e9ed77e5, code at f8a16ce6, both pushed before any CoCoPops record was read by PR06; **run 1 read nothing** and stopped on the first record for want of a key, declared in `RUNS.md` at 768c7699 with the one-line mend; **run 2 is of record**: `result.json`, `table.md`).

## Predicted and came out

| check | predicted | came out (τ 20 s, of record) | τ 60 s (reported) | verdict by the rule |
|---|---|---|---|---|
| **probe: the middle chorus down a minor third (counted, alpha .05)** | passes, share about 0.85 | **0.80: 52 of 65 songs tell** (10 wrong, 3 ties; p 5.8e-7, power 1.0) | 0.815 (53 of 65) | **passes the floor** |
| **control: the whole song up a tone** | 0 moved | **0 of 77** (largest FL move 7e-14) | 0 of 77 | rule met |

Coverage: 77 of 100 rated songs convert (23 refused for metre); 72 have two or more choruses; **the probe acts on 65**, because on 7 songs the middle chorus test songs' function picks (by label) has no sung note. Tempo from each song's own time stamps (median 125 quarters a minute, 60 to 207).

**The 13 pairs not read right, looked at after the run** (per-refrain costs, reported only):
- **7 are the offset the rule file named.** The chorus after the lowered one now reads as a bigger lift (its adaptation level fell), so a let-down it carried disappears and outweighs the new charge. Examples: Last Dance (7.58 to 3.62), Like a Rock (2.79 to 0.30), My Love, Two Hearts, Heart, Heartbreaker, Got My Mind Set on You.
- **3 are ties clear of both laws:** Last Kiss, Because I Love You, Ob-La-Di.
- **3 are a mismatch between the two readers.** fl.py does not count the chorus that test songs' function lowered as a refrain, so lowering it only lowers a later refrain's adaptation level (Sunday Morning Sunshine, Someone). On Nightshift fl.py reads no refrain at all. This is a fault of fit between `degrade.Rec`'s sections and `oh_measures.Rec`'s, not of the law. It is not mended here; the verdict stands as run.

## Seen after the run, reported, not a test

**Real hit choruses often break law 1 as a forbid.** Across the 77 songs' 210 choruses, the median felt lift is +0.8 semitone, and only **47% clear δ = 1**. 22 songs cost 0; the mean cost is 3.8. My Love costs 23.6 and Got My Mind Set on You 20.5, beside our song 70's 16.1. So "each refrain at least a semitone above the song's level" is not a rule hits keep. Whether the register plan should bind by default (the maintainer's question of 14:46) should weigh this: a gate at δ = 1 would stop about half of Billboard's choruses.

**B3 with the page's controls** (bar loudness and place in the song; mean of raters, 550 rows, 85 songs): τ 20 s **+0.088** (p .056); τ 60 s **+0.113** (p .020). The bench's own form, recomputed here, equals `../pr06/` and `../pr06_t60/` exactly (+0.074, +0.103).

## In plain words

PR06's reader works on real songs: it sees a chorus pushed down on four in five real hits, and it ignores a key change of the whole song exactly. With PR03, it is the second law derived from a principle to pass the floor at home and away. It still ranks nothing (it fails B4 on our rated songs). As a hard gate, its first law would reject half of the real choruses it was tested on, so it belongs beside the builds as a print, not as a refusal.

## What it cannot say

The probe is the law's own break, so a pass shows the reader sees what the law says on real labels and tempos, not that listeners hear felt lift. That is B3's question, which is below power. CoCoPops are 77 seen Billboard songs, with melodies transcribed from the lead vocal and stress from the dictionary. Credit: CoCoPops (Computational Cognitive Musicology Lab), CC BY-NC 4.0; nothing of it is in the repository.
