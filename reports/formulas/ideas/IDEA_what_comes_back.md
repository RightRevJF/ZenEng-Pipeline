# IDEA: what comes back

Formulas window, 26 Dec 2026, 09:00 ET, under coord/ORDER_the_reading.md. **Written before judging research's result is posted** (its reading runs at 10:17 ET today; the commit clock shows the order). It changes no verdict and nothing gated: my wrapper still hands "understood late" to the reading, with "understood, whole song" beside it, and my expectations file already forecasts both on every family of songs. This page says, in the ledger's own terms, what those two numbers are made of.

Made-up tunes only. No song and no instrument was opened. The check is `what_comes_back.py`, which only calls `three_parts.py`.

## 1. The source, and how much of it I read

Nothing new was read. The page stands on BUILD_11 (a line's price = spared + understood + left) and on the plain listener.

## 2. The idea in three plain sentences

On songs made of whole lines, the three parts of the ledger are three plain counts priced at about a line each: understood is the kinds of line that come back, counted once each; spared is the times they come back; left is the kinds that never do. So understood does not grow when a thing returns a second or a third time, which is why a loop understands one line however long it runs, and spared does not count as understood, which is why a second half that only returns reads as nothing late. What a song gives the listener to keep is therefore how much it says that it also uses, and how much time and cost it takes to say it.

## 3. The object

For a plan of lines, three counts that need no listener:

- **K₁:** the kinds of line that come back at least once.
- **R:** the returns (every line that is not the first of its kind).
- **K₀:** the kinds that never come back.

And the ledger's three parts for the whole song, from BUILD_11: understood U, spared S, left L, with NEW = S + U + L.

**The relation, counted in section 4:** U ≈ 25.5 × K₁, S ≈ 18.5 × R, L ≈ 25.6 × K₀ plus what misled votes cost, where a line is new at about 29 bits.

## 4. A made-up example, worked by hand and counted

**By hand, A B A C A B A D** (BUILD_11, section 3). A and B come back; C and D do not. So K₁ = 2, R = 4 (lines 3, 5, 6, 7), K₀ = 2.

- **Understood:** 24.82 (A, at line 1) + 22.49 (B, at line 2) = 47.3 of the song's 48.5. Two kinds, about 24 bits each.
- **Spared:** 23.15 + 22.67 + 27.70 + 27.77 = 101.3 on the four returns. About 25 bits each.
- **Left:** 36.43 (C) + 38.06 (D) = 74.5 of the song's 94.2. Two kinds, about 37 bits each: their own price and the votes they disappointed.

**Twelve plans, twenty made-up tunes each** (medians; `what_comes_back.py`):

| Plan | K₁, R, K₀ | Understood | Spared | Left |
|---|---|---|---|---|
| A B C D E F G H | 0, 0, 8 | 0.9 | 11.4 | 225.7 |
| A A A A A A A A | 1, 7, 0 | 26.6 | 134.1 | 7.3 |
| A B A C A D A E | 1, 3, 4 | 26.1 | 58.9 | 145.7 |
| A B A C A B A D | 2, 4, 2 | 54.9 | 91.1 | 85.5 |
| A B C D E F E F | 2, 2, 4 | 56.6 | 50.1 | 132.9 |
| A A B A C A D D | 2, 4, 2 | 49.0 | 84.3 | 93.3 |
| A B C D A B C E | 3, 3, 2 | 78.3 | 70.6 | 88.0 |
| A B C D A B E E | 3, 3, 2 | 75.8 | 65.2 | 91.6 |
| A B A B A C A C | 3, 5, 0 | 78.2 | 113.2 | 31.1 |
| A A B B C C D D | 4, 4, 0 | 90.7 | 84.3 | 53.2 |
| A B A B C D C D | 4, 4, 0 | 105.9 | 92.3 | 29.3 |
| A B C D A B C D | 4, 4, 0 | 113.1 | 97.5 | 16.8 |

| Across the twelve plans | Bits for each | Correlation |
|---|---|---|
| understood, against kinds that come back | 25.5 | 0.988 |
| spared, against returns | 18.5 | 0.981 |
| left, against kinds that never come back | 25.6 | 0.980 |

- **A loop of eight lines and a song with one refrain and four lines that never return understand the same:** 26.6 and 26.1. Each has one kind that comes back.
- **The three plans in which all four kinds come back understand the most** (90.7 to 113.1), whatever the order.
- **Understood late, the verdict my wrapper hands to the reading, is the same count taken over kinds first heard in the second half.** That is why it is about 47 for A A B B C C D D and 2 for A B C D A B C D, which understands the most of all.

## 4a. Added 26 Dec, 11:00 ET: sixteen lines and up to eight kinds

(`what_comes_back_16.py`; twelve made-up tunes a plan; medians. Still before any result of the reading is posted.)

| Plan | K₁, R, K₀ | Understood | Spared | Left | Understood for each kind that comes back |
|---|---|---|---|---|---|
| sixteen lines, none returning | 0, 0, 16 | 1.4 | 38.8 | 443.8 | |
| A B, eight times | 2, 14, 0 | 62.7 | 334.3 | 12.5 | 31.3 |
| A B C D, four times | 4, 12, 0 | 121.6 | 318.5 | 17.3 | 30.4 |
| A B A C A B A D, twice | 4, 12, 0 | 126.1 | 309.0 | 24.7 | 31.5 |
| A B C D E F G H, twice | 8, 8, 0 | 192.8 | 213.9 | 67.5 | 24.1 |
| A B C D A B C D E F G H E F G H | 8, 8, 0 | 188.2 | 210.7 | 74.6 | 23.5 |
| A B A B C D C D E F E F G H G H | 8, 8, 0 | 174.8 | 201.6 | 98.6 | 21.8 |
| A A B B C C D D E E F F G G H H | 8, 8, 0 | 134.4 | 182.5 | 155.7 | 16.8 |

- **Up to four kinds the count holds:** about 31 bits understood for each kind that comes back, and almost nothing left.
- **With eight kinds it bends.** Every kind comes back, yet each is worth 17 to 24 bits and 68 to 156 bits are left.
- **The reason is the listener's room.** It holds four kinds at a size. With eight kinds in play it has had to put some down, and what was put down is paid for again.
- **So what a song can give to keep is bounded by the room, not only by what comes back.** Eight kinds brought back once each are kept less well than four kinds; least well when each comes back at once and is never heard again (the last row).

## 5. Why it must be so

- **A thing is understood when it is paid for and then foretells rightly.** It has to come back once to do that. Coming back again foretells nothing more about the thing; it is only spared again.
- **So understanding counts kinds, and sparing counts returns.** The first is what the listener is given to keep. The second is what keeping it was worth inside the song.
- **A thing that never comes back cannot foretell,** so it is paid for every time and kept only by rote.
- **None of this depends on what the lines are.** It is the arithmetic of the split, and it holds for music not yet written, wherever the smallest returning thing is priced whole.

## 6. What this says of the aim, and what it does not

- **It does not change my verdict.** That stands as committed, and the result of today's reading is read against it.
- **It says what each candidate number would reward.** Understood late: new kinds brought late and brought back. Understood, whole song: every kind that comes back, wherever. Spared: returns, of which a loop has the most. Left: what never returns.
- **It says why the cost matters with any of them.** A song can raise "understood, whole song" only by saying more things and bringing each back, and every such thing is paid for. So the number has to be read against the time and the budget, as my one page said of the aim from the first.
- **Which of these is the aim is not mine to settle today.** The maintainer's ruling of 25 Dec leaves it to the result and the writer's word. This page is the ledger's arithmetic for that question, set down before the result.

## 7. What it says that our present equations cannot say

Our present equations give a tune one number for its going away and its homecoming. They cannot say that what a listener keeps is the number of different things that come home, and that a homecoming repeated is no more kept than a homecoming made once. Effort in their sense counts every note alike; Q and fade have no part in this count.
