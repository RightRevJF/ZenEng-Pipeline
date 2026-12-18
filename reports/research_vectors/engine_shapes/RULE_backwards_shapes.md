# RULE: which of the engine's shapes makes the join read a song higher backwards? (18 Dec, 06:30 ET, before the run)
**Why.** The maintainer's RESULT.md (05:15): on the engine's 13 songs, backwards reads higher on 11. They ask the authors, before anything is changed, to find the cause on made-up songs of the engine's shapes.
- **A first look at RESULT.md's table, not a reading of anything:** of the 11 songs not in 4/4 (nine in 6/8, two in 3/4), 10 read higher backwards. Of the two in 4/4, one did.

**Made-up songs (`shapes.py`, no engine song).** Four sections of four lines, each line two bars, in C major. Chords: one a bar, I, IV or V at random, each line's last bar on I. The tune walks by scale steps from a line-start note. Its highest point is placed by "summit". Four factors, crossed, 12 seeds each:
- **metre:**
  - 4/4: quarter notes, beats = 4;
  - 3/4: quarter notes, beats = 3;
  - 6/8 in two, as the maintainer's adapter passes it: beats = 2, a long-short pattern of 2/3 and 1/3 of a beat.
- **held:** the line's last note held for its bar's last beat and longer, on the tonic, or not held (same length as the others, the pitch left where the walk ends).
- **tail:** a rest of one beat after each line's last note, or none.
- **summit:** the song's highest line is the third section's (late) or the first section's (early).

**Read:** for each cell, the share of seeds where Q(backwards) > Q(song), with `path_test.backwards` and the join as refrozen (`equations_join`, unchanged).

**Expected:**
- **E1, metre:** the share is highest in 6/8-in-two and 3/4, and lowest in 4/4. My guess at the cause: the bar stream codes most notes in 6/8-in-two as "between beats" (2), and reversing the lengths moves long notes off the beat.
- **E2, held:** held line ends make the forward song read higher (a paced landing at home), so the share falls with held.
- **E3, tail:** no effect (sounding time).
- **E4, summit:** a late summit favours forward, so the share falls with late.

**Verdict:**
- If metre alone carries the share above 1/2 while 4/4 stays under 1/2, the cause is how the bar stream reads metres other than 4/4, in the set or in the adapter. Say which, and mend nothing.
- If held or summit carries it, the set's arrow reads the engine's own shapes backwards. That is a counterexample to the set.
