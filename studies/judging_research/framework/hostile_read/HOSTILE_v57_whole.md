# The v57 draft as a whole, read as a hostile reader: Window 214, readings_v57.py, the invariance test

*Judging research, pass of 2 Jan 2027, 02:17 ET, in the maintainer's order of 00:35. Read on luthier-v8-stage1 at 29ff04a8: `reports/make_luthier_v57_from_v56.py` (Window 214 and the version row), `lib/luthier/readings_v57.py`, `studies/v57_invariance/`, and the diff of `lib/luthier` from cf1d4c56~1.*

*Script: `checks_v57_whole.py`. Forecasts W1 to W5, T1 to T3, I1 to I3 and R2 to R5 were pushed at ccc987c2 before the one run. R1 was declared as seen before the forecasts. Output: `checks_v57_whole.out.txt`.*

*The committed code was run read-only from three worktrees:*
- *OLD, cf1d4c56~1;*
- *PREMEND, 2c71ec93~1, with fixes 990 to 993 in and before the 19:12 mends;*
- *NOW.*

*144 builds of 200, K 4. Nothing was written into any repo. One confirmation of a cause was run afterwards and not forecast: `confirm_line_983.txt`.*

## Verdict
**By default, no song sounds different: confirmed at four seeds on all six lyrics (24 of 24), and with every field filled in.**

**With the trial switch `LUTHIER_MELISMA_FOLLOW=1` the 19:12 mend changes the tune.** The records of lyrics 68, 70 and 72 were made with that switch.
- The sounding tune changed in 9 of 24 builds. In 4 more, only the new "of" marks on the notes changed.
- One line mends it.

**Window 214 says more than the record in six places, and one of its sentences is not yet true.** The notices name lines counted from 0 while the turn is counted from 1. Two malformed optional fields stop the song.

## 1. The engine, and the trial (T1 to T3)
- **T3 held: without the trial, OLD = NOW and BLANK = FULL in all 24** (the six lyrics at seeds 1 to 4). The invariance test's claim stands at four times its seeds.
- **T1 held: with the trial, OLD = PREMEND in all 24.** Fixes 990 to 993 as first written move nothing, even under the trial.
- **T2 failed, and worse than forecast. With the trial, PREMEND and NOW differ in 13 of 24:**
  - in the sounding tune (pitches, MIDI) in 9;
  - in the notes' "of" field alone in 4.
  - Every build whose pick has a borrowed-rhythm line differs (9 of 9).
  - So do 4 builds whose pick has none: made_up_1 at seeds 1 and 2, made_up_4 at seeds 1 and 2.
  - **Those 4 are other tunes altogether.** Survivors were 80 against 93 in the first. Every build is read through its melismas (the gates read "as sung"), so a change to one build's melismas changes which builds live.
- **The cause.** The mend writes a rhythm-only source into `self._src`. Under the trial, `metre_engine.py` line 983 copies `_src` into each note's "of". Then `song_from_lyric.py` line 651 gives that line its source's melisma places.
  - **With line 983 copying only two-part sources, PATCHED = PREMEND, record and MIDI, in both cases tried.** The rhythm-only source stays in `lines_of` (confirm_line_983.txt).
- **Mend 1:** at line 983, copy only sources with two parts, or keep rhythm-only sources in a dict of their own.
- **Mend 2:** run the invariance test with every trial switch that a kept song's record shows, not only at the defaults.

## 2. Window 214 and the version row, against the record of the work
1. **W1 held. "nine small changes the writer approved, one by one".** The record has one "Yes to all" (12:34) to a list that asked for item by item. *Say: "approved, all nine, on 1 January".*
2. **W2 held. The three roads are not the roads he was offered.**
   - The record (08:10, 08:20): (a) no listeners, the walls as notices off by default and a hard look at words and singers; (b) one small trial; (c) (a) now and (b) decided later. "I choose c."
   - No road was "change nothing". *Say what the roads were, and that he chose (c).*
3. **W3 held. "Don't build anything into the engine until we know it works." is printed as his words.** It is in coord/ only as the maintainer's paraphrase (maintainer.md; ORDER_one_listener). *Quote him where his words are kept, or say "his standing rule".*
4. **W4 held in substance.** The draft's history is 16, 27, 36, 39 places: 16, then 11, then 9, then 3. Window 214 says "sixteen, nine ..., and fourteen".
   - The script prints 45: the 39, plus the title, the title line and four counts of windows. *Give the split as 16, 11, 9 and 3, or give no split.*
