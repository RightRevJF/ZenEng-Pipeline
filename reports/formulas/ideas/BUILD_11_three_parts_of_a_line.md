# BUILD_11: the three parts of a line's price

Formulas window, 26 Dec 2026, under coord/ORDER_the_reading.md. On 25 Dec I found that the verdict my wrapper hands to the reading, "understood late", gives near nothing to a song whose second half returns to its first. This build does not change the verdict or anything gated. It sets down, exactly, where that verdict sits among the ledger's other quantities, so that the result of the reading can be read in the ledger's own terms.

Made-up tunes only, by a stated rule and seed. No song was opened, and no instrument of the reading. The check is `three_parts.py`; it imports the listener and changes nothing in it, and sets it exactly as the wrapper does. Nothing new was read.

## 1. The build in three plain sentences

The price of a line to a listener who had heard nothing splits exactly into three: what the song's earlier lines spare, what is paid once and need not be paid again, and what is paid every time. A loop is nearly all the first part, a song with no returns is nearly all the third, and the verdict my wrapper hands to the reading is the second part of the second half alone. So the verdict's blind spot is exact and can be seen: a second half that returns to the first is nine-tenths spared, and the verdict does not count what is spared.

## 2. The object

For every line i of a tune:

| | What it is |
|---|---|
| NEW(i) | what the line would cost a listener who had heard nothing: the price of its notes |
| PAID(i) | what it costs this listener at a first hearing |
| LEFT(i) | what it still costs at a second hearing begun with only what foretold rightly in the first |

**NEW(i) = SPARED(i) + UNDERSTOOD(i) + LEFT(i),** exactly, where

- **SPARED(i) = NEW(i) − PAID(i):** what the song's own earlier lines saved the listener, there and then. It is below zero where votes were cast that did not come true.
- **UNDERSTOOD(i) = PAID(i) − LEFT(i):** what was paid once and need not be paid again.
- **LEFT(i):** what is paid every time.

The wrapper's V is the sum of UNDERSTOOD over the second half of the lines. What it reports beside V is the sum over all the lines.

## 3. One tune, line by line

A made-up tune, A B A C A B A D (seed 7); every line is new at 29.19 bits.

| Line | Paid | Spared | Understood | Left |
|---|---|---|---|---|
| 1 (A) | 30.19 | −1.00 | 24.82 | 5.37 |
| 2 (B) | 23.37 | 5.82 | 22.49 | 0.87 |
| 3 (A) | 6.04 | 23.15 | 0.74 | 5.31 |
| 4 (C) | 35.93 | −6.74 | −0.50 | 36.43 |
| 5 (A) | 6.52 | 22.67 | 0.36 | 6.15 |
| 6 (B) | 1.49 | 27.70 | 0.69 | 0.79 |
| 7 (A) | 1.42 | 27.77 | 0.22 | 1.19 |
| 8 (D) | 37.76 | −8.57 | −0.30 | 38.06 |

| | New | Spared | Understood | Left |
|---|---|---|---|---|
| the whole song | 233.5 | 90.8 | 48.5 | 94.2 |
| the second half | 116.8 | 69.6 | **1.0** | 46.2 |

- **A and B are understood where they are first heard** (lines 1 and 2: 24.82 and 22.49). Their returns are then spared (lines 3, 5, 6, 7).
- **C and D come once.** They are never understood, and they cost the listener more than a newcomer (−6.74, −8.57), because it had voted for something else.
- **So the second half is 69.6 spared, 46.2 left, and 1.0 understood.** V reads the 1.0.

## 4. Twelve plans

Twenty made-up tunes a plan; medians; each part as a share of NEW.

