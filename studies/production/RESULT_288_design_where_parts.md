# 749.288 result: the design's positions and the parts writer

Rule file: `PREDICTION_288_design_where_parts.md` (a0a04934, committed before any code). Code: `lib/luthier/design.py`, `lib/luthier/parts.py`, both new files. Test: `songs/p32/test_288.py`, results in `songs/p32/test_288.json`.

## The melody the test ran on, said plainly

Song 32's 9 November melody cannot be rebuilt. Its own search (`melody_p32.py 500`, seed 20261108 + 32) now freezes order 3952c8b096ff, where 9 November froze c0bfe2d3ef48: the shared libraries have changed since. So the test runs on today's rebuild by song 32's own scripts: the top pick 536ccf8641d1, 82 bars, 3:13, the same length as the delivered song. 9 November's two hand edits were made for that pick's lines and are not applied. The reference parts are `build_p32.py`'s on this same melody (`songs/p32/song_record.pkl`, not committed). The parts writer was given only the melody, the chords, the form and `songs/p32/design.json` (version 2).

## Against the marks

| Mark | Result |
|---|---|
| 1. The same jobs in the same bars (piano, cello, strings) | **met**: the bar sets are equal for all three |
| 2. Note for note: the cello's answers, its interlude with DAWN raised to C♯4, the piano's coda cell | **met**, all three exact |
| | and every other job: piano 478 of 478 notes equal, cello 78 of 78, strings 46 of 46 (onset, length, pitch) |
| 3. Nobody in the bar of "said my name"; only the strings in refrain 3 line 5's third bar | **met** |
| 4. Every position in the design resolves; every job honoured | **met**: 20 jobs, 20 honoured; the summit, the 8 aimed words, the turn and the 3 silences all resolve |
| 5. Unset | **met by construction**: the commit adds new files only (`git show --stat`), and nothing in the engine imports them. The byte runs of 54, 55, 52 and 53 are the maintainer's merge check. |

Velocities aren't marked. They follow `design.dynamics` by section, with the jobs' own steps, and are close to `build_p32.py`'s but not checked.

## What it says, and what it cannot

The engine now has song 32's parts as general jobs. Given a design, it writes them: the walking figure, the bare verse, the held chord on "Mary", the cello's answers and its sung refrain with the leading tone, the pads, swell and build, the silences, and the coda's cell. It cannot say whether this sounds like song 32 on another melody. That waits on the maintainer's melody side reaching song 32's events by search (designed lines (a)).

**Known limit:** a word that appears twice in a row in one line is read as one word unless the record marks where the second begins (`word_start`). The engine's records repeat the word on each note of a word, so the melody side should set `word_start` when it wires `where` in.
