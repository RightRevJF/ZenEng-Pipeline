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

## 5. What it would have the engine do when it writes

- **Read every draft beside its own shuffles.** A draft whose order is worth little is spending the listener's attention on contents it has not arranged.
- **Read it at every size.** Where the order of the lines, or of the sections, is worth nothing or less, those units could be moved about with no loss: the song has no plan at that size.
- **Spend order on purpose.** A departure should cost order worth and return late teaching. Read both before and after the change, and keep the change only if it buys more of the second than it costs of the first.

## 6. What this changes on ONE_PAGE

- The table gains order worth.
- "The one thing it most lacks" changes again, and narrows: no longer a measure, but **a rule for the balance between its two measures of what a song gives.**
