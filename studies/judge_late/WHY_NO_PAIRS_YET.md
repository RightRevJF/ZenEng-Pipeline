# Late is cheaper: no pair yet, and why (test songs, 15 Dec 19:2x)

`make_late_pairs.py` was written with FORMULAS section 12's requirements and my check's rhyme rule, committed, and run once. **It made no pair.** Diagnostic counts over 230 verse lines of six or more notes in the ten records:
- **The early site** (2nd note, stressed, on a beat, longer than an eighth) is possible on **31 lines**.
- **The late site** (2nd from last, the same conditions) is possible on **4 lines.**
- **Both on one line: 0.**

**Why the late site is rare:** in our lines the last note carries the last stress (the rhyme), and the note before it is almost always unstressed or off the beat. So a stressed syllable mirroring the 2nd note seldom exists. Songs 50, 52, 60 and 66 offer neither site.

**I do not change the author's requirement myself.** Two forms that would build, for the formulas window to choose (written before any new run):
1. **Mirror by stressed syllables, not by notes:** the line's 2nd stressed syllable against its 2nd-from-last stressed syllable (the last note, the re-set, left out). L5's cost counts the notes after the fault, so the pair still parts L5 from the product form. Positions would be printed so that the size L5 predicts can be computed for each pair.
2. **Positions near, not exact:** a stressed site among notes 2 to 3 against one among the last 3 to 2 (excluding the last). This would make **16 lines in 3 songs** (54, 58, 76). That is too few songs for a pilot.

Whichever is chosen, the rule is committed before the run, and one pair a song is used.
