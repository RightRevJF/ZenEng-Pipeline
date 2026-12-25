# Formulas' system on one page (rules 17 and 18; rewritten whole 25 Dec 2026)

Behind it: fifteen idea pages, six builds and one shared reading (README.md). All on paper, made-up tunes only. No song opened, nothing tested, nothing attacked.

**One command takes every reading below from any made-up tune:** `python3 read_a_tune.py "1243 4312 …"` (in this folder). It reproduces every figure in the tables. `read_lines.py` does the same for tunes with lengths and silences. `wrapper_formulas.py` hands the system to judging research's interface for the 27th (its verdict: understood late; it has passed their gate).

## The system in ten lines

1. **The listener** is small, hears one way, is changed by what it hears, and looks ahead.
2. **It keeps one ledger, in bits.** Paid: what each thing costs as it comes. News: what a second hearing still costs. Learned: the difference, which splits exactly into *understood* (spared by things that foretold rightly within the hearing) and *rote* (the rest). Held: what it carries. Foretold: what the carrying is good for.
3. **One rule governs it: least cost.** It carves the tune where carving is cheapest (so it finds its own bar), and names each new thing the cheapest way it can (so a figure with one note changed is a relative, at a price, and not a stranger).
4. **Nothing in vain.** What is held and foretells nothing is waste: Held less Foretold, over the song's seconds.
5. **The nest.** Units go in doublings; what is opened last closes first; two sizes foretelling different things is a crossing.
6. **The clean ending.** The last notes let the listener put down more than they make it take up.
7. **Pitch.** The listener must find its frame from the notes (impossible if the scale is perfectly even) and must be taught where the song rests: the place that sounds when little is left open.
8. **Two distances place any tune.** From its own disorder: *order worth*, its cost with its own bars shuffled, less its cost as written. From its own loop: what it still makes *understood* in its second half.
9. **One aim under one budget.** Make what is understood late as large as possible, with Paid no more than the listener can pay in the time, and few crossings, each one meant. Order worth is how a tune with much in it comes inside the budget.
10. **Readings it can take but does not yet rest on:** the trace a thing leaves (ln(1 + stay/wait)), depth (what seeing through changes spares), and the arrow (the tune against itself backwards).

## What it derives from the notes alone

The bar. The figures, their kinships under four changes, and their near-relatives. The units at every size and what follows what. Every total of the ledger at every bar. Crossings, and where Held falls. The shift of its frame, and after how many notes it is known. The rest a song teaches, how clearly, and whether it stops there. Order worth at each size.

## What it must still be told

- **The notes** (pitch, start, length), **how many places the octave has, and the shape of the scale** (not its key).
- **That sizes go in doublings,** and a list of bar lengths to try.
- **Its own constants, none from any song:** four changes; room for four kinds at each size and four forms of a kind; "alike" means more notes the same than changed; 3 bits clear before it commits to a carving.
- With two voices: which one is the tune.
- It is told no key, no mode, no home note, no bar and no section names.

## Every quantity on the same eight made-up lines

G = 1 2 4 3; T is G turned over, B backwards, R both; lines A = G T, C = B R. **First song: A A C A C C A [G G],** 64 notes, 32 seconds.

| Line | Quantity | First song |
|---|---|---|
| 2 | Paid; News | 31.28; 11.14 bits |
| 2 | Learned = understood + rote | 20.15 = 13.94 + 6.20 |
| 3 | The bar | found: four notes from note 1, fixed by note 6, for 4.32 bits |
| 4 | Held at the end; in vain | 54.34 bits; 0.67 of all that was held |
| 5 | The nest | 3 deep; 1 crossing (bar 15); misled 4.83 bits of Paid, 0.74 of them at the crossing |
| 6 | The ending | last step +19.34 bits; 28.34 of what is carried away never foretold: **not clean** |
| 7 | The frame; the rest | found at the 2nd note (2.81 bits); rest is pitch 2, faintly (0.33); **the song stops on pitch 3** |
| 8 | Order worth of bars; lines; quarters | +13.5; +1.9; +1.3 bits (a loop: 0; random orders: 0 on the average) |
| 8 | Understood in the second half | 0.26 bits (a loop: 1.41) |
| 9 | Best guess right | 0.62 on a first hearing; 0.82 on a second |
| 10 | Trace of each line-form, a bar after the end | A 0.98; C 0.75; the last line 1.10 |
| 10 | Depth | 25.5 bits (a loop: −5.3) |
| 10 | Backwards | 34.98 bits: dearer than forwards |

**Two more songs, chosen by the quantities and worked by hand.**