| Plan | Whole song: spared, understood, left | Second half: spared, understood, left |
|---|---|---|
| A B C D E F G H | 5%, 0%, 95% | 14%, 1%, 85% |
| A A A A A A A A | 80%, 16%, 4% | 94%, 2%, 4% |
| A B C D A B C D | 43%, 50%, 7% | 91%, 2%, 7% |
| A B A C A B A D | 40%, 24%, 37% | 60%, 0%, 39% |
| A B C D A B C E | 31%, 32%, 37% | 68%, 1%, 32% |
| A B A C A D A E | 26%, 11%, 63% | 33%, 0%, 67% |
| A B A B A C A C | 52%, 35%, 14% | 61%, 26%, 14% |
| A A B A C A D D | 38%, 21%, 41% | 36%, 24%, 40% |
| A B C D A B E E | 28%, 32%, 39% | 63%, 16%, 20% |
| A B C D E F E F | 21%, 24%, 56% | 45%, 39%, 15% |
| A A B B C C D D | 38%, 40%, 23% | 36%, 41%, 23% |
| A B A B C D C D | 41%, 46%, 13% | 41%, 46%, 13% |

- **A song with no returns is nearly all left.** A loop is nearly all spared. Neither has anything understood in its second half.
- **A second half that is the first again is 91% spared and 2% understood.** Over the whole song the same tune is 50% understood, the most of any plan here.
- **The second half's understood part is largest where a new line comes late and comes back** (the last three rows), and there is some in the three rows above them for the same reason.
- **Understood over the whole song is large wherever most lines come back at least once,** early or late.

## 5. Why it must be so

- **The split is arithmetic.** Two subtractions on three numbers the listener already has; nothing is assumed.
- **A line cannot be both spared and understood for the same bits.** What earlier lines foretold was not paid, so there is nothing to keep from it. A return is spared; what it returns to was understood where it was first heard.
- **So understood moves to wherever a thing is first heard,** if it later comes back. A song that states everything early and returns to it late has its understanding early and its sparing late. A reading of the second half alone sees only the sparing, and does not count it.

## 6. What this would have the engine do

- **Read all three parts of every line, and of each half.** One number hides which of the three a song is made of.
- **Tell the three plain failures apart by the split:** all left (nothing returns), all spared (a loop), and spared late with nothing new (a second half that only returns).
- **Which mix of the three is best is not settled here.** The reading of 26 Dec reports the understood part late (V) and whole (beside V) on every song, and total cost with them. The split is how I will read what it finds.

## 6a. Added 26 Dec: the same split with a line underneath

With a line of held notes under the tune (the cheapest in all, BUILD_9), the spared part of the tune's price has two sources. (`three_parts_two_voices.py`; the tunes and the plain listener of BUILD_8 to BUILD_10; 60 tunes a plan; medians; a tune's lines are new at 224.0 bits.)

| Plan | Spared by the tune's own earlier lines | Spared by the under-line: on new lines; on returns | Still paid | The under-line costs |
|---|---|---|---|---|
| A B C D A B C D | 96.6 (43%) | 20.2; 1.6 (9%) | 107.1 | 9.7 |
| A B A C A B A D | 91.0 (41%) | 18.2; 6.0 (11%) | 110.6 | 9.2 |
| A B A B C D C D | 93.6 (42%) | 19.1; 4.4 (10%) | 109.2 | 10.2 |
| A A B B C C D D | 89.5 (40%) | 18.8; 7.3 (11%) | 109.7 | 10.2 |
| A B B A C D D C | 88.3 (39%) | 19.0; 7.9 (12%) | 110.1 | 10.4 |
| A B C D D C B A | 86.5 (39%) | 19.1; 9.2 (13%) | 110.8 | 11.1 |

- **The tune's own lines spare about two-fifths of its price; a line underneath spares about a tenth more,** and costs 9 to 11 bits itself.
- **On new lines the under-line spares the same in every plan** (about 19 bits): that is the ratio price, which does not depend on the order of the lines.
- **On returns it spares more the less the tune's own order spares:** 1.6 bits where the tune's own lines spare most (96.6), 9.2 where they spare least (86.5). The two sources make up for one another.

## 7. What it says that our present equations cannot say

Our present equations give a tune one number for its going away and its homecoming together. They cannot say that a homecoming is paid for where the tune first went away, nor separate what a return spares from what a new thing teaches. Effort in their sense is the first hearing's cost alone; Q and fade have no part in this split.
