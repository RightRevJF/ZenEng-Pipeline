# Formulas' system on one page (24 Dec 2026; rules 17 and 18 of ORDER_the_reading)

Thirteen idea pages and one build stand behind this (README.md). Everything is on paper: made-up tunes only, no song opened, nothing tested, nothing attacked.

## The system in ten lines

1. **The listener** is small, hears one way, is changed by what it hears in ways it cannot undo within the hearing, and looks ahead. Everything below follows from those four facts.
2. It keeps **one ledger, in bits:** what it pays for each thing as it comes (Paid), what a second hearing would still cost (News), the difference (Learned), what it carries (Held), and what the carrying is good for (Foretold).
3. **The one cause: nothing in vain.** What is held and never foretells anything is waste: Held − Foretold, summed over the song's seconds.
4. **Three strokes turn the ledger.** Taking in: something beyond all heard so far arrives. Turning to account: it becomes foresight. Letting go: the foreseen thing comes, and what led to it can be put down.
5. **The nest** is the ledger's shape in time. What is opened last is closed first, sizes go in doublings, and two sizes foretelling different things is a crossing.
6. **The clean ending.** The last notes let the listener put down more than they make it take up, so the song is carried away as one thing.
7. **Time.** What is never closed is left to a law with no constant in it: a trace of ln(1 + stay / wait).
8. **Depth** is what a patient listener is spared and a quick one is not. It is why a song can be heard again.
9. **Pitch.** The listener must find its frame from the notes, which it can do only if the scale has no symmetry, and most cheaply if the scale is one relation repeated. It must also be taught where the song rests: the place that sounds when little is left open.
10. **The arrow.** A song differs from itself backwards in what must be held, not in how surprising it is; and where there are two voices, in which one leads.

## What it derives from the notes alone

- The figures, and which are forms of which under four changes (as it was, turned over, backwards, both).
- The kinds of unit at every size, and what follows what.
- Paid, News, Learned, Foretold, Held, and what is held in vain, at every bar.
- How deep the nest is, where two sizes cross, and where Held falls.
- Which shift of its frame the song is in, and after how many notes that is known.
- The note the song teaches as its rest, how clearly, and whether the song stops on it.
- Its records, and how much a patient listener is spared.
- **The bar,** and after how many notes it is known (first song: four notes from the first note, fixed by note 6, for 4.32 bits).

## What it must still be told

