# BUILD 4: what the order is worth (formulas window, 24 Dec 2026, evening)

Rule 17, deepening Job B. ONE_PAGE named as the system's greatest lack "a measure of what a song gives that a random order cannot score well on." This page gives one. Paper only, made-up tunes only; counts by `order_worth_check.py` beside this page. Nothing is tested against music.

## 1. The measure

Take the tune's own bars and put them in random order. Read each such shuffle with the same plain listener.

    order worth      W  =  (the mean Paid of the tune's own bars in random order)  −  (the Paid of the tune as written)        bits

The same can be asked at each size: shuffle the lines (2 bars) and keep each line whole, or the quarters (4 bars). That gives W for bars, W for lines, W for quarters.

**Three exact properties, none of them needing a song.**
1. **A loop scores zero.** Every shuffle of a loop is the same loop.
2. **A random order scores zero on the average.** A tune in random order is one of its own shuffles, so over all orders of the same bars the mean of W is exactly nothing. No tuning can change that; it is how W is made.
3. **It asks nothing new of the listener.** No constant is added. What is new is only that the tune is read beside itself in disorder.

W is how many bits the order alone saves the listener: what the tune gives that its own contents, in any order, would not.

## 2. Worked on the first song

The song as written costs 31.28 bits (BUILD_the_ledger). One shuffle of its sixteen bars, read by hand the same way:

    as written:   G T G T B R G T B R B R G T G G          Paid 31.28
    one shuffle:  G B G G G R T B T R G T G T R B          Paid 46.75

| Bar of the shuffle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Paid | 8.00 | 2.32 | 2.32 | 3.00 | 2.32 | 3.58 | 2.32 | 2.00 | 2.32 | 1.42 | 3.58 | 3.58 | 2.32 | 3.32 | 2.32 | 2.00 |

- **Bar 4** (G after G B G): the one 2-bar unit held, G B, says B. G comes: (1/2)/4 = 1/8, 3 bits.
- **Bar 6** (R after G): the two 2-bar units held say B and G; the one 4-bar unit says B. Three votes, none for R: (1/4)/3 = 1/12, 3.58 bits.
- In the shuffle no bar after the first costs less than 1.42 bits. In the song as written, five bars cost under half a bit.

Over 200 shuffles the mean is 44.8 bits. **The order of the first song's bars is worth 13.5 bits** (standard error 0.1).

## 3. The tunes side by side

| Tune | Paid | Order worth of its bars | of its lines | of its quarters | Understood in the second half (its own shuffles' mean) |
|---|---|---|---|---|---|
| a loop | 22.39 | 0 | 0 | 0 | 1.41 (1.41) |
| 60 tunes in random order | | −0.4 on the average; from −3.2 to +4.2 | | | |
| perfectly nested (G G G G T T T T B B B B R R R R) | 22.39 | **+21.5** | +6.3 | **0** | 1.41 (1.73) |
| first song | 31.28 | **+13.5** | +1.9 | +1.3 | 0.26 (1.50) |
| first song ending on line C | 26.11 | **+17.9** | +0.7 | +2.0 | 1.70 (1.80) |
| second song | 35.49 | **+9.2** | −1.0 | −0.5 | **2.95** (1.59) |

Standard errors are 0.1 to 0.2 bits. Among random tunes the spread from tune to tune is 1.7 bits. (Those sixty all begin on G, which their shuffles need not; the exact zero of property 2 is for orders with nothing fixed, and −0.4 is within two standard errors of it.)

Plainly:
- **It does what was asked.** The designed tunes stand 5 to 12 spreads above tunes in random order, and a loop stands at nothing.
- **It tells a loop from a tune that only costs the same as a loop.** The perfectly nested tune and the loop are one tune to the listener's purse (BUILD_2, fact 1). Their order worth is 21.5 against 0.
- **It has a size.** The nested tune's order is worth nothing at the size of its quarters: there it is a loop. The first song's order is worth something at every size.
- **The second song's lines are in no better order than chance** (−1.0, −0.5). I chose it for what it teaches late, and the price shows here: its departure spends order to buy news.
- **The last column is the other side.** Against its own shuffles, the second song understands more in its second half than chance would (2.95 against 1.59), and the first song less (0.26 against 1.50).

## 4. What this makes of the system: two distances

A tune can now be placed by two readings, both in bits, both from the notes alone.

- **How far it stands from its own disorder:** order worth. Zero for a random order.
- **How far it stands from its own loop:** what it is still teaching late (understood in the second half, BUILD_2 fact 5). Least for a loop and for anything perfectly nested.

**They pull against each other.** Order worth is greatest when the tune is perfectly lawful, and then it teaches nothing late. Late teaching is bought by breaking the law, and that costs order. Of the tunes above, the nested one has all of the first and none of the second; the second song has traded 4 bits of the first for the most of the second.

**The system has no rule yet for the balance between them.** It can now say of any tune how much of each it has. It cannot say how much of each is right.

## 4a. A candidate for the balance, from the maintainer's page (to join, not to judge)

The maintainer's ONE_PAGE, line 4, has a derived figure: a listener that bets on each next event learns fastest when it wins about 84 times in 100. That is a rule for exactly this balance, and it is theirs, not mine. Read on the plain listener, a win is a bar that was its best guess (bar 1 is no bet):

| Tune | Win rate, first hearing | its first half | its second half | Second hearing |
|---|---|---|---|---|
| a loop, and the perfectly nested tune | 0.79 | 0.66 | 0.90 | 0.95 |
| first song | 0.62 | 0.51 | 0.71 | 0.82 |
| first song ending on line C | 0.69 | 0.51 | 0.84 | 0.95 |
| second song | 0.49 | 0.51 | 0.47 | 0.82 |
| 300 tunes in random order | 0.23 (0.08 to 0.48) | | | |

- By their rule a loop is too easy in its second half and on any second hearing, and a random order is far too hard throughout. So the rule lies between my two distances, as a balance should.
- By their rule both my songs are too hard on a first hearing, the second song most of all, and about right on a second.
- I have not derived 0.84 in my own terms. If it can be derived from the ledger (it is a statement about how fast Learned grows against Paid), the system's greatest lack is met; that is work for after the 27th.

## 4b. A third song, chosen by both distances at once

Of the 2,604 tunes already counted with understood and rote (BUILD_2, fact 5), 552 have no crossing and understand at least 1.8 bits in their second half. Reading order worth for the 220 that understand most late, and keeping those that no other beats on both readings, four are left; of the two that stop on their taught rest, the one with more order worth is:

    lines:   A  A  C  A  |  C  E  A  F          A = G T,   C = B R,   E = G R,   F = B T
    bars:    G T G T B R G T | B R G R G T B T

Its second half is the first half backwards, bar by bar, with two bars changed (bar 11 and bar 16).

| Bar | Heard | Who votes (size: bar × votes) | Paid | Paid again | Understood | Held | Foretold | Depth |
|---|---|---|---|---|---|---|---|---|
| 1 | G | nobody | 8.00 | 2.32 | 5.68 | 10.00 | 5.51 | 0 |
| 2 | T | nobody | 2.32 | 0.30 | 1.97 | 14.00 | 5.51 | 0 |
| 3 | G | nobody | 2.32 | 1.42 | 0.74 | 16.00 | 6.98 | 0 |
| 4 | T | 2: T×1 | 1.00 | 0.38 | 0.58 | 18.00 | 5.66 | 1 |
| 5 | B | nobody | 2.32 | 0.58 | 1.32 | 20.00 | 8.40 | 0 |
| 6 | R | 2: R×2; 4: R×1 | 0.42 | 0.26 | 0.13 | 20.00 | 6.49 | 2 |
| 7 | G | 4: B×1 | 3.00 | 0.68 | 2.19 | 22.00 | 7.91 | 1 |
| 8 | T | 2: T×3 | 0.42 | 0.50 | −0.13 | 28.00 | 6.00 | 1 |
| 9 | B | nobody | 2.32 | 1.00 | 0.00 | 30.00 | 8.91 | 0 |
| 10 | R | 2: R×4; 4: R×2; 8: R×1 | 0.19 | 0.20 | −0.03 | 30.00 | 6.78 | 3 |
| 11 | **G** | 4: B×1, G×1; 8: B×1 | 2.00 | 0.87 | 0.83 | 32.00 | 7.19 | 2 |
| 12 | R | 2: T×5; 4: T×1 | 4.81 | 1.74 | 2.64 | 46.75 | 9.68 | 2 |
| 13 | G | nobody | 2.32 | 0.58 | 0.00 | 48.75 | 9.00 | 0 |
| 14 | T | 2: T×5, R×1; 4: T×3 | 0.32 | 0.26 | 0.03 | 49.75 | 7.00 | 2 |
| 15 | B | 4: B×2, G×1 | 1.00 | 0.51 | 0.32 | 51.75 | 5.68 | 1 |
| 16 | **T** | 2: R×6, T×1; 4: R×1, T×1 | 2.32 | 1.52 | 0.51 | 54.34 | 0.00 | 2 |

("Paid again" is the full second hearing. "Understood" is Paid less the second hearing of a listener that kept only what had foretold rightly.)

**Two rows by hand.**
- **Bar 12.** One bar into a 2-bar unit, having heard G. All five 2-bar units held (G T three times, B R twice) say T. Three bars into a 4-bar unit, having heard B R G: B R G T says T. Six votes for T; R comes: (1/7)/4 = 1/28, 4.81 bits.
- **Bar 16.** After B: six 2-bar units say R, and the new one from bars 11 and 12 (G R, which backwards is B T) says T. After G T B: one 4-bar unit says R, and the one that holds the departure says T. Two votes of nine for T: 2/10, 2.32 bits. **The last bar is foretold only by the song's own departure.**

**The three songs.**

| | First: A A C A C C A [G G] | Second: A A C A A D C A | Third: A A C A C E A F |
|---|---|---|---|
| Paid | 31.28 | 35.49 | 35.08 |
| Learned = understood + rote | 20.15 = 13.94 + 6.20 | 22.28 = 15.75 + 6.53 | 21.94 = **16.80** + 5.14 |
| **Understood in the second half** | 0.26 | 2.95 | **4.31** |
| **Order worth: bars; lines; quarters** | **+13.5**; +1.9; +1.3 | +9.2; −1.0; −0.5 | +9.3; +1.0; −1.0 |
| Last step; residue | +19.34; 28.34 | +2.58; 13.17 | +2.58; 13.17 |
| Crossings | 1 | 0 | 0 |
| In vain (share) | 0.67 | 0.77 | 0.78 |
| The rest; how clearly; stops on it | 2; 0.33; no | 2; 1.02; yes | 2; 0.64; yes |
| Depth (what the four changes spare) | 25.5 | 19.3 | 24.7 |
| Best guess right: first hearing; second | 0.62; 0.82 | 0.49; 0.82 | 0.47; 0.76 |
| Backwards, Paid | 34.98 (dearer) | 32.94 (cheaper) | 35.93 (dearer) |

- **The third song gives half as much again late as the second for the same order worth,** with less rote, and its lines are in better order than chance where the second's were worse.
- **It was found, not composed.** The two readings picked it out of tunes already counted, and its two departures are not ones I would have chosen.
- **It is still dear to follow on a first hearing** (best guess right 0.47), and still holds much in vain (0.78). On those two readings the first song remains the best of the three.
- **No one of the three is best on everything, and the system does not yet say which reading should yield.**

## 4c. One aim under one budget (the balance, as far as the ledger gives it)

Section 4 left two measures pulling against each other and no rule between them. Line 1 of the system supplies one: **the listener is small.** A small listener can pay only so many bits a second. Under that one limit the two measures stop being rivals:

    the aim       make what is understood in the second half as large as possible
    the budget    Paid over the song  ≤  (the listener's rate) × (the song's seconds),   with no crossing
    order worth   is then not a second aim.  It is how a tune with much in it comes inside the budget at all.

Counted on the 2,604 made-up tunes that have been read for understood and rote (`budget_frontier_check.py`):

| Budget (bits for the 32 seconds) | 28 | 30 | 32 | 34 | 36 | 38 | 42 | 48 |
|---|---|---|---|---|---|---|---|---|
| Random orders within it, of 1,500 | 0 | 0 | 0 | 1 | 5 | 16 | 213 | 1,488 |
| Planned departures within it, of 1,104 | 8 | 24 | 72 | 132 | 272 | 528 | all | all |
| Most understood in the second half, no crossing | 0.56 | 1.58 | 1.58 | 3.07 | 4.31 | 5.90 | 6.15 | 6.15 |
| …that tune's own Paid | 27.8 | 28.2 | 28.2 | 33.3 | 35.1 | 36.3 | 41.9 | 41.9 |
| …its understood; rote | 14.2; 4.5 | 15.2; 4.3 | 15.2; 4.3 | 16.2; 5.2 | **16.8; 5.1** | 14.2; 9.1 | 13.9; 11.9 | 13.9; 11.9 |
| …its order worth; best guess right | +14.8; 0.65 | +16.3; 0.60 | | +11.3; 0.53 | +9.4; 0.47 | +8.5; 0.48 | +2.5; 0.33 | |

- **A budget alone keeps disorder out.** Random orders cost a median 45 bits; at a budget of 36 only 5 in 1,500 come inside it. No separate rule against randomness is needed.
- **Inside the budget, the aim alone keeps the loop out:** a loop understands 1.41 bits late and is beaten at every budget from 30 up.
- **Spending buys late understanding at about half a bit for each bit, and then stops.** From the tune that costs 28.2 to the one that costs 36.3, eight bits more buy 4.3 bits understood late. The next ten bits of budget buy a quarter of a bit.
- **Past about 35 bits the extra is rote.** Total understood is greatest for the tune that costs 35.1 (16.8) and falls after it (14.2, 13.9), while rote doubles (5.1, 9.1, 11.9). So on these tunes the ledger itself marks a place to stop: **where the next bit paid is no longer understood.** That is about 1.1 bits a second for this listener.
- **The third song of section 4b sits on that mark** (Paid 35.08, understood 16.80).

**What this does and does not give.** It gives the form of the balance: one aim, one budget, and order worth as the means. It gives a mark for the budget on these tunes. It does not give the budget of a real listener, which is a constant of the listener, in bits a second, and has to come from what is known of hearing and not from any song. 

**Does the mark belong to the listener's room? Counted, 25 Dec (`room_check.py`): no.** The same 2,604 tunes read by listeners with room for 2, 3, 4 and 6 kinds at each size:

| Room (kinds at each size) | 2 | 3 | 4 | 6 |
|---|---|---|---|---|
| Random orders: understood (mean) | 8.1 | 10.1 | 12.3 | 12.3 |
| Random orders: rote (mean) | 0.5 | 1.8 | **14.1** | 14.1 |
| The tune that understands most within a budget of 38, no crossing: its Paid; its understood | 28.2; 15.2 | 35.1; 16.8 | 35.1; 16.8 | 35.1; 16.8 |

- **The mark does not move** between rooms of 3, 4 and 6. So it is not the room that sets it. It belongs to these tunes: sixteen bars of one figure, where a departure made late has no bars left in which to be used again. It should be read as about 2.2 bits a bar for tunes of this length and make, and not as a rate of hearing.
- **What the room does set is rote.** A listener with room for three kinds learns almost nothing by rote from a random order (1.8 bits against 14.1) and still understands four fifths as much (10.1 against 12.3). Rote is what the fourth place is spent on. In a tune of sixteen bars a room larger than four is never filled.
- So the size of a real listener's budget is still lacking, and this count closes one way of getting it from inside the system.

**Does the mark go with the tune's length? Counted on tunes of 32 bars, 25 Dec (`long_tunes_check.py`).** 500 random orders, and 904 tunes made of the third song, then a change of it, with one or two bars of the second half replaced; sizes now run to 32 bars.

| | 16 bars | 32 bars |
|---|---|---|
| Random orders: Paid (median) | 45 (2.8 a bar) | 83.5 (2.6 a bar) |
| Random orders: understood; rote (median) | 11.7; 14.8 | 12.5; **−0.5** |
| Built tunes: Paid | 28 to 42 | 47 to 72 |
| Where understood stops rising: Paid; understood | 35.1 (2.2 a bar); 16.8 | 64.2 (2.0 a bar); 28.9 |
| Random orders inside that Paid | 5 in 1,500 | **none in 500** |
| Tunes with no crossing | many of the built ones | **none of the 904 built ones**; 6 of the 500 random |

- **The mark goes with length: about 2 bits a bar at both lengths.** So for these tunes it is a rate, in bits a bar, and the budget's form holds at twice the length.
- **A random order does not grow more understood by being longer** (12.5 against 11.7), and at 32 bars it can no longer be got by rote at all: the room overflows. The built tunes understand twice as much as a random order for three quarters of the price.
- **"No crossing" does not survive length.** Every built tune of 32 bars crosses itself one to five times. A tune with form at many sizes has sizes that disagree somewhere. So the budget's last clause has to be read as *few crossings, each one meant*, and the count of them per bar is a reading and not a bar to entry. ONE_PAGE is changed to say so.

## 4d. The price of a crossing, and of being misled (25 Dec)

Section 4c found that "no crossing" cannot be a condition: every built tune of 32 bars has some. So a crossing needs a price on the ledger in place of a ban. It has one, and it turns out to be part of something larger.

    misled at a bar   =  what was paid for the bar  −  what it would have cost had every wrong vote been withheld      bits
    Misled            =  the sum over the tune.       Paid  =  (Paid with no wrong vote cast)  +  Misled

**By hand, on the first song.**
- **Bar 7.** One vote, for B; G came. Paid log₂ 8 = 3.00. Had that vote been withheld, nobody votes: log₂ 5 = 2.32. **Misled 0.68.**
- **Bar 11.** B two votes, G one; B came. Paid log₂(4/2) = 1.00. With the wrong vote withheld, B has two of two: log₂(3/2) = 0.58. **Misled 0.42.**
- **Bar 15, the crossing.** G two, B two; G came. Paid log₂(5/2) = 1.32; withheld, 0.58. **Misled 0.74.**
- **Bar 16.** Nine votes, all for T; G came. Paid 5.32; withheld, 2.32. **Misled 3.00.**
- The song: **4.83 bits misled of 31.28 paid,** and its one crossing accounts for 0.74 of them.

| Tune | Paid | Misled | of which at crossings | Understood in the second half |
|---|---|---|---|---|
| a loop; the perfectly nested tune | 22.39 | **0** | 0 | 1.41 |
| first song | 31.28 | 4.83 | 0.74 (1 crossing) | 0.26 |
| second song | 35.49 | 5.53 | 0 | 2.95 |
| third song | 35.08 | 6.47 | 0 | 4.31 |
| 300 random orders, 16 bars (mean) | 44.7 | 9.4 | | |
| 200 built tunes of 32 bars (mean) | 59.6 | 17.4 | 4.1 (3.5 crossings) | |

- **A crossing costs about a bit.** It is a small part of being misled: in the 32-bar tunes, 4.1 bits of 17.4.
- **Misled is what a tune's departures cost on the spot.** A tune that never wrong-foots its listener pays none and teaches nothing late. The three songs, in order, were misled more and understood more late: 4.83 for 0.26, 5.53 for 2.95, 6.47 for 4.31.
- **So a departure can be read both ways at once:** what it cost when it came (misled), and what came back before the end (understood late). The first song's dearest wrong-footing is its last bar, 3 bits, with no bars left for anything to come back.
- **For the engine:** a departure in the last bar is the dearest kind and the least repaid. Wrong-foot the listener while there is still time to use what it learns.

## 5. What it would have the engine do when it writes

- **Read every draft beside its own shuffles.** A draft whose order is worth little is spending the listener's attention on contents it has not arranged.
- **Read it at every size.** Where the order of the lines, or of the sections, is worth nothing or less, those units could be moved about with no loss: the song has no plan at that size.
- **Spend order on purpose.** A departure should cost order worth and return late teaching. Read both before and after the change, and keep the change only if it buys more of the second than it costs of the first.

## 6. What this changes on ONE_PAGE

- The table gains order worth.
- "The one thing it most lacks" changes again, and narrows: no longer a measure, but **a rule for the balance between its two measures of what a song gives.**
- Section 4c narrows it once more: the balance has a form (one aim under one budget), and what is lacking is **the size of the budget: the listener's rate, in bits a second.**
