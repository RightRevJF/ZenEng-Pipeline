# 749.288: the design's positions, and the parts writer (rule file, before code)

Songwriting session, 29 Nov 2026, at the maintainer's 11:50 post (design form approved with three changes; designed lines (a); code on main, new files only). Built on `songs/DESIGN_FORM.md` and `songs/p32/design.json` (design_version 2). This is a port of `songs/p32/build_p32.py`'s parts into the engine as general functions.

**No existing file changes.** Both pieces are new files on main: `lib/luthier/design.py` and `lib/luthier/parts.py`. Nothing in the engine calls them until the maintainer wires them in. So the unset songs cannot change. That is checked anyway (mark 5).

## Part 1: `lib/luthier/design.py`, one shared function for positions

`where(entry, rec) -> dict(tick, end, bar, section, line, syllable, note)`, used by the melody side and the parts side alike. A record gives `form` ([name, kind, bars]), `bar` (ticks a bar), `melody.notes` ({on, dur, midi, sec, line from 0, text, stress, melisma}), and either `line_starts` ({section: [tick per line]}) or `spec.slots` ({section: [bars per line]}). Positions:
- `"start"` resolves to tick 0. `{"section"}` resolves to the section's first tick.
- `{"section", "line"}` resolves to the line's first tick. `{"section", "line", "bar_of_line"}` resolves to that bar.
- `{"section", "line", "word", "nth"?}` resolves to the word's stressed syllable. That is the first note of the word marked stressed, or its first note where none is. A word is matched without case or punctuation, and the nth occurrence in the line counts.
- `{"section", "line", "after_word"}` resolves to the tick after the word's last note ends.
- `sections` / `lines` / `bars` lists (in jobs) resolve to bar ranges.

A position that resolves to nothing raises `DesignError` naming the entry. It is never dropped.

## Part 2: `lib/luthier/parts.py`, every player's notes from `design.players`

`write(rec, design) -> (parts, honoured)`. `parts` is {player: [{on, dur, p: [pitches], vel, sec, job}]} in the record's ticks. `honoured` has one line per job: the job, its player, and the bars where it was written. A job not in the fixed list, or with a position that does not resolve, stops with `DesignError`. Velocities come from `design.dynamics` by section, plus the job's own steps.

The jobs, as `build_p32.py` played them, made general:
- `figure`: chord steps in the hand's register, one per `step_len`.
- `bare`: the same with root and fifth, slow (or together).
- `chord_on_beats`: a voicing at `low`, `n` notes, on the listed beats, held to the bar's end or a beat.
- `held_chord`: one chord a bar.
- `root_held`: the bar's root a bar, raised an octave where it fits the register.
- `answer`: the line's last `n` notes displaced, from `start`, ending by `end`. The held part gives way in that bar.
- `sing`: the source lines displaced, with the listed changes (`leading_tone`: the leading tone of the key at that point, held to the given end).
- `pad`: voicings, with an optional added top.
- `swell` and `build`: pads rising by `step` a bar.
- `state_cell`: the source line's notes at the section's start.
- `silent`: removes everything of that player in the place.
- `hold`: that player alone holds there.

Design silences (`silences[]`) override every job, except what the silence names.

## Marks

Test: song 32. Song 32's melody is rebuilt by its own scripts (`melody_p32.py 600`, `finalize_p32.py`, `revise_p32.py`, at their seeds), and `build_p32.py` makes the reference parts from it. `parts.write` runs on the same melody, given only `songs/p32/design.json` (version 2), the chords and the form. A small adapter turns song 32's record into the engine's record shape. It lives in the test, not the engine.

1. **The same jobs in the same bars:** for piano, cello and strings, the set of bars each part sounds in equals `build_p32.py`'s.
2. **Note for note** (onset, length, pitch) equal to `build_p32.py`'s for the cello's answers, its interlude (with the raised DAWN) and the piano's coda cell. For every other job: the share of notes equal, printed per part, and the differences listed. A difference is recorded, not tuned away after the run.
3. **Nothing sounds where it shouldn't:** no player in the bar of "said my name"; only the strings in refrain 3 line 5's third bar.
4. Every position in song 32's design resolves (`where` raises on none). Every job in it is honoured: `honoured` lists all 20.
5. **Unset:** no existing file changes (`git diff --stat` of the commit lists new files only). Songs 54, 55, 52 and lyric 53 written byte for byte as before, on the maintainer's branch with main merged.

The marks are fixed now. A miss is recorded as a miss. What the test cannot say: whether parts written this way sound like song 32's. It says only that the engine now carries song 32's parts' jobs, from a design, by general functions.
