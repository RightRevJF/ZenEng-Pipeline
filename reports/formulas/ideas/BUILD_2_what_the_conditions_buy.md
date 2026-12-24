# BUILD 2: what the conditions buy, and a second song (formulas window, 24 Dec 2026)

ORDER_the_reading, rule 17: "deepen Job B instead (make the quantities exact; work a second made-up song; say what each quantity would have the engine do differently when it writes)."

Paper only. Every tune here is made up: sixteen bars, each bar one of the four forms of the one figure of BUILD_the_ledger (G = 1 2 4 3; T turned over; B backwards; R both). No song was opened. The counts are made by `second_song_search.py` beside this page, which reads each tune with the same plain listener. Nothing is tested against music and nothing is attacked; these are facts about the quantities themselves.

## 1. Five exact facts about the quantities

**Fact 1. A tune that is nested perfectly is a loop to this listener.**
Build a tune by nesting: a quarter of four bars, then a change of it, then a change of the whole half. There are 1,024 such tunes that begin on G.
- All 1,024 end clean (the last step is −4 or lower).
- 256 have no crossing. **Every one of those costs the listener exactly what sixteen bars of G cost: Paid 22.39, Learned 17.13.** G G G G T T T T B B B B R R R R is one of them.
- The other 768 each have three crossings and teach 19.1 bits.

**Fact 2. Whenever the second half is a change of the first, the ending is clean, and the second half teaches almost nothing.**
6,136 tunes with a free first half and a second half that is one change of it:
- every one ends clean, with 4.0 bits of residue;
- the most any of them teaches in its second half is 4.37 bits;
- only 24 have no crossing, and all 24 are loops in the sense of fact 1.

**Fact 3. Learned counts order learned by rote the same as order understood.**
7,028 tunes with the four forms in any order:
- Learned: median 26.5 bits, never below 20.5. **The median is more than either of my designed songs teaches.** A second hearing by a listener who holds the whole song is spared its surprises whatever their cause.
- In the second half: median 10.8 bits, at most 14.8.
- Residue: median 43.7 bits. One tune of the 7,028 has a last step not above zero. **None meets both "no crossing" and "a clean last step".**

**Fact 4. Late learning is bought with residue, at a price that can be read off.**
The most learned in the second half, for a given residue, over the 7,028:

| Residue (bits) | 4 | 12 | 13 | 22 | 28 | 35 |
|---|---|---|---|---|---|---|
| Most learned in the second half (bits) | 3.8 | 8.4 | 10.1 | 11.4 | 13.2 | 14.7 |

The first 9 bits of residue buy about 6 bits of late learning. The next 22 buy about 5. **The knee is at about 13 bits of residue.**

**Fact 5 (added 24 Dec, evening). Learned splits exactly into understood and rote, and the rote part is what residue buys.**
Let the listener take to its second hearing only the things that foretold rightly at least once in the first (with the parts they are made of). Call what that hearing is spared **understood.** Call what the rest of its memory spares it on top **rote.** Then Learned = understood + rote, and rote was never below zero in any of the 2,600 tunes counted (`understood_check.py`).

| Tune | Learned | Understood | Rote | Understood in the second half | Residue |
|---|---|---|---|---|---|
| 1,500 tunes in any order (median) | 26.6 | **11.7** | **14.8** | 1.45 | 46 |
| a loop, and every perfectly nested tune | 17.13 | 15.44 | 1.69 | 1.41 | 4.0 |
| first song (ending G G) | 20.15 | 13.94 | 6.20 | 0.26 | 28.3 |
| first song ending on line C | 18.49 | 16.40 | 2.08 | 1.70 | 4.0 |
| second song | 22.28 | 15.75 | 6.53 | **2.95** | 13.2 |

- **Over half of what a tune in any order "teaches" is rote** (14.8 of 26.6). Understood puts the typical random tune below the loop, where Learned put it above every designed song.
- **The first song's G G ending is nearly all rote:** it understands 0.26 bits in its whole second half.
- **Understood does not finish the job.** About one random tune in seven still understands more than the loop does (the most found, with no crossing: 18.5 bits), and about one in five understands more in its second half than the second song. So a search by this measure would find better tunes than either of mine; that is what it is for.

