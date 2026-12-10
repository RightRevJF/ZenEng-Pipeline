# J4-oh: which run is of record (written after run 1, before any fix or second run)

**Run 1 is the run of record:** `result.json` and `table.md`, from `run.py` at ac827c26 on records made by `J4_degradation/hooktheory_to_record.py`
as it stood at aa2bf21f.

**What was found after run 1 (a fault in this window's converter, not in `oh_measures.py`).** Looking at why two originals read far below chance on
DOWNBEAT_FIT (real16, "Last Christmas", 0.12; real03, 0.25), the converter was found not to do what its own docstring says ("chords a beat (names)"):
1. **Chord names drop or falsify extensions.** `chord_name` maps only nine interval sets; every other Hooktheory chord becomes a plain major triad.
   So a minor ninth (3, 4, 3, 4; 28 chords in the 20 songs) is written as a *major* triad (wrong third), and an added ninth (4, 3, 7; 27) loses the
   ninth. "Last Christmas" opens on E over D(add9): E is in Hooktheory's chord and not in the record's. In the 20 songs, 928 chords: 120 or so carry
   an extension the record drops, and the minor ones among them are written major.
2. **Chords are not placed a beat.** Each bar lists the chords that overlap it, spread evenly over the bar, whatever their real onsets.

Both faults hit the original and its copies alike, so they add noise to the chord measures (DOWNBEAT_FIT, HELD_FIT, the cadences) and do not favour
either side; they do not touch LINE_END_HOLD, which reads no chord. J4's 45 measures read no chord symbols, so J4's verdicts stand; its k9 copies
were made from the faulty names and are remade below.

**The fix (to the converter's stated rule, not to any outcome):** each bar written as the chord sounding at each of its four beats (one symbol when
all four agree, two when the halves agree), and each chord named with its full Hooktheory quality in names both `oh_measures.parse_chord` and
`degrade.chord_tones` read right (m7add9, 7add9, maj7add9, add9, madd9, 6, sus47, m7b5, dim7; a set not listed falls back to its triad, never to a
wrong third). Then the 20 records and their T1 copies are remade by the same `run_t1.py` and seeds, and `run.py`, unchanged, is run again as
**run 2**, reported beside run 1. Run 1 stays of record; run 2 is reported as what the measures read on records that carry the chords as transcribed.
