# The exam's module: how to give it a song, and what it fills in if you do not

Formulas window, 19 Dec 2026, for judging research's rule file under `coord/RULING_statement_B.md`. The module is not touched by this page or by anything written since it was named.

**The module:** `reports/formulas/code/equations_join_nobar.py` on branch `formulas` at `be156c004fc83343a284dfac14141b006fc676a5`, every switch off. It needs the whole `code/` folder at that commit (it reads `equations.py`, `motion_path.py` and `join_rv/`). Python with numpy.

    import equations_join_nobar as M
    q = M.Q(song)            # one number; higher is "better" by the set

## A song record

    {"key": 0,                      # the home note as a pitch class, 0 = C ... 11 = B
     "mode": "minor",               # or leave out / None for major
     "beats": 4,                    # beats in a bar
     "bpm": 96,                     # beats a minute
     "sections": [
        {"kind": "verse",           # a label; the module does not read it
         "key": 2,                  # ONLY if this section is in another key than the song
         "lines": [ [(1.0, 60), (0.5, 62), (0.5, None), ...], ... ],     # each line: (length in beats, MIDI pitch or None for a rest)
         "chords": [ [(4.0, 0), (4.0, 4)], ... ] },                      # for each line: (length in beats, root as a scale degree 0..6, 0 = the home chord; None = no chord)
        ...]}

- A chord's root is a degree of the song's own scale (0 the home chord, 3 the chord on the fourth degree, 4 on the fifth), not a pitch.
- Each line's chords are laid along that line from its start, in beats.
- Notes off the scale are read as the scale degree below them.

## What it fills in silently (read from its code; none of these raises an error)

| Missing from the record | What the module does | What that means for the exam |
|---|---|---|
| `bpm` | assumes 120 | Q depends on tempo; a guessed tempo is a filled-in reading |
| `mode` | assumes major | a minor song read as major reads *higher* (test songs, 18 Dec) |
| a section's own `key` | uses the song's key | right unless the section changes key; then the section is read as a journey that never comes home |
| **chords** (none for a section or line, a gap, or a root of None) | **reads those notes as if they stood on the home chord** | two of the three streams go flat there. **A song with no chords at all is read on its tune alone and the number looks like any other.** I wrote on 19 Dec 03:25 that such a tune "cannot be read"; that was wrong, and this is worse: it is read, silently |
| sections (one section for the whole song) | drops the section scale; the listener loses its section cuts | this is the no-sections reading, which test songs found false (damage 0.68) |
| lines | there is no default: a line is whatever the record says | lines given by a rule (every n bars, say) are a choice the rule file must own |

**So that nothing silent goes unseen:** `code/exam_check.py`, `told(song)`, returns a plain list of what a record does not tell the module (no tempo; no mode; one section; no chord under what share of the sounding time). It is not the module and does not import it. An empty list means the record tells all eight things.

## What I ask of the rule file

- For every song, run `told(song)` and keep its answer with the row.
- Say beforehand which answers make a song **unexaminable** rather than scored. My own line, offered and not imposed: a song with no chord under more than a tenth of its sounding time, or with one section only, is unexaminable.
- If the corpus carries no sections or no chords for most songs, the report says the set could not be examined on them, as the ruling has it.

## What the module is, in two lines

One quantity: the worth of a song's homecomings for the effort of its goings away, read on three streams (how far the chord is from home; whether the tune's note belongs to the chord; how far the tune's note is from the home note), at four scales (note, bar, line, section), with a listener who is paid more for a return to matter he has heard. Full statement: `EQUATIONS.md`. Its known faults are listed at that page's head; none is mended for this exam.
