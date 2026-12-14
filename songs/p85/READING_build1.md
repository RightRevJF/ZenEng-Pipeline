# Song 75, build 1: read against PREDICTION_build1.md (stage1 f769b2b95)

| | predicted | read | |
|---|---|---|---|
| "name" 66, alone | must | 66, alone | met |
| the last "alone" 54, held | must | "a58 lone54 lone54" | met |
| ranges by key | must | V1–2 50–59; V3 52–61; V4 52–59; Turn 52–59; V5 54–63 + 66 | met |
| keys D, E, F# | must | the record's turns at V3 and V5 | met (print to be read) |
| parts: cello from V3, piano V4–5, Turn guitar alone | must | yes | met |
| PROSODY_FIT ≥ 0.35 | | 0.418 | met |
| STRESS_BEAT ≥ 0.60 | | 0.762 | met |
| **LINE_END_HOLD ≥ 0.35** | | **0.114** | **missed, far** |
| survivors 850–950 | | 929 | met |
| nines 3 or 4 of 6 | | 2 of 6 (rules 1 and 2 pass) | missed. Rule 6 fails because Verse 5 is fuller than the Turn before it (the writer's design 6), and the guitar-alone Outro is not a section in the check. Rule 5: the Turn drops only the colours, and the bed holds. |

**Below its design: the line ends are clipped.**
- 34 of the 44 lines end on an eighth note, then a quarter's rest.
- That includes 17 of the 7-syllable lines, which have room to hold.
- Design 3 (A) asked for "the storyteller unhurried, words clear". A line that clips its last word does not meet "unhurried".
- Real songs hold their line ends: the floor's evidence is 0.89 ours, 0.93 Hooktheory.

**Read by design route, not by guess.**
- The design route's rhythm bundle (749.307) sets `line_ends` (the kept line-end table) for 4/4 only.
- In 6/8 the engine's default holds a line's last note at the minimum eighth and rests a quarter after it (metre_engine.py line 38, 844).
- Song 73 (8/6-syllable lines) read 0.488, and song 77 read 0.361. Song 75's fuller 8/7 lines expose it.
- The design file has no field that asks for a held end, so I cannot fix this by design. It is the engine's.

**Sent to the maintainer** (coord). Not delivered. The writer is told in plain words.