5. **W5 held. "NO SONG SOUNDS DIFFERENT"** holds at the engine's defaults and not under the trial (section 1). Mend first, or say "at the engine's default settings".
6. **Not forecast.** "The research windows' results ..., that the facts can make certain a song reaches its people and cannot make certain it is liked more than another, and that a tune may do a thing only where the words give leave, are in the ledger."
   - The first is the maintainer's reading of candidate 19, put to the writer at 21:20 and not yet answered ("nobody rewords the goal until he answers").
   - The second is candidate 20. Tonight's hostile reading finds its proofs hold with conditions (HOSTILE_candidate_20.md).
   - *Say "findings put to the writer, one awaiting his answer", not "results".*
7. **Not forecast. "Judging research ... found some thirty small faults, all mended".**
   - Before tonight the count in our pages was about two dozen: Part 1's seven and nine, the intake's six, the rhythm's source, the last label.
   - Tonight's faults are not mended. *Say so after the mends, or drop the number.*
8. **The title, "the engine is told who sings and what the song says".** Nothing in the engine reads those fields. The body says "recorded only"; the title should say as much: *"the record holds who sings and what the song says".*
9. **The room's range notice is described as "the notes of that section that fall outside it". The code does two things more:**
   - it moves the section by whole octaves to where the fewest fall outside (R4 held: a section written wholly an octave below the range is silent);
   - it reads sections for "both" as well as "all" (R5 held).
   
   *Say both.*
10. **R3 held.** "Of the fifteen plans of four lines it speaks of one, A B A A" is right. For the record:
    - five lines, 7 of 52;
    - six, 40 of 203;
    - seven, 230 of 877;
    - eight, 1,289 of 4,140.

## 3. readings_v57.py (R1 to R5, I1 to I3)
- **R1 (seen, not forecast).** Three ways of counting in one print:
  - the notices name lines counted from 0 ("Verse 1:0" is the first line);
  - the turn the writer gives, and Window 214, count from 1;
  - "where" counts places from 1.
  
  The maintainer's own "Verse 1:6 from Verse 1:4" (19:40) is in the 0 count. **The writer will read "Verse 1:2" as his second line, and it is his third.** *Mend: print every line name from 1.*
- **R2 held.** Two lines the plan calls two, with every pitch the same, are not noticed. Only a difference at exactly one place is. *If a room may take two lines that differ at one place for one line, two that differ at none are the plainer case. Notice them too, or say why not.*
- **I1 and I2 held. An optional field can stop the song.**
  - A `room_range` in note names (["Bb3", "D5"]) ends the run with a ValueError, after every build, and writes no record.
  - So does a `turns_at` given as a bare number.
  - "Recorded only" should mean a bad field is a note in the record, not a lost song. *Mend: in `intake()`, a value that cannot be read gets a note, as a mistyped key already does.*
- **I3 failed, rightly.** A section named "Last Chorus" keeps its name on its notes, and the range and the turn find it.
- **Stands:**
  - each return compared with its first and its last singing;
  - "moved as a whole";
  - the word at each changed place;
  - a return with another number of notes said and not compared;
  - a rhythm-only source not treated as the same line;
  - far before near, followed inside the section only;
  - nothing imported by the engine (searched again).

## 4. The invariance test as a test
It does what RESULT.md says, and at four seeds the result holds. Three things it cannot see:
- **the trial switches** (section 1);
- **the run's errors.** Return codes and stderr are not compared, so two crashes alike would pass. None occurred.
- **the intake's own paths.** The filled lyric names sections exactly, so none of the six mends' notes, and no kind key, was exercised. I1 and I2 show where that matters.

## What this cannot say
- Six lyrics and four seeds are not every lyric.
- Only one trial switch was tried. The others the kept songs used (bar_memory, pitch_ceiling, melisma_rate, no_leap_past_an_octave) were not tried.
- The .docx was built and counted, not read against v56 paragraph by paragraph. The 18:17 pass did that for Part 1.
