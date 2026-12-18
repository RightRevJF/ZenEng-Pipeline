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

## Read (06:45 ET, one run; 12 seeds a cell; the share of seeds that read higher backwards)
| metre | plain | tail | held | held + tail |
|---|---|---|---|---|
| 4/4 (early / late summit) | 5 / 7 | 6 / 7 | 8 / 8 | 4 / 4 |
| 3/4 | 3 / 4 | 3 / 5 | **8 / 10** | **7 / 10** |
| 6/8 in two | **12 / 12** | 6 / 6 | 4 / 3 | **9 / 10** |

**Main effects:**
- metre: 4/4 0.51, 3/4 0.52, **6/8 0.65**;
- held: no 0.53, yes 0.59;
- tail: no 0.58, yes 0.53;
- summit: early 0.52, late 0.60.

**Against the expectations:**
- **E1, metre: in part.** 6/8 in two stands highest, but 3/4 does not, and 4/4 sits at a coin, not under one half.
- **E2, held: wrong.** Held line ends *raise* the share. In 3/4 they take it from 0.25 to 0.75 to 0.83.
- **E3, tail: wrong.** Tails matter, by interaction: in 6/8 they halve the effect of plain lines and raise that of held ones.
- **E4, summit: wrong.** A late summit raises the share a little (0.60 against 0.52).

**What is found:**
1. **6/8 in two with plain long-short bars reads higher backwards on 24 seeds of 24.** Backwards, the bar becomes short-long, and every long note starts between beats. The bar stream codes that as far from home (2) for most of the song's time, and the set pays it as a journey.
   - **The set pays long notes off the beat as distance travelled.** The adapter's reading of 6/8 as two beats (so the second and third eighths are "between beats") makes this acute.
   - **This is in both the set and the adapter,** and it is the likeliest cause of the engine's eight compound-metre songs reading higher backwards.
2. **Held line ends make backwards read higher, most of all in 3/4.** Walked backwards, a line opens on its long home note. The set's arrow reads that shape as at least as good as the forward one, against what the formulas window's page derives (quick rise, long fall). **That is a counterexample to the set on the engine's own shape,** and it does not depend on the adapter.
3. **On these made-up songs in 4/4, direction is a coin** (0.51). The arrow the join reads strongly when its units are turned round inside (R1) is not read when the whole song is walked backwards with its rhythms reversed.

Nothing is mended. The cause of the engine's 11 of 13 is most likely 1 for its 6/8 songs, and 2 for its 3/4 songs.

## Two diagnostics after the verdict (06:55 ET; nothing mended)
1. **On bare paths the store's arrow is right.** With the formulas window's `account` (CLOCK = 1), a line rising in one unit and falling in six is worth 1.45 to 2.23 times its reverse, at units from half a beat to eight beats, for the same values. So "higher backwards" on the songs does not come from the store's treatment of a single journey. It comes from the streams, the scales or the listener.
2. **Is it our listener?** The same songs, read by the join and by version 4 alone (`diag_listener.py`):

| cell (12 seeds) | join | version 4 alone |
|---|---|---|
| 3/4 held, early / late | 8 / 10 | 7 / 7 |
| 3/4 held + tail, early / late | 7 / 10 | 5 / 7 |
| 6/8 plain, early / late | 12 / 12 | 10 / 12 |

   **Our listener adds two or three seeds in 12 to "higher backwards" in the held 3/4 cells.** Version 4 alone already reads them higher on about half or more, and the 6/8 cells nearly always. So the main cause is in Q's streams and scales (and in the reading of 6/8 as two beats). Our held matter adds to it: walked backwards, a held song's closes and returns are cut in other places.
