# 749.287: a design and a lyric become the engine's spec; the first reading of the song 32 test (rule file, before code)

`PLAN_design_layer.md`; the form is `songs/DESIGN_FORM.md` (approved 11:50 with three changes); designed lines' notes are not read ((a), 11:50).

## What is built

`lib/luthier/design_spec.py` (a new file): reads a lyric (sections and lines) and its design, and writes the spec `metre_engine.Engine` already takes (as song 52's `spec52.json` did by hand): the design's chords bar by bar, a line's bars from its chords, each section's register from its range, the scale by section and line (the turn), `how` (a returning verse sung again, a returning refrain copied), and the design's entries as pins and gates. It runs the engine and writes a record with `design_honoured`: one row per entry, honoured or not, read from the notes.

In `metre_engine.py`, all inert without the new spec keys (so no switch, and the unset songs cannot change):
- `scale_by`: the scale by section or line; a copied or again line whose source is in another scale is moved degree for degree (minor third to major third).
- line rule `pin`: a syllable's pitch given; line rule `seed`: the line opens on another line's first n pitches.
- (749.286's summit is already in.)

Since the engine writes Verse 1 before Refrain 1, the title cell is seeded from Verse 1's first line (the same four notes shared), not the other way round. The cell's shape is read as: its last stressed syllable is the section's cap and the syllables after it hold it. That reading is mine, from song 32's words ("the peak on GAR- held through -den-er"); the form needs a machine field for it, asked of the songwriting session.

## Not in this step (each will read "not honoured" in the record, by design of the check, until built)

The voice's bars of silence inside a line; the cell's return inside Refrain 3's fifth line; tempo and loud-and-soft as anything more than marks carried; every player's job (the songwriting session's row).

## Marks for this step (song 32's lyric and `songs/p32/design.json`; engine settings: again_own 4, lean, clash rule; 1,000 builds)

1. A record is written; the pool is at least 30.
2. Honoured, read from the notes: the summit ("earth", the one highest note); all eight aimed words on their pitches; the turn (no F-sharp, C-sharp-as-scale-tone or B natural sung before "Mary" other than over a chord that holds it; "Mary" on F-sharp); the cell's peak; Refrain 2 equal to Refrain 1; Refrain 3's first two lines Refrain 1's moved to major; verses 1 to 3 and the cell opening on the same four pitches.
3. Every sung note inside the voice (D4 to A5) and each section inside its range.
4. The tune's counts no plainer than song 32's own, read by one reader on both: range, pitches, sixteenths, different pitch lines by section.
5. Unset: 54, 55, 52, lyric 53 byte for byte; lyrics 76 and 77 on the 749.285 arm byte for byte.

I expect misses on this first reading and will record each.
