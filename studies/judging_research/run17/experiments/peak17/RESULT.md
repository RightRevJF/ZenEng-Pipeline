# peak17: result. Hit melodies are strong attractors of singing by ear (notes side held, +16.5 points over the engine), but within artist the songs others take up score lower, not higher: the counted test is killed

**Notes side (no outcome; notes.py, notes_result.json).** 1,500 real 4/4 clips against 1,500 engine sections (builds no imaginer read).
| Check (written first) | Came out | Verdict |
|---|---|---|
| N1 real minus engine median O1 = +16 ± 5 points | **+16.5** (real 0.788, engine 0.623; all 8 engine songs below the real median) | held |
| N2 residual after joint_rep4, note count and I1 at least +3 points | **+8.9** | held |
In plain words: in a real hit, a note sung a semitone or two off is pulled back by the rest of the tune about 79% of the time against its edited neighbours; in the engine's melodies 62%. Most of that is not repetition and not peak16's self-consistency.

**Counted test (within artist).** Predicted +0.015 per SD with joint_rep3 held, all songs with O1 (K = 2, α .025; power 0.26).
Came out **−0.0155** (SE 0.0081, p .055), 13,180 songs by 3,057 artists. Halves −0.027 and −0.002; Hooktheory −0.022, Lakh −0.004; the conditional logit did not compute (a library error, reported as not available). FIT −0.017 (SE 0.024). With pitch information and repeated notes also held −0.009; with no extra control −0.013.

**Verdict by the rule:** **killed** (+0.015 lies outside −0.031 to +0.0004).

**How firm.** Firm as a kill: the sign is wrong in both halves and both sources. It is the same lesson as run 13 (realness) and run 15 (peak_o3): what makes a melody sound like a hit against the engine does not mark the hits other artists take up. If anything, within one artist, the less self-restoring song travels a little more.

**What it cannot say.** O1 reads the first 60 notes of a clip (or a window); it says nothing of the chorus against the verse. Seen songs.
