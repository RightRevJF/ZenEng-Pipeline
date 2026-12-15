# Song 78, build 1: read against PREDICTION_build1.md (stage1 bf26ef54a)

| | predicted | read | |
|---|---|---|---|
| "dance" 64, alone | must | 64, alone | met |
| "wake" 62 in every hook line; no other chorus note above 59 | must | 62 ×6; none | met |
| the last "room" 50 | must | 50 | met |
| ranges | must | verses 47–55 (V3 line 8 to 64); choruses 50–59 + "wake" | met |
| fiddle: 24 answers, none under him, each his note + 12; an Outro phrase | must | 24, 0, 0; 12 notes alone | met |
| the neighbours sing all of Chorus 3 | must | 24 notes on his | met |
| bass and foot from Verse 2, both big beats | must | yes | met |
| no line end shorter than a quarter | must | 12: 19, 18: 14, 24: 3 | met |
| PROSODY_FIT ≥ 0.40 | | 0.630 | met |
| STRESS_BEAT ≥ 0.65 | | 0.779 | met |
| LINE_END_HOLD ≥ 0.80 | | 0.833 | met |
| FELT_LIFT each chorus +3 | | +4.9, +4.4, +4.7 | met |
| survivors 900–990 | | 960 | met |
| nines: 1, 2, 3 pass | | 3, 4, 5 pass; 1, 2, 6 fail | **rule 1 missed** |

**Rule 1 missed, and it is my part again (as song 77's build 1).**
- The guitar strums four of the six eighths, 3.8 attacks a bar. Design 3 said "strummed guitar with a dance underneath", and a jig strums every eighth.
- Rules 2 and 6 are not applicable by research vectors' answer of 18:09:
  - rule 2: the neighbours, the last entry, are the point of Chorus 3;
  - rule 6: the end is the fiddle alone in the Outro, which the check does not count as a section.

**Build 2 (my design, not the engine):** the strum on all six eighths. Nothing else changes.

**Note to myself, so it does not happen a third time:** a 6/8 dance or rolling strum is six eighths in the design file by default; four only when the writer asks for a lighter one.


## Note added 15 Dec 2026 08:20 ET (maintainer 08:15, LIFT_SAME)
Every FELT_LIFT figure above is the **first form**: it mixed in where the stresses sit and is not to be read as lift (test songs' check A, mended at stage1 90f9b865b). Nothing above is rewritten.