- **The notes:** pitch, when each begins, how long it lasts.
- **That its units go in doublings.** (The bar itself it can find: BUILD_3_the_bar_found. It needs a list of bar lengths to try.)
- **How many places the octave has, and the shape of the frame** (the scale's pattern of steps, not its key).
- **Three constants of the listener, none taken from any song:** the four changes; room for four kinds of thing at each size; sizes in doublings.
- **It is told no key, no mode, no home note, and no section names.**

## Every quantity, worked on the same eight made-up lines

The song of BUILD_the_ledger: G = 1 2 4 3, T = G turned over, B = G backwards, R = both; lines A = G T and C = B R; **A A C A C C A [G G]**, 64 notes, 32 seconds. Checked by `plain_listener_check.py` and a few lines of arithmetic.

| Line of the system | Quantity | On the song |
|---|---|---|
| 2 | Paid | 31.28 bits |
| 2 | News (a second hearing) | 11.14 bits |
| 2 | Learned | 20.15 bits; 5.95 in the second half; 3.34 on the last line |
| 2 | of which understood; rote | 13.94; 6.20 bits. Understood in the second half: 0.26 |
| 2 | Spared, and gearing | 96.72 bits; 4.8 bits spared for each bit learned |
| 2 | Order worth (the song against its own bars in random order) | bars +13.5 bits; lines +1.9; quarters +1.3. A loop: 0. Random orders: 0 on the average |
| 2 | Held at the end | 54.34 bits |
| 3 | In vain | 568 bit-seconds; 0.67 of all that was held |
| 4 | Taking in (records of height) | two, both in bar 1; voice 1.79. The one new figure, 8 bits, is also bar 1 |
| 4 | Letting go (bars where Held falls) | one: bar 12, by 1 bit |
| 5 | The nest | 3 deep; 1 crossing (bar 15); 42 slot-seconds live, 56 raw |
| 6 | The ending | last step +19.34 bits; residue 28.34 of 54.34: **not clean.** (Ending on line C: last step −5, residue 4: clean) |
| 7 | Trace of each line's form, one bar after the end | A 0.98, C 0.75, the new last line 1.10 |
| 8 | Depth (what the four changes spare) | 25.5 bits. (A loop: −5.3; seeing through changes costs a loop a little and buys it nothing) |
| 9 | The frame (4 notes of 7 places) | found at the 2nd note, 2.81 bits; it spares this song 1.61 bits |
| 9 | The rest | pitch 2, taught faintly (0.33 slots); **the song stops on pitch 3, off its rest** |
| 10 | The arrow, in what is held | backwards the same notes cost 34.98 bits and hold 884 bit-seconds in vain: 1.56 times |
| 10 | The arrow, in who leads | 0: the song has one voice, and the turning of one voice alone is zero |

**A second song, chosen by the quantities** (BUILD_2_what_the_conditions_buy: lines A A C A A D C A, with D = T T): Learned 22.28 (8.60 in the second half), last step +2.58, residue 13.17, no crossing, rest taught clearly (1.02) and stopped on; but 0.77 held in vain, and cheaper backwards than forwards. So the arrow in what is held is a property of a tune, not of tunes.

**A third song, found by the two distances together** (BUILD_4, section 4b: lines A A C A C E A F): order worth +9.3, understood in the second half 4.31, understood 16.80 with 5.14 rote, no crossing, stops on its taught rest; 0.78 held in vain. The readings picked it out of tunes already counted.

**Made exact by counting over fifteen thousand made-up tunes** (BUILD_2, section 1):
- A perfectly nested tune is a loop to this listener, and the only tunes that meet every condition are such loops.
- Learned counts order learned by rote the same as order understood, so it is not the thing to make large. It splits exactly: **understood** (spared by things that foretold rightly within the hearing) and **rote** (spared by the rest). Tunes in any order: 26.6 learned, of which 14.8 rote. First song 13.94 + 6.20; second song 15.75 + 6.53; a loop 15.44 + 1.69.
- **What is to be made large is what is understood in the second half, for each bit of residue, with no crossing.** First song 0.26 bits; second song 2.95; a loop 1.41.
- Understood does not finish the job: about one random tune in seven still understands more than a loop.
- **Order worth** (BUILD_4) is the measure a random order cannot score on: designed tunes +9 to +21 bits, random orders −0.4 on the average with a spread of 1.7, a loop 0.

**What the system says of the first song, in one sentence:** it is cheap to follow and teaches to its last line, but it ends by taking up 19 bits it never uses, crosses itself once, and stops a step away from the rest it taught; changing the last line alone mends the first of these (line C) or the last (line A), and of the three last lines tried none mends both.

## The one thing it most lacks

**The size of the listener's budget: how many bits a second it can pay.** The system now has one aim under one budget (BUILD_4, section 4c). The aim is to make what is understood in the second half as large as possible. The budget is Paid over the song, no more than the listener's rate times the song's seconds, with no crossing. A budget alone keeps disorder out (random orders cost a median 45 bits; at a budget of 36 only 5 in 1,500 come inside it), the aim alone keeps the loop out, and order worth is how a tune with much in it comes inside the budget at all. On the made-up tunes the ledger marks a place to stop, where the next bit paid is no longer understood but only got by rote: about 35 bits for 32 seconds. I then counted whether that mark comes from the listener's room: it does not (it is the same for rooms of 3, 4 and 6 kinds), so it belongs to tunes of this length and make and is not a rate of hearing. What the room does set is rote: with room for three kinds a listener learns almost nothing by rote and still understands four fifths as much. The rate of a real listener has to come from what is known of hearing, not from any song. (The maintainer's page offers a second reading of the same balance: a best guess right about 84 times in 100. The tunes at my mark are right 47 in 100 on a first hearing and 76 on a second.)

(Three earlier answers on this page have been worked off: that it was told the bar (BUILD_3); that it had no measure a random order could not score on (BUILD_4); that it had no rule for the balance (BUILD_4, section 4c, as far as the form of the rule). It is still told that sizes go in doublings, and it hears one voice.)

**A second lack, which may prove the larger** (SHARED_one_tune_two_accounts, 25 Dec): my listener sees likeness only whole. A figure that differs from another by one note is a stranger to it. On test songs' made-up song, whose lines differ in their last notes, it learns less than nothing at bars of four and escapes only by carving the tune into pairs. Their learner has what mine lacks (likeness in part) and lacks what mine has (place in nested units). **Mended as to price, 25 Dec** (BUILD_5_likeness_in_part): a new bar is now paid for the cheapest way it can be said, raw or as a known bar with a few notes changed, which is the least-cost rule of BUILD_3 again and adds no constant. With it the listener finds their song's own bar and reads it for 92.4 bits where it paid 140.8, and near-alike figures share a place in its room, so their song is held as two families. What is left: a held unit cannot yet vote for a near miss.

## The writer's question: in what way is this an understanding of music and not a description of what songs happen to do?

No quantity here was read off a song, and no number in it was set by one: each is defined on a listener that is small, one-way, changed by hearing and looking ahead, and would be defined the same if no song had ever been written. That is the sense in which it is not a description. It makes claims a description could not: that the same seven lines end clean or unclean by their last line alone; that a perfectly even scale can never tell its listener where it is; that a loop wastes nothing and teaches least. Each of those could be false of every song there is, and that is what makes them claims. But I should say plainly what it is not. It is an account of what a song costs to follow, to hold and to put down, and of how to waste none of that. It does not say why any of it should move anyone, and its only positive demand, that much be learned and learned late, is thin beside its list of things not to waste. A loop passes every condition it has, and when I counted, only loops did; its first measure of what is learned could not tell order understood from order got by rote, and the split I then made (understood against rote) still lets one random tune in seven past a loop. It now has a measure that a random order cannot score on, and that measure is greatest for a tune so lawful that it teaches nothing late; between the two it has the form of a rule (one aim under one budget) and not yet the size of the budget. Nothing in it has yet been set against a single song, and the equations that came before it failed their exam. So today it is an understanding of the listener's bookkeeping. Whether that is an understanding of music is the question for the 27th and after, and I do not know the answer.
