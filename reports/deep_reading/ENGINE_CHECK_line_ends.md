# What Luthier already does at a line's end (deep reading, 28 Dec 2026, on the maintainer's word of 04:10)

*(First put up 28 Dec 2026, 04:59 ET; last changed 28 Dec 2026, 04:59 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

**The question:** does the engine already keep one thing back for the borders, keep several, or keep none?

**What I read,** on branch luthier-v8-stage1: `lib/luthier/README.md` (the sections on 844, 885–889, 899–912 and the line joins), `REVIEW_stage12.md`, `metre_engine.py` (searched for ends, rests, entries, joins and degrees, and read at those places, not whole), and the summary tables `kept_line_ends.json`, `kept_line_endings.json`, `kept_word_weight.json`, `kept_silences.json`. **I opened no song.** The tables are counts over many.

## The answer: it keeps one thing, and the thing is time
**A wait of two beats or more before the next sung syllable is all but kept for the ends of lines.** By the tables the engine draws from:

| Time from one syllable to the next | Inside a line | At a line's end |
|---|---|---|
| under a beat | 72 in 100 | none (the table begins at one beat) |
| one beat | 22 | 18 |
| a beat and a half | 5 | 7 |
| **two beats or more** | **0.3** | **75** |

- So if a listener meets such a wait, in lines of eight syllables, it is a line's end 97 times in 100.
- **It leaks at one end in four.** 25 line ends in 100 have a wait that is common inside lines. The engine draws the kept share of these on purpose (fix 899, "lines that run on").
- **What it tells:** about 3.1 bits a line, of the 4.3 it takes to say which of eight syllables ends the line, when lines vary in length.
- Outside 4/4 pop the older rule stands (844): an eighth at least for the last note and a full beat of rest after it, always.

## Has it a second sign?
- **Yes, metre.** A line fills whole bars, and its first syllable is placed by the kept shares before, on and after the bar line (771, 911). So the ends come at even distances.
- **Yes, return.** Lines sung again, and copied, bring their own edges.
- **No pitch and no leap.** I found no rule that gives a line's first or last note a pitch, a degree or a leap of its own. The one that comes nearest (`LUTHIER_JOIN_MOVES`, the move from one line to the next by the kept shares) is a trial and is off. The song's last chord is drawn first (822), but that is one end and not every line's.
- **One thing spends the sign elsewhere:** a rest set inside a line where the sense breaks (`caesura`, 749.301). It is asked for by a design and is rare.
- Hymn mode holds line ends, but one hymn on file had no breath of a beat anywhere until it was mended (749.19, 749.20).

## What that makes of my page
**"Keep one thing back, and use it only at the border" is not a new recipe for the engine. It is what the engine does, and why that is right.** What the page adds is the price, and one fact I had not seen: **time is the cheapest thing to keep.** A wait of two beats is so rare inside a line that giving it up there costs almost no freedom. It is paid for in seconds and not in choice of notes.

**What I do not say:** that the one line end in four without the sign is a fault. Those lines run on in the songs the tables came from. Whether the second sign carries them is a question for made-up lines first.

**Not checked:** whether finished songs from the engine keep the sign as well as its tables do. The review of v25 gives figures near the kept ones for three songs, and I did not open any.
