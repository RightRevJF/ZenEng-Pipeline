# Song 74, build 1: read against PREDICTION_build1.md (stage1 73e42e2a3)

| | predicted | read | |
|---|---|---|---|
| "seen" 66, alone | must | 66, alone | met |
| "go" 64 in five places; no other chorus note above 62 | must | yes; 0 other | met |
| Chorus 3 line 5 "go" 50 | must | 50 | met |
| ranges | must | verses 50–57, choruses 55–62 (+ pins; Chorus 3 to 50), bridge 52–64 (+ summit) | met |
| fiddle: 10, none under his voice, each his note + 12 | must | 10, 0, 0 | met |
| FELT_LIFT | C1 and C2 +4 or more; C3 low | +8.5, +7.2, +1.4 | met |
| PROSODY_FIT ≥ 0.35 | | 0.549 | met |
| STRESS_BEAT ≥ 0.60 | | 0.863 | met |
| LINE_END_HOLD ≥ 0.40 | | 0.378 | missed |
| survivors 800–950 | | 868 | met |

**Below the design in one thing, and the fault is mine: the design file never said it.** Design 4 (A) said "the bridge climbs a line at a time" and "'and never says a word' falls away soft". The bridge's line tops are 62, 57, 59, 57, 66, 64:
- it **starts** high ("she62 said62") and does not climb;
- its last line rises to "says64 a64".

I wrote neither into design.json as a pin or a range, so the route had no reason to do either. Sent back.

**Build 2 (my design, not the engine):** pins on each bridge line's last stressed word, rising:
- "me" 52, "did" 54, "year" 57, "glass" 59;
- "seen" 66, the summit;
- "word" 54, falling away;
- the bridge's cap lowered to 61, so no line but the summit's reaches the hook's height.


## Note added 15 Dec 2026 08:20 ET (maintainer 08:15, LIFT_SAME)
Every FELT_LIFT figure above is the **first form**: it mixed in where the stresses sit and is not to be read as lift (test songs' check A, mended at stage1 90f9b865b). Nothing above is rewritten.
