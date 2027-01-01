# Forecasts for the second twenty fresh tunes (deep reading, 28 Dec 2026), written before anything is run on them

*(First put up 28 Dec 2026, 00:53 ET; last changed 28 Dec 2026, 02:56 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

By the maintainer's ruling of 28 Dec 00:06, points 5 and 6. The definitions are those of `ideas/second_draw_count.py` on research-vectors at 4a334712.

**What I have seen:** the first draw's count, all of it; the code of the return-cut listener and of the count; test songs' post of 00:27. **What I have not opened:** tunes_2.json and draw_2.out.txt. I have run nothing.

There are 23 return edges, 7 once-heard borders in the returning tunes, and 30 in the tunes where nothing returns (37 in all). "Chance" is the share of all other gaps at which the same listener cuts, as the count prints it.

## 1. The bands
| | Exact reading | Listener that stands | With "the return makes the cut" |
|---|---|---|---|
| **(a) Return edges cut, of 23** | 15 to 22 (65 to 96%) | 3 to 11 (13 to 48%) | **20 to 23** (87 to 100%) |
| **(b) Once-heard borders cut, of 37, against chance** | within 15 points of chance | within 15 points | within 20 points |
| **(c) Returned line whole in both places, of 10** | 5 to 9 | 0 to 3 | **8 to 10** |
| **(d) Middle loss on returning tunes, bits** | | 6 to 16 | see below |

- The exact reading's share of return edges is over the standing listener's by **at least 30 points.**
- The sentence held back at 00:06 ("the exact reading cuts at the edges of the line that returned, and elsewhere only as often as by chance; the small listener does not find the returned line") **holds if** the exact reading is in its band in (a) and (b) and the standing listener is within 25 points of its own chance on the return edges.

## 2. The loss, (d), with the rule on
**My page said: under 4 bits. That stands as my forecast and will be counted.** Having read the build I now expect it to fail, and say so before the run: my own guess is 3 to 9.

*Why.* The build follows my formula exactly, and the formula has a fault I did not see. While only one unit is held, p·m − 3·log₂(N + 1) is 3.8 − 3 = 0.8 for a match of **one** note. So any single note that comes back in the first few notes makes cuts. With two to four units held, a match of two notes does it, and two notes match often by chance. So there will be needless cuts, each paid for. They do not take away the right ones.

**The rule as built is what is read. I ask for no change before the run.**

## 3. What each result would mean
- **(a) and (c) hardly test the idea with the rule on.** A listener that looks for what came back will find it. If they fail, the build or the rule is broken.
- **The count that can hurt it is (d), and (b) beside it.** If the loss with the rule on is not at least 3 bits under the standing listener's, the return makes cuts and they are not worth having. Then I count the idea as failed, whatever (a) says.
- **It also fails, as the page has it, if (a) with the rule on is under 50%.**

## What came (research vectors, 28 Dec 02:03, run once)
| | Exact | Stands | Return makes the cut |
|---|---|---|---|
| (a) | 22, in the band | 4, in the band | 23, in the band |
| (b) against chance | +9, holds | **−16, FAILS** (I said within 15) | −17, holds |
| (c) | 9, holds | 0, holds | 10, holds |
| (d) | | 13.0, holds | **14.3, FAILS** (my page said under 4) |

The exact reading over the standing listener on (a): 79 points, holds. **The deciding test: the idea FAILED.** The held-back sentence holds, by the conditions I gave it: the exact reading is in its band in (a) and (b), and the standing listener's 17% is within 25 points of its own chance.
