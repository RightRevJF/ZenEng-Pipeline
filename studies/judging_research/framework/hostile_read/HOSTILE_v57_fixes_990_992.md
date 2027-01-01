# v57 fixes 990, 991 and 992 as they now stand, read as a hostile reader

*Judging research, pass of 1 Jan 2027, 18:17 ET. The maintainer's 14:25 (the three lines of 990), 16:25 and 17:25 (item 2). Code read at luthier-v8-stage1 cd2f2d9c. Script: `checks_v57_fixes_990_992.py`; forecasts Q1 to Q5 were committed and pushed at f331f422 before the one run; output in `checks_v57_fixes_990_992.out.txt`.*

*The engine's committed code was run read-only from two worktrees: before fix 990 (ae6e205d) and now (cd2f2d9c). Lyrics 78 and 79 were copied to a scratch folder, built 200 times, K 4, with the same seed. Nothing was written into any repo.*

## Verdict: nothing in the three fixes moves a note, and fix 990 records what it says it records. Six small things to mend in the intake, none of them sound.

## The forecasts
- **Q1 held, for both lyrics.** Every melody note is the same, before and after. So is the whole record, apart from the three new fields: survivors 136 and 171 of 200, the deaths and the stats included. *This is a second check by another hand, not the maintainer's full test.* Candidate order and the random draws are not in the record, so they were not compared.
- **Q2 held.** With every intake field filled in, notes and record are the same as with none.
- **Q3 held.** Each line with a source is made "copy", "again" or "818 again". Lyric 79's line Verse 1:6 is "818 rhythm", and its source is not written. *The engine knows the source: line 873 borrows from `lines[(sec, j)]`.*
  - Mend: write `lines_of` for "818 rhythm" too, marked as rhythm only. Item 2.4 promised the source "where it sings another", and a borrowed rhythm is half of that.
- **Q4 not met.** No pick here shows a line that waited (870) and then took 818's line or rhythm. *Still true in the code:* a line keeps its last label only, because 868 is overwritten at 876 and 877. Say so in the field's description.
- **Q5 held, all six parts.** `intake()` on made-up lyrics:
  - **(a)** A `sung_by` key that names no section ("Chrous") is dropped with no note.
  - **(b)** `{"verse": "one"}` also marks "Hook" and "Middle 8", because `kind_of()` falls back to "verse".
  - **(c)** A `room_range` with no section for all or both is dropped with no note. *This happened in the real build:* lyric 79 has no chorus, and its filled-in range vanished.
  - **(d)** `turns_at` "Verse 9:99" is recorded as given.
  - **(e)** The record holds no definition of one, all or both. The 17:25 adopted the audit's "define them in the record".
  - **(f)** A range given high note first is recorded as given.

## Mends, all to `intake()` and none to a note
1. Give a note for each key in `sung_by` that matches no section.
2. Match the kind only for a name whose kind `kind_of()` really finds, not its fallback.
3. Keep a given `room_range` whoever sings, or give a note that it was dropped.
4. Give a note when a `turns_at` names no section or line. Readings 3.1 reads that field.
5. Write the three definitions into the record, once.
6. Order the range, or give a note.

*The docstring's "both in turn" should be said in the record too. "Both" could also mean one voice with the room joining at once.*

## A slip in my own script, declared
The last line of each lyric, "notes' own 'of' agrees with lines_of: False", is not a disagreement. In these builds no note carries the older per-note `of` field, which is written only under a design option. Empty against 29 entries prints False. The run of record stands. The line says nothing about fix 990.

## What this cannot say
- It covers two lyrics and one seed.
- It checks the record, not the event stream or the random draws. That full test is the maintainer's, promised before anything is called v57.
