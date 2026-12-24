# BUILD 3: the bar, found (formulas window, 24 Dec 2026)

Rule 17, deepening Job B. ONE_PAGE said the system's greatest lack was that the listener "is told where the bar and the units fall." This page takes the bar away and has the plain listener find it. Paper only, made-up tunes only; counts by `bar_found_check.py` beside this page. Nothing is tested against music.

## 1. The rule, which is the one cause again

The listener is given the notes and no bar. It tries every carving it can hold: bars of 2, 3, 4, 5, 6 or 8 notes, beginning after 0, 1, 2 … notes (28 carvings). Under each carving it reads the tune exactly as in BUILD_the_ledger. Notes before the first whole bar are paid raw.

    the bar it finds          =  the carving under which Paid is least
    what it pays meanwhile    =  −log₂ of the average, over the carvings, of the chance each gave to the notes so far
    not being told costs      =  that, less the Paid of the best carving          ≤  log₂(number of carvings)
    it commits                =  at the first note where the cheapest carving is 3 bits clear of the next

- **This is "nothing in vain" applied to the units themselves.** The listener carves where carving leaves it the least to pay and to hold.
- **The bound is exact and is arithmetic:** an average over 28 things can never be less than a 28th of the best of them. So a bar that can be found at all costs at most log₂ 28 = 4.81 bits to find, whatever the tune.
- **New constants: two.** The list of bar lengths it will try, and the 3 bits it wants before committing. Neither is taken from a song.

## 2. Worked on the first song

Paid over the whole song under the best start for each bar length:

| Bar length (notes) | 2 | 3 | **4** | 5 | 6 | 8 |
|---|---|---|---|---|---|---|
| Paid (bits) | 32.6 | 129.6 | **31.28** | 109.4 | 74.2 | 47.9 |

- **It finds the bar the song was made in: four notes, beginning at the first.**
- **Bars of two notes come within 1.3 bits.** That is the figure's own doing: G = 1 2 4 3 is the pair 1 2 followed by itself turned over, so the song is nested one size further down than I built it. The listener sees that without being told.
- **Not being told costs 4.32 bits** on a song that costs 31.28. It commits at the 6th note, to the half-bar; the choice between half-bar and bar stays within 3 bits to the end.

**One carving by hand: bars of eight notes** (the song's lines taken as its bars). The lines are X = G T, Y = B R, Z = G G, in the order X X Y X Y Y X Z. Y is X turned over and backwards, so one figure of eight notes serves both; Z is a second figure. A new figure of eight notes costs 16 bits.

| Bar | Heard | Votes | Chance | Paid |
|---|---|---|---|---|
| 1 | X | nobody | new, 1 | 16.00 |
| 2 | X | nobody | 1/5 | 2.32 |
| 3 | Y | nobody | 1/5 | 2.32 |
| 4 | X | Y×1 | (1/2)/4 | 3.00 |
| 5 | Y | nobody | 1/5 | 2.32 |
| 6 | Y | Y×2, X×1 | 2/4 | 1.00 |
| 7 | X | X×1 | 1/2 | 1.00 |
| 8 | Z | X×2, Y×2 | (1/5)/3, and new | 3.91 + 16 = 19.91 |

Total 47.87 bits, against 31.28 for bars of four: carving by lines wastes 16.6 bits, most of it (13.3) the price of treating the last line as a wholly new thing when half of it was old.

## 3. More tunes

| Tune | The bar it finds | Paid there | Next cheapest | Not being told costs | Commits |
|---|---|---|---|---|---|
| first song | 4 notes, from note 1 | 31.28 | half-bars, 32.62 | 4.32 | note 6 |
| second song | 4 notes, from note 1 | 35.49 | half-bars, 36.86 | 4.34 | note 6 |
| a loop | 4 notes, from note 1 | 22.39 | half-bars, 23.64 | 4.16 | note 14 |
| first song after a 1-note pickup | 4 notes, from note 2 | 33.96 | half-bars from note 2, 36.52 | 4.58 | note 7 |
| first song after a 2-note pickup | 4 notes, from note 3 | 33.96 | 8 notes from note 3, 43.97 | 4.81 | note 6 |
| first song after a 3-note pickup | 4 notes, from note 4 | 33.96 | 8 notes from note 4, 43.97 | 4.81 | note 8 |
| 150 tunes of the four forms in any order | 4 notes, from note 1, in all 150 | | | 4.34 to 4.42 | |

- **A pickup is found for what it is.** The bar is placed after it, and the pickup costs its raw notes and no more.
- **The first thing fixed is the half-bar, and always in the right place:** every commitment in the table lies on the grid of the bar finally chosen.
- **In all 150 random tunes, every carving off that grid is dearer by at least 11.7 bits.**
- **A loop is the slowest to commit** (note 14): with nothing changing, carvings are told apart only by what they cost to begin.

## 4. What this does and does not settle

- **Settled for these tunes: the bar need not be told.** It costs under 5 bits to find and is fixed within the first two bars (four, for a loop).
- **Not settled: tunes whose notes differ in length, or have rests.** Every tune here has equal notes and a figure to a bar. Where the signs of an ending are in the lengths, research vectors' commit time does the finding (their ONE_PAGE, lines 2, 5 and 6). **The two are one rule:** theirs commits when the signs of an end are strong enough; mine commits when one carving is cheap enough. Both are odds, in bits, and they add.
- **Still told: that sizes go in doublings,** and the list of bar lengths to try.
- **Holding 28 carvings at once is more than a small listener can do.** The count above is the ideal. A small listener would keep the two or three cheapest, which on these tunes always include the right one from the sixth note.

## 5. What it would have the engine do when it writes

- **Read back the bar the song teaches.** Carve the finished tune every way and check that the cheapest carving is the written bar. If another carving comes within a few bits, the tune's metre is in doubt to a listener, whatever the time signature says.
- **Read how soon.** The note at which the carving is 3 bits clear is when the listener has the metre. An opening that leaves it open for long is a choice, and should be made on purpose.
