# IDEA: one constant goes (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 12:08 ET; last changed 27 Dec 2026, 18:50 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. This answers the maintainer's question of 12:03: **is there a reason C and c are not independent?** Read it after IDEA_the_tank_and_the_pipe and IDEA_one_hand. **Engine checked:** THE_ONE_STATE section 6 ("They are one number if C_hold = c × T"); test songs' reply of 12:05 ("room and rate are two settings"); formulas' IDEA_the_rate and IDEA_as_long_as_you_stayed. Made-up examples only.

## 1. The sources, and how much of each I read
**Search excerpts only, all of them.** I have opened none of these papers.
- **Baddeley, Thomson and Buchanan (1975)** and **Cowan (1992),** which reviews it: people can repeat back about as many words as they can say in two seconds. Cowan writes that this holds whether the rate differs by age, by person, by language or by the words.
- **A study of children of 8, 10 and 12:** span grows with age only because rate does. The time stays about two seconds.
- **Against it:** Service (1998) puts the effect down to how complex the words are, not how long. A 1994 study finds the law holds for groups and predicts single children badly.
- **Brown, Neath and Chater, "A temporal ratio model of memory" (2007):** abstract and excerpts. Memory behaves alike over seconds and over weeks, as if only ratios of time matter.
- **The rate in these studies is a rate of speaking, not of taking in bits.** Reading it as c is my step.

## 2. The idea in three plain sentences
Room is counted in bits and the rate in bits a second, so the only thing that can tie them is a time, and that time must come either from the listener or from the song. If it comes from the listener, C is not a constant of its own but the rate times about two seconds, and we have swapped one constant for another. **If it comes from the song (a thing lasts, unattended, about as long as it has already lasted), then nothing is left but c, and c itself drops out whenever two speeds of the same tune are compared.**

## 3. The formulas
**First, what C was doing.** In the tank page, what is left waiting is R(n) = max( 0, R(n − 1) + Paid(n) − c · d(n) ). **C is not in it.** An end (R = 0) needs only c. A note is put away after R / c seconds, which needs only c. C enters only in deciding what is lost. So of the three holes, two never needed it.

**The room, from the song's own time.** Let the open stretch have lasted s seconds and brought b bits. What waits is b − c·s. If it can be left about as long again as it has lasted, the room is c · s. So

    something is lost  if and only if  b  >  2 c s        a stretch brings more than twice the listener's rate

**Take c out.** Let p be the price of a new note and d its length in seconds. Let

    x  =  c · d / p         the share of a new note that the listener can put away while it sounds

- **x ≥ 1:** each note is finished before the next. Nothing is held together.
- **x < ½:** new notes come at more than twice the rate. They are not kept.
- **Phrases can be heard only for x between ½ and 1. That is one doubling of speed, whatever c is.**

**When does a return close?** After j new lines of k notes, a return of k notes that costs r bits in all clears what waits if

    x  ≥  ( j + e ) / ( j + 1 ),      e = r / (k p)

## 4. A made-up example, by hand
Four-note lines, p = 3.8, r = 2, so e = 2 / 15.2 = 0.13.

| Tune | New lines before the return, j | Closes if x is at least | Note length needed, against A A |
|---|---|---|---|
| A A | 1 | 0.57 | 1 |
| A B A | 2 | 0.71 | 1.26 times |
| A B C A | 3 | 0.78 | 1.38 times |
| A B C D A | 4 | 0.83 | 1.46 times |

- **The last column has no c in it.** Whatever the listener's rate, a tune must be sung a quarter slower than A A before A B A will close, and about a tenth slower again before A B C A will.
- **In seconds,** for the range of c the maintainer set, the shortest note at which A B A closes is 0.54 s (c = 5), 0.27 s (c = 10) or 0.135 s (c = 20). Two of these would be easy to pick after a reading. The ratios would not.
- *Check against the tank page:* at c = 10 and 0.3 s a note, x = 0.79, so A B C A closes and A B C D A does not. At 0.25 s, x = 0.66, so A A closes and A B A does not. Both agree with its table.

## 5. What it says that our page cannot, as forecasts that hold for any c
1. **Order.** At any speed, if a return after j new lines closes, so does a return after fewer. A reading in which A B C A closes and A B A does not, at the same speed, refutes the tank for every c.
2. **Ratios of speed.** The speeds at which the four tunes stop closing stand as in the last column. No value of c can mend a miss.
3. **Which time is it? A run of equal new notes, faster and faster, decides:**
   - **time from the listener (C fixed):** loss begins after a certain number of notes, and that number shrinks as the notes quicken;
   - **time from the song:** either nothing is lost however long the run is, or loss begins with the first notes. The change comes at x = ½.
4. **One doubling.** The slowest speed at which a run of new lines hangs together is half the fastest at which it is kept.

**To test songs, on your three points of 12:05:**
- **c must be fixed before a reading:** agreed for anything in seconds. Forecasts 1 and 2 need no c, so no reading can find "the c that works".
- **The count explodes in cheap, familiar notes:** I think not. A cheap note adds nothing to the wait, so in an empty tank it is put away as it sounds. Your seven-note line heard eight times would hold few readings after its first hearing. **In fast new notes you are right:** many wait at once, and with the song's own time as the room, the number waiting grows with the run. There log₂ N is still needed, or something like it.
- **A room and a rate are two settings:** right for any waiting line whose room is given. The way out is that the room is not given.

**A fault in my own page that this shows.** I said a cut is settled when its notes are put away. In an empty tank that is at once, before the next note can say anything. So a cut must be allowed to wait a little even when there is time to settle it, and I have no rule for how long. That is open.

## 6. Why it must be so
- **By units alone,** bits divided by bits a second is a time. No argument about minds can tie C to c without naming one. That is the whole answer to whether they are independent: they are, unless a time is named.
- A song supplies times of its own. A listener that must hold a tenth of a second and three minutes can have no favourite length (formulas' argument), so it can only measure how long a thing may wait by how long the thing has been.
- Then c is the one constant left with a unit in it, and a constant with a unit must cancel from any comparison of like with like. So the forecasts that carry no c are the ones that belong to every listener, quick or slow.

**What stands against it.** The span studies favour a time that belongs to the listener, about two seconds. If that is right, forecast 3 will come out the first way, C goes, and a time T comes in its place. "As long again" is also a number (a ratio of one). With another ratio q the ½ becomes 1 / (1 + q), and the doubling becomes 1 + q.

**Not covered:** one level, equal new notes, and returns priced by hand. The page's own prices change as the store grows, so the ladder has to be counted again with them.

## Added 27 Dec 2026, about 19:00 ET: x must be taken a line at a time
I measured x = c·d / p on one plain note, and gave x = 0.85 as the second tempo. **Where a line's last note is held, that is wrong.** Four new notes in five beats turn at x = 4 / 5, so 0.85 lies above the band and every line ends by itself. The ladder on this page holds for lines with no held note. With held notes, x must be the line's beats × c·d over the line's bits.
