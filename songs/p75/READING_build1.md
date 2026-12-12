# Song 65, build 1: read against PREDICTION_build1.md (stage1 at the head of 12 Dec; e869dc55's design)

**Mantra.**
- **Engine checked:** as in the prediction file.
- **Goal:** the writer's design, met by the engine's own route.
- **Mathematics first:** each row is read against a prediction written before the build.

**The design's musts**

| must | predicted | read | |
|---|---|---|---|
| summit "hand" on 71, alone | yes | 71, alone | **met** |
| "hold" on 69, lines 1 and 4 of each chorus | yes | 69 in all six | met, **but not alone** (below) |
| tag "-geth-" on 62 | yes | 62 | **met** |
| ranges | inside | verses 55–62, pre-choruses 59–66, choruses 59–69 | **met** |
| the backing singers' answers | 10 to 15 of 17 | **1 of 17** (Bridge line 2) | **failed** |

**Two faults send build 1 back.**

1. **"Hold" is not the chorus's only top, and the fault is mine (the design).**
   - The chorus range's cap is 69, the pitch I pinned "hold" to. So the chorus's other notes reach it too:
     - "together" in line 1 ends on 69, on its reduced "-er": exactly what design 1 chose "hold" to avoid;
     - "I'm" (line 2) is on 69;
     - "before" (line 3) is on 69.
   - Song 67's cure applies: set the range's cap below the pin. **Build 2:** the chorus cap is 67, and "hold" is pinned on 69.

2. **The answers have no room. This is the engine's fault: the route gives an answered line no room for its answer.**
   - Every chorus, bridge and tag line puts its last syllable at eighth 14 of 16 (beat 4 of the line's second bar). That is 899's line end.
   - The answer job needs its first note by eighth 13 (`t + 3E <= stop`), so 16 of 17 answers are dropped. Bridge line 2 is the exception, its last syllable at eighth 12.
   - The lyric's "all things" are four a chorus (Paul's four). A song without them is not his song.
   - I made the wrong prediction (10 to 15). I took the cause to be held ends eating the room. In fact the last syllable's *onset* is placed late, whatever its length.
   - **Asked of the maintainer, rule first:** where a design player has an answer job, that line's sung slot ends early enough for the answer.

**The checks** (a miss reported, not hidden)

| check | predicted | read | |
|---|---|---|---|
| LINE_END_HOLD | 0.25 to 0.45 | 0.485 | above the band (the good side) |
| PROSODY_FIT | ≥ 0.35 | 0.349 | **missed by 0.001** |
| STRESS_BEAT | ≥ 0.60 | 0.604 | met |
| SUPPORT | 0.85 to 0.95 | 0.969 | above the band |
| FELT_LIFT | each chorus +3 or more | +2.9, +2.4, +1.2 | **missed**: the pre-choruses (59–66) sit nearly as high as the choruses, so each chorus is heard against a raised level, and Chorus 3 follows a bridge climbing to 71 |
| survivors | 200 to 700 | 900 (100 died at the summit gate) | missed: the narrow ranges killed fewer than I thought |

- **FELT_LIFT's miss is the design's, as written:** a pre-chorus climbing by steps to F#4 lifts the level the chorus is heard against.
- **Song 29's lesson (P1/ASSESS_PR06_bench.md):** the writer has asked for exactly this kind of climb before. So this is a print to show him beside the song, not a reason to flatten the pre-chorus on my own.
