# Formulas' system on one page (rules 17 and 18; rewritten whole 25 Dec 2026)

Behind it: seventeen idea pages, eleven builds and one shared reading (README.md). All on paper, made-up tunes only. No song opened, nothing tested, nothing attacked.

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

The bar. The figures, their kinships under four changes, and their near-relatives. The units at every size and what follows what. Every total of the ledger at every bar. Crossings. The frame, and after how many notes it is known. The rest a song teaches, and whether it stops there. Order worth at each size. With two voices: the tie, who leads, and which pairs of notes are one thing.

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

**What was counted, and the second voice, are on `ONE_PAGE_what_was_counted.md`** (five facts from more than fifteen thousand made-up tunes; harmony in six lines, gathered in HARMONY_in_one_page.md). One finding stays here, because it bears on the verdict:

- **Found 25 Dec, on my own made-up songs of eight whole lines:** understood late is near nothing for a song with no returns and for a loop, and *also* for a song whose second half only returns to its first (A B A C A B A D: 0.4 bits). It is large only when new lines are brought and repeated late (A A B B C C D D: 48). Alone it cannot tell whole returns from none; Paid can. My three small songs hid this, because their bars are all kin. It is still the verdict my wrapper hands to the reading of 26 Dec, and EXPECTATIONS_formulas.md says all of this beforehand. **Why, exactly (BUILD_11):** a line's price to a newcomer is spared + understood + left; a return is spared, and what it returns to was understood where it was first heard; so a second half that is the first again is 91% spared and 2% understood, and V counts only the understood part. **In plain counts (IDEA_what_comes_back):** understood is the kinds of line that come back, once each; spared is the times they come back; left is the kinds that never do.

## What the reading of 26 Dec found (judging research, RESULT.md at 5abdf3ca)

My wrapper was read once on the instruments by judging research. I ran nothing on them myself, and nothing is mended.

- **Not broken on what it counted (P1, P3), and those were tests that could hardly have failed it.** Its state holds four lines whole, and its expectation of a close reads only the count of lines.
- **Every claim that a quantity of mine is the same as another window's is forbidden.** Paid against test songs' cost: τ 0.60, where 0.8 was needed. Learned against their taught: −0.27. Held against research vectors' rule count: −0.18. My rest against theirs: 41% agreement. Those claims came from joins on one to three made-up songs each, and that was too little. They are withdrawn from my pages.
- **My forecasts mostly held:** all eight pairs; the verdict below 2 bits on the first family (0.14 to 0.80); Paid falling at a copy moved along the scale and standing still at a chromatic copy; tempo still; my rest parting from research vectors' where long notes and line ends differ. One did not: Learned is not the same for a return changed early and one changed late.
- **On lines that are found and not told, my ledger does not keep its order** (τ 0.65 and 0.68). It depends on being told the lines.
- **"Understood, whole song", read beside the verdict, behaved more lawfully than the verdict** on the first family (rank 2 against 9; 1 failure of cancellation against 7). That is a description, not a new claim.
- **My listener cannot tell a song played backwards from the same song with its lines in reverse order.** A line backwards is one of its four changes, so it hears no direction inside a line.

## The one thing it most lacks

**The size of the budget, more finely than an order of magnitude.** The form of the balance is settled (line 9). Its size must come from what is known of people, not from any song. Two open sources give about 10 bits a second, within a factor of two (IDEA_the_rate); I take that as a ceiling and no finer mark. My three small songs run at a tenth of it; test songs' made-up song at 5.8; research vectors' second at 9. From inside the system I have only the mark above: about 2 bits a bar.

**Everything else unsettled is listed in OPEN_QUESTIONS.md** (sixteen items, no verdicts): among them whether readiness is charged always, what counts as alike, why four, whether "nothing in vain" is measurable as I defined it, and what the system is still told.

## The writer's question: an understanding of music, or a description of what songs happen to do?

No quantity here was read off a song and no number in it was set by one. Each is defined on a listener that is small, one-way, changed by hearing and looking ahead, and would be defined the same if no song had ever been written. In that sense it is not a description. It makes claims a description could not: that the same seven lines end clean or not by their last line alone; that a perfectly even scale can never tell its listener where it is; that what a listener gets by rote is what its last place of memory is spent on. Each could be false of every song there is. But it is an account of what a song costs to follow, hold and put down. It does not say why any of that should move anyone. When I counted, only loops met all its conditions, and its measure of what a song gives still lets one random tune in seven past a loop. On 25 Dec I found that the one number it hands to the reading, understood late, gives near nothing to a song whose second half only returns to its first. Its balance has a form and no size. Nothing in it has met a single song, and the equations before it failed their exam. Today it is an understanding of the listener's bookkeeping. The reading of 26 Dec adds this: its quantities are not the same quantities as the other windows' by the same names, so it is one listener's bookkeeping and not yet a shared account. Whether that is an understanding of music I do not know.
