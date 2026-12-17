# WHOLE_FLOOR_READING on T1's bench: result (judging research, 17 Dec 2026, the 10:17 ET pass)

Rule: the formulas window's `reports/formulas/rules/WHOLE_FLOOR_READING.md` at formulas deb3d46c (unchanged at head 27667f16). Mapping: `PREDICTION.md`, committed and pushed at 63ad7ac0 before any reading. Code: `wf.py` at the same commit, with the formulas window's `identity_own_bound.py` and `whole_floor_dry.py` loaded from git objects at deb3d46c. **One run, of record** (`result.json`). The guard passed.

Bench: T1's songs less song 70, after the four-line floor: **22 songs, our 6 and 16 real Hooktheory songs** (real05, 08, 09, 11 out with under four lines). Each song's world is the other 21. Floors are `whole_any`, 60 scrambles a stream.

## What was predicted and what came out
| Reading | The formulas window expected | Came out | Verdict by the rule |
|---|---|---|---|
| **A**, controls (a tone up; a bar of silence first; both) | exact | **exact on all 22 songs, on all three streams** | holds |
| **B**, the k6 copy (random pitches) reads lower in EXCESS at both strengths, on songs that pass the stream's floor | lower on every such song | **both stream:** 14 of 22 pass, 12 read lower at both strengths; **song76 and real17 do not** (song76's s1 copy 36.1 against 29.4; real17's copies 59.5 and 54.3 against 40.5). **pitch stream:** 12 pass, 10 lower; **song55 (s1 48.6 against 42.1) and real13 (s1 27.3 against 23.0) do not**. rhythm stream: 5 pass; printed, not judged (k6 leaves rhythm whole) | **KILL on both judged streams** (the mark is "any exception"). Not thin: 14 and 12 of 22 pass. |
| **C**, the clone: a near copy with its model in the world fails the floor | no copy passes | **0 of 22 pass** | holds |
| **D**, the transplant: a real song's own lines belong to it more than foreign lines put in their place | a pass, held loosely | **both: 15 of 16 (p .0003); rhythm: 14 of 16 (p .002); pitch: 12 of 16 (p .038, over .0167)**. 13 of 16 needed. Median belonging, own against foreign: both 28.1 against 8.3 bits; pitch 10.5 against 4.3; rhythm 9.4 against 3.0 | **not killed, carried by the both and rhythm streams** |

Beside, not judged: **the floor (any stream) passes 11 of 16 real songs and 6 of 6 of ours** (both stream: 10 real, 4 ours; pitch 7, 5; rhythm 4, 1). k6 copies passing the floor: 15 of 28 read on the both stream, 15 of 24 on pitch (chance alone is about 1 in 21 for a scrambled song). Spearman's ρ of EXCESS with sung-note count: both +0.57 (real +0.52), pitch +0.66 (+0.45), rhythm +0.20 (+0.07).

## In plain words
- **The floor keeps clones out (C, 0 of 22) and its controls are exact (A).** That much of IDENTITY 8.12 holds on real records.
- **It does not reliably see gross damage (B killed).** A copy whose pitches are a random walk on the song's own rhythm passes the floor more than half the time on the both and pitch streams, and on four songs reads *above* the song in EXCESS. So the floor cannot be the engine's guard against a broken melody. LINE_END_HOLD, PR03 and the others already hold that job.
- **D, the claim about music, is not killed.** Real songs' own lines explain one another much more than foreign lines put in their place explain the song, in exact matching and in rhythm alone. In pitch alone the lean is there (12 of 16) but under the bar.

## How firm, and what it cannot say
- D has 16 songs, power 0.41 at a true 0.75 share. 15 of 16 is a clear result for this bench, but the bench is small and seen.
- The real songs are Hooktheory clips (a section or two), not whole songs, and their lines rarely return literally. Their "own matter" is shared stretches inside a section.
- Donors and world include our six engine songs, and the foreign lines are moved to start on the replaced line's pitch. A foreign line is foreign in matter and in its fit to its neighbours at once. D does not separate "these lines quote each other" from "these lines fit their neighbours".
- EXCESS grows with length (ρ +0.57 with sung notes). Nothing here ranks songs, as the rule says. **Passing D supports one thing only:** a real song's lines quote each other more than strangers' lines do. It does not show that the floor finds good songs.
- B's kill is of the floor as a damage check, not of D. The rule itself makes B and D separate readings.
