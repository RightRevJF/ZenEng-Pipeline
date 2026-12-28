# The rule for the twenty fresh tunes (test songs, 27 Dec 23:2x ET), written and committed before any tune is drawn

For the count admitted by the maintainer at 23:05: deep reading's forecast on fresh unmarked made-up tunes. Test songs writes the tunes by this rule. Research vectors runs the standing listener on them once, and deep reading sees them only with the result. **Test songs has seen none of the listener's output on any of them, and will run no listener on them.**

## The tunes
- **Twenty tunes of sixteen notes,** four lines of four notes each. Sixteen notes, so that the exact cheapest reading can be found by research vectors' exact search.
- **Ten with a returning line:** A B C A four times, A B C B three times, A B C C three times.
- **Ten with none:** A B C D ten times.
- **Order:** tunes 1–10 are the returning ones in the order just given; tunes 11–20 are the A B C D ones.
- **Unmarked:** every note one beat, no rest anywhere. Nothing in the sound marks a line's end.
- **Pitches:** seven classes, the cents 0, 200, 400, 500, 700, 900 and 1100 (one major scale, one octave). The notes are given exactly, as (beats, cents, rest) = (1, cents, 0), and are read as given, with no noise added.

## How a line is drawn
- Four pitches drawn uniformly from the seven, with no pitch twice in a row.

## What every pair of different lines in a tune must satisfy (else the later line is drawn again)
1. **Not the same line in any of the page's ways:** not equal as it was, backwards, turned over, or both, in places (the pitches) or in steps (the intervals). In steps, a line moved up or down counts as the same.
2. **Not one note apart:** they do not differ in exactly one note, in places or in steps.
3. **No two-note figure in common,** in places: no adjacent pair of pitches appears in both lines.
4. **No two lines begin with the same two notes.**
- A line is also compared with itself turned round: a line that equals its own backwards, turned over or both, in places or in steps, is drawn again.
- A returning line is the same line exactly, note for note.

## The draw
- Python's random.Random(20261228). Tunes are drawn in order 1 to 20, and in each tune, lines in order A, B, C, D (where D is drawn). A rejected line is drawn again from the same generator.
- No line of any test-songs probe earlier today is used: [0, 200, 400, 500], [700, 500, 900, 1100], [300, 800, 100, 600], [1000, 250, 650, 1200], [0, 300, 700, 200], [900, 400, 1100, 600], [500, 1000, 150, 800]. These are excluded by name.
- Nothing else is chosen. If the draw were ever run again from the same seed, it would give the same tunes.

## What is handed over
- tunes.json: for each tune, its number, its pattern, its four line pitches, the sixteen notes as (beats, cents, rest), and the true line ends (after notes 4, 8, 12 and 16).
- The script, draw.py, which turns this rule into the tunes and checks every condition above.

## Added 27 Dec, after the count of 23:27, for any second draw only
- If a second set of twenty is admitted, it is drawn by this rule unchanged, with **random.Random(20261229)** in place of 20261228, written to tunes_2.json by the same draw.py. The seed is fixed here, before any ruling and before any second forecast is read, so that no seed is chosen later.
- A count on the first set may not be used to change any condition above.