**What the five facts say together.** Of more than fifteen thousand tunes counted, the only ones that meet the conditions of BUILD_the_ledger in full are loops to this listener. They are a budget and not a target: a song must spend against them to teach anything after its middle, and the quantities say what each bit of late learning costs. The thing to make large is not Learned (fact 3) but **what is understood in the second half (fact 5), for each bit of residue**, inside a nest with no crossing.

## 2. The second song, chosen by that rule

Take the first song's first half and repeat it, then try every one-bar and two-bar departure in the second half (1,104 tunes). None ends with a last step at or below zero: one departure always breaks the whole-song merger. Several tie for the most second-half learning per bit of residue with no crossing; of those I took the one that teaches its rest most clearly:

    lines:   A  A  C  A  |  A  D  C  A          A = G T,   C = B R,   D = T T
    bars:    G T G T B R G T | G T T T B R G T          one bar changed: bar 11, G became T

**Worked by hand** (bars 1 to 8 are the first song's, so only their second-hearing and Foretold figures differ).

| Bar | Heard | Who votes (size: bar × votes) | Chance given | Paid | Paid again | Learned | Held | Foretold | Depth |
|---|---|---|---|---|---|---|---|---|---|
| 1 | G | nobody | new, 1 | 8.00 | 2.32 | 5.68 | 10.00 | 6.09 | 0 |
| 2 | T | nobody | 1/5 | 2.32 | 0.19 | 2.13 | 14.00 | 6.09 | 0 |
| 3 | G | nobody | 1/5 | 2.32 | 1.42 | 0.91 | 16.00 | 7.74 | 0 |
| 4 | T | 2: T×1 | 1/2 | 1.00 | 0.24 | 0.76 | 18.00 | 6.42 | 1 |
| 5 | B | nobody | 1/5 | 2.32 | 0.58 | 1.74 | 20.00 | 9.15 | 0 |
| 6 | R | 2: R×2; 4: R×1 | 3/4 | 0.42 | 0.17 | 0.25 | 20.00 | 7.24 | 2 |
| 7 | G | 4: B×1 | 1/8 | 3.00 | 1.00 | 2.00 | 22.00 | 9.18 | 1 |
| 8 | T | 2: T×3 | 3/4 | 0.42 | 0.19 | 0.22 | 28.00 | 7.27 | 1 |
| 9 | G | nobody | 1/5 | 2.32 | 1.00 | 1.32 | 30.00 | 8.50 | 0 |
| 10 | T | 2: T×4; 4: T×2; 8: T×1 | 7/8 | 0.19 | 0.13 | 0.06 | 30.00 | 6.37 | 3 |
| 11 | **T** | 4: G×1, B×1; 8: G×1 | (1/4)/3 = 1/12 | 3.58 | 1.87 | 1.71 | 32.00 | 6.37 | 2 |
| 12 | T | 2: G×5 | (1/6)/4 = 1/24 | 4.58 | 2.09 | 2.50 | 46.75 | 8.64 | 1 |
| 13 | B | nobody | 1/5 | 2.32 | 0.58 | 1.74 | 48.75 | 9.96 | 0 |
| 14 | R | 2: R×5, B×1; 4: R×3 | 8/10 | 0.32 | 0.19 | 0.13 | 49.75 | 7.96 | 2 |
| 15 | G | 4: B×1, G×1, R×1 | 1/4 | 2.00 | 1.00 | 1.00 | 51.75 | 7.64 | 1 |
| 16 | T | 2: T×6, G×1; 4: T×1 | 7/9 | 0.36 | 0.22 | 0.14 | 54.34 | 0.00 | 2 |

**How three rows were worked.**
- **Bar 11.** Two bars into the song's third 4-bar unit, having heard G T. Of the two 4-bar units held, G T G T says G and B R G T (backwards: G T B R) says B. The first half, as it was, says G. Three votes, none for T. T gets the kept-back quarter, split three ways: 1/12, 3.58 bits. The 8-bar size says G and the 4-bar size is split between G and B, so no two sizes lead apart: a plain surprise, not a crossing.
- **Bar 12.** One bar into a 2-bar unit, having heard T. Every 2-bar unit held (G T four times, B R once) begins with T under some change, and each then says G. Five votes for G; T comes: 1/24, 4.58 bits. The dearest bar after the first.
- **Bar 14.** After B: the five older 2-bar units say R, and the new one (T T, which is B B turned over and backwards) says B. The three 4-bar units all say R. Eight votes of nine for R: 8/10, 0.32 bits.

**Held after bar 12:** the figure, 8; two kinds of 2-bar unit (G T and T T), 8; three kinds of 4-bar unit, 18; the first half, 7.17; its place, 2 + 3.58. **46.75 bits.** The departure cost 14.75 bits to take up.

## 3. The two songs side by side

| | First song: A A C A C C A [G G] | Second song: A A C A A D C A |
|---|---|---|
| Paid | 31.28 | 35.49 |
| News | 11.14 | 13.21 |
| **Learned** | 20.15 | **22.28** |
| **Learned in the second half** | 5.95 | **8.60** |
| Understood; rote (fact 5) | 13.94; 6.20 | 15.75; 6.53 |
| **Understood in the second half** | 0.26 | **2.95** |
| Learned on the last line | 3.34 | 1.14 |
| Spared; gearing | 96.72; 4.8 | 92.51; 4.2 |
| Held at the end | 54.34 | 54.34 |
| **Last step** | +19.34 | **+2.58** |
| **Residue** | 28.34 | **13.17** |
| **Crossings** | 1 | **0** |
| Live and raw holding (slot-seconds) | 42 and 56 | 32 and 66 |
| In vain (bit-seconds; share) | 568; 0.67 | 753; 0.77 |
| **The rest; how clearly; stops on it** | pitch 2; 0.33; no | **pitch 2; 1.02; yes** |
| Depth (what the four changes spare) | 25.5 | 19.3 |
| Backwards: Paid; in vain | 34.98; 884 | 32.94; 730 |

Plainly:
- **The second song is the better on the five readings it was chosen for,** and on Learned.
- **It is the worse on what it holds in vain** (0.77 against 0.67) and on raw holding. Its departure in bars 11 and 12 is taken up late and foretells little before the song ends.
- **The arrow does not carry over.** The first song is cheaper forwards than backwards on both readings. The second is cheaper backwards (32.94 against 35.49 paid; 730 against 753 in vain). So on these two songs the arrow in what is held is a property of the tune and not of tunes.
- **Neither song meets every condition. Among the tunes counted in section 1, none that teaches more than a loop does.**

## 4. What each quantity would have the engine do differently when it writes

None of this is built or tried. It is what the quantities would ask for, one line each.

| Quantity | What the engine would do that it does not do now |
|---|---|
| **Paid, by bar** | Keep a running price for the listener and spread new matter so that no bar but the first costs more than a set amount. Today a line is drawn and then checked; this would be read as the line is drawn |
| **Understood in the second half, per bit of residue** | Plan one departure after the middle, and choose it, from all the candidates, as the one whose news is used again before the song ends (fact 5), for the least left behind (fact 4: stop near the knee) |
| **News** | Leave the song a few forks that a second hearing still pays for: places where the song's smaller habits vote against its larger plan. A song with no news left is a loop |
| **Held, and in vain** | Before a new figure or a new kind of unit is admitted, ask what later bar it will foretell. No stranger unless it returns |
| **The nest: crossings** | Allow two sizes to foretell different things only at the planned departure. Anywhere else, redraw |
| **The clean ending: last step, residue** | Write the last line last. Among candidate last lines, read the step in Held at the final bar and keep the lowest |
| **The frame** | Sound the scale's rare step within the first few notes, so the place is found early. After a change of key, sound the one changed note early if the move is to be known and late if it is to steal in |
| **The rest** | Put the note meant as rest at the ends of the largest units, lengthen it there, and stop on it. Then read back which note the song has in fact taught. Today the engine is told the key and never checks that the song teaches it |
| **Depth** | Prefer a return under a change to a plain repeat: the first song's changes spare a patient listener 25 bits, and a loop's spare it nothing |
| **The trace** | Give a thing that must be remembered at the end a stay in proportion to the wait before it is wanted |
| **The arrow** | Among orderings of the same lines, read each forwards and backwards and prefer one that holds less in vain forwards. On the evidence of section 3 this is a reading to take, not a law to rely on |

## 5. What this changes on ONE_PAGE

- The song's ledger now has a second song beside it.
- "What is to be made large" is stated exactly: what is understood in the second half for each bit of residue, with no crossing; not Learned.
- The paragraph on the writer's question gains two plain sentences: that Learned counts rote, and that the conditions are met in full only by a loop.