| | First | Second: A A C A A D C A | Third: A A C A C E A F |
|---|---|---|---|
| Paid | 31.28 | 35.49 | 35.08 |
| Understood + rote | 13.94 + 6.20 | 15.75 + 6.53 | **16.80** + 5.14 |
| Understood in the second half | 0.26 | 2.95 | **4.31** |
| Order worth of bars | **+13.5** | +9.2 | +9.3 |
| Last step; crossings | +19.34; 1 | +2.58; 0 | +2.58; 0 |
| Stops on its rest | no | yes | yes |
| In vain | **0.67** | 0.77 | 0.78 |
| Backwards | dearer | **cheaper** | dearer |

No one song is best on every reading. The second is cheaper backwards than forwards, so the arrow is a property of a tune and not a law (line 10).

**Made exact by counting** (more than fifteen thousand made-up tunes; BUILD_2 to BUILD_5):
- The only tunes that meet every condition of lines 4 to 6 are loops to this listener. The conditions are a budget, not a target.
- A random order learns more than a designed song, and over half of it is rote. Rote is what the fourth place in the room is spent on.
- A budget alone keeps disorder out: random orders cost a median 45 bits, and at 36 only 5 in 1,500 fit. The aim alone keeps the loop out.
- Past about 35 bits for these 32 seconds, extra spending buys rote and not understanding. That mark does not move with the listener's room. It does go with length: about 2 bits a bar at 16 bars and at 32.
- At 32 bars no built tune is free of crossings, so "no crossing" cannot be a condition. A crossing has a price instead, about a bit, inside a larger reading: *misled*, the bits paid for votes that did not come true. The three songs were misled 4.83, 5.53 and 6.47 bits, and understood late in the same order.
- On test songs' made-up song and scale, my listener and theirs now price it within 2.2 bits (92.4 and 90.2), each having taken the other's missing part.

**A second voice (BUILD_6, by the writer's word of 25 Dec; `two_voices.py`).** The same listener, the same rule, no table of chords.
- A voice under the tune is cheap when it can be said by a tie to the tune (the same bar under a change, at once or a bar later): 2.57 to 11.68 bits added to a tune of 31 to 35. A ground adds 16.71; a voice with nothing to do with the tune adds 37.18, as much as the tune.
- One note that breaks the tie costs about 9 bits: more than a new figure in the tune.
- Who leads is a number of bits with a sign (+16.29 when the under-voice answers a bar late; 0.00 when the voices move together). Played backwards it changes sign. This is the turning, now in the ledger.
- One room holds a tune and a tied voice (58.3 bits against 54.3 for the tune alone), or a tune and a loop, and not two tunes of their own.
- Two notes at once are held as one pattern (log₂ a + log₂ b bits, for periods as a : b) or as two (a place), whichever is less: one thing when a × b is below the number of pitches. The same count reads two rhythms at once and picks the cheapest held note under a bar (IDEA_two_as_one, `two_as_one.py`; not yet inside `two_voices.py`).

## The one thing it most lacks

**The size of the budget, more finely than an order of magnitude.** The form of the balance is settled (line 9). Its size must come from what is known of people, not from any song. Two open sources give it to an order (IDEA_the_rate): about 10 bits a second pass through a person, within a factor of two, in the task's own symbols. I take that as a ceiling and no finer mark, because my listener differs from a person in two ways that pull opposite ways. Against it my three small songs run at a tenth; test songs' made-up song runs at 5.8, and research vectors' second at 9. From inside the system I have only a mark for made-up tunes of one figure: about 2 bits a bar, at 16 bars and at 32.

**Everything else unsettled is listed in OPEN_QUESTIONS.md** (sixteen items, no verdicts): among them whether readiness is charged always, what counts as alike, why four, whether "nothing in vain" is measurable as I defined it, and what the system is still told.

## The writer's question: an understanding of music, or a description of what songs happen to do?

No quantity here was read off a song and no number in it was set by one. Each is defined on a listener that is small, one-way, changed by hearing and looking ahead, and would be defined the same if no song had ever been written. In that sense it is not a description. It makes claims a description could not: that the same seven lines end clean or not by their last line alone; that a perfectly even scale can never tell its listener where it is; that what a listener gets by rote is what its last place of memory is spent on. Each could be false of every song there is. But it is an account of what a song costs to follow, hold and put down. It does not say why any of that should move anyone. When I counted, only loops met all its conditions, and its measure of what a song gives still lets one random tune in seven past a loop. Its balance has a form and no size. Nothing in it has met a single song, and the equations before it failed their exam. Today it is an understanding of the listener's bookkeeping. Whether that is an understanding of music I do not know.
