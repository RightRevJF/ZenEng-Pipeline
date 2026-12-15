# Song 79, build 1: read against PREDICTION_build1.md (stage1 fae179e05)

`run79.py` at 1,000: 963 living, 37 dead at the summit gate. Record: `lyric79.design1.song.json`.

## The design's musts

| must | predicted | read | |
|---|---|---|---|
| summit "bell" on D5 (74), alone, Verse 5 line 8 | yes | 74, the only 74 in the song | **met** |
| "bell" held | at risk; predicted missed | **an eighth (6 ticks)** | **missed, as predicted** |
| "toll" on G4 (67), held | yes | 67, 24 ticks (four eighths) | **met** |
| Verses 1 to 4 line 8 end on B3 (59) over G | yes | 59 in all four ("now", "shore", "light", "alone") | **met** |
| verse range A3 to A4 (57 to 69); only "bell" above | yes | 57 to 69 in every verse; Verse 5 reaches 74 on "bell" alone | **met** |
| line ends held | LINE_END_HOLD 0.80 or higher | 0.950 | **right** |
| verses copy Verse 1 | RETURN_KEPT 0.95 or higher | 1.000 | **right** |

## The checks

| check | predicted | read | |
|---|---|---|---|
| STRESS_BEAT | 0.70 or higher | 0.773 | right |
| PART_MOTION | 0.40 to 0.60 | 0.517 | right |
| SUPPORT | 0.75 or higher | 0.800 | right |
| PROSODY_FIT | 0.50 to 0.65 | 0.588 | right |
| FIT_NO_PITCH, FIT_ACCENT | recorded | 0.682, 0.603 | recorded (no choice put to the writer) |
| LIFT_SAME | nothing | nothing | right |

## The nines, by NINES_PARTS_no_chorus.md

| rule | predicted | read |
|---|---|---|
| 1 bed and colours | met through Verse 4; Verse 5 below 4 attacks by design | guitar 5.5 to 5.8 attacks a bar in Verses 1 to 4; 0.9 in Verse 5 (the struck chords, design 6). The check prints PASS (it reads the song's bed whole) |
| 2 entry ladder | met | guitar from bar 1, cello Verse 2, fiddle Verse 3: met (the check: PASS) |
| 3 every boundary marked | 4 of 4 | cello in (V2), fiddle in (V3), fiddle out (V4), the guitar from 5.5 to 0.9 attacks a bar (V5): 4 of 4. The check prints "fail" because it asks a chorus to lift; that print is not this song's reading |
| 4 colour in and out | not applicable | not applicable (the check's "fail" is the same form fault) |
| 5 new kind of change at the turn | met | at Verse 5 the guitar's figure turns to struck chords, a kind of change at no earlier boundary: met. The check prints "fail" because it looks for a chorus turn |
| 6 the end thins | met | the guitar alone: met |

**5 of 5 applicable.**

## Verdict: sent back for one thing, and not by hand
- "Bell" is pinned high but lasts an eighth. Design 1 asked for it "high and held". The route has no field to hold a pinned word inside a line, which was asked of the maintainer at 14:38 before this run was read.
- Everything else meets the design, and nothing is lengthened by hand. Build 2 waits on the maintainer's answer. Its prediction will say whether the held "bell" moves the words that follow it in line 8 ("toll" must still come home and be held).
- Nothing goes to the writer from this build except a plain line that build 2 is waiting on this one thing.
