# Section ends from the notes: a draft and its coding check (19 Dec, 01:20 ET; no Q read)
**Why:** test songs' grouped_4 has the nursery's own notes, regrouped, moving Q from the 98.5th to the 14th percentile. Given section boundaries are not the notes, and a writer could choose them to raise Q.

**Draft (`sections_read.py`):** a section begins where a run of returned lines begins or breaks, using the listener's own match. No constant.

**Coding check (`sections_check.py`; 100 made-up songs, path_test.GEN_H; no Q):**
- 390 of 543 given starts found (0.72);
- 215 read starts not given.
- Strophic songs come out exact.
- Verse–chorus songs break inside verses, because made-up verses repeat their own lines.
- A variant that follows the run it is in (a run that can go on, goes on) was worse (336 found, 222 extra); it chained strophic verses into one run. Reverted.

**Read:** segmenting a song by what returns is the known hard problem of music structure analysis. No constant-free rule of mine recovers the given sections well enough to stand in for them.

**A cleaner route, offered, not built:** let Q need no sections.
- Drop the given section scale.
- Build the rungs above the line from the line count alone: lines in twos, fours, and so on from the song's start (PAIRS without section edges).
- Then grouped_4 reads the same as the nursery by construction, and a writer cannot game the grouping.
- What it costs: the phase of the twos is fixed at the first line (a pickup line shifts every pair), and form is then read only through the listener's held matter.
