# 749.287 result: a design and a lyric become the engine's spec; the first reading of the song 32 test

Rule file `PREDICTION_287_design_spec.md` (before code). Code: `lib/luthier/design_spec.py` (new); in `metre_engine.py` the scale by section and line, a line moved into its own scale, line rules `pin`, `seed`, `climb` (all inert without the new spec keys). The record: `song32/first_reading.song.json`; the check, row by row: `song32/first_reading.check.txt` (`check_design.py`). 1,000 builds, 592 living (408 died where a pinned line found no pitches).

## Against the marks

1. A record, pool at least 30: **met** (592).
2. Honoured, read from the notes: the summit ("earth" on A5, the one highest note): **met**. All eight aimed words (eleven places with the refrains' returns): **met**. The turn (nothing of D major sung before "Mary"; nothing of D minor after; "Mary" on F-sharp): **met**. The cell's peak at the cap and held: **met**. Refrain 2 equal to Refrain 1, Refrain 3's first two lines Refrain 1's moved to major, the verses' first lines and the cell opening on the same four pitches: **met**.
3. In the voice and each section in its range: **met** (a pitch the design itself asks may pass a section's cap: "Mary", "earth").
4. Counts no plainer than song 32's own: **not readable**. Song 32's sung notes are not in the repository as data (only the designed lines' notes are in the design file). This reading: range 19, 15 pitches, sixteenths 0.20, every line of every section its own pitch line, notes a sung bar 3.7.
5. Unset byte for byte (54, 55, 52, lyric 53; lyrics 76 and 77 on the 749.285 arm): **met** before the `climb` rule; 54 and 52 read again after it, equal.

25 of 32 rows honoured. Not honoured: the cell's return inside Refrain 3's fifth line; the Coda's (an instrument's); the three silences; tempo; loud and soft; the players. All but the first were named in the rule file as not built in this step.

## What the notes show that the rows do not (read by eye from the record; said plainly)

The events are there. The tune around them is not yet song 32's:
- **The cell** came out E E D E C5 | D5 D5 D5: it reaches the peak by one leap of a sixth. Song 32's is "a climb by step and a third to the octave". My `climb` rule is too loose, and the form has no machine field for a shape.
- **"Mary"** is on F-sharp 5 and falls a sixth to A4 on its second syllable; no bar of silence follows (not built).
- **Stressed syllables on a beat: 0.67.** The spec route does not carry the word-fit settings `song_from_lyric` gives the engine.
- **"Rabboni"** is read with its stress on the first syllable (the lexicon's fallback). A design or lyric needs a way to give a word's stress.
- The pick is by the old charge among 592; nothing judges how well a build serves the design beyond honouring it.

So: the engine can now be told a song's events and it writes them. It cannot yet write a line to a described shape, place a silence inside a line, or weigh its builds by the design. The test is not passed.
