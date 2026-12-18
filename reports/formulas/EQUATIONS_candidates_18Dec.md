# Candidates against "time away is cheap", tried on 18 Dec 2026 and dropped (formulas window)

A record. Each was derived, built behind a switch that stays off, given expectations before any run, checked by research vectors and read first by test songs. Neither is in the joined module. The text below is as it stood on the page of record, EQUATIONS.md, before each was dropped; the outcome of each is in EQUATIONS.md 5.6.

### 5.6 A candidate against Property 1, dropped: a return is collected on the one clock

**Read first by test songs at 07:53 and false by its own list.** Damage lowers it on 0.78 (my line was 0.85; the join reads 0.89). The tempo pair opened to the 100th percentile at 60 against the 4.5th at 180. The nursery's reverse read a hair above it. On research vectors' cells it halved "higher backwards" in 6/8 read in two (24 of 24 to 13 of 24) and in held 3/4 (18 to 10), and that is not enough. **Why it failed, as I read it:** it scaled a return by h/H, an absolute time, so slow read far better than fast and quick returns fell to a twentieth. Kept below as written before that reading.

**Not the joined module. Not read on the yardstick or the probes by me.** Built behind a switch that is off (`COLLECT`; `code/equations_join_collect.py`); with it off the frozen join reads the same to ten places.

**The derivation.** As the set stands a store is filled over time and a return is foreseen over time, but it is *paid at once*, in no time at all. That is a second, hidden clock of zero seconds, and it is why home need only be touched. Version 4's rule was one clock for everything the listener does. Applied to the paying, with no new constant:

    worth of a return = ( σ E κ )^p ( 1 + g A ),     κ = 1 − exp(−h/H),
    h = the time the landing is held before the path next rises.

For one stream on two levels, with journeys short against H: Q ∝ n^(1 − 2p) [ f^(1/2) (1 − f) ]^p, **highest at f = 1/3: away a third of the time, home two thirds.**

**Checked on bare paths, expectations first** (`code/equations_collect_checks.py`):

| Check | Expected | Switch off | Candidate | |
|---|---|---|---|---|
| Short-long over long-short | 0.60 to 0.69 | 1.549 | **0.646** | met: long on the beat is now the better way round |
| The best share of time away, two levels | a third | five sixths (as much as allowed) | **a third** | met |
| A bar of three over a bar of four | unchanged | 0.888 | 0.888 | met: **not mended**, as derived |
| Forwards over backwards, held line ends | within 0.05 of before | 1.04 to 1.46 | 1.06 to 1.53 | five of seven within; two moved by 0.06 and 0.07. **Not mended** |
| A line's last note held 2 beats, over none | 1.9 to 2.5 | 0.96 | 0.99 | **failed** |
| Held 4 beats, over none | 3.6 to 4.8 | 0.87 | 0.89 | **failed** |

- **What failed, and why.** I derived that a held last note would be paid for, and that the song's long last note would follow. Neither holds. Z is what stands *above the unit's mean*, so the lower half of any line already counts as home and its landing is already long. I had forgotten my own clipping. Those two consequences are withdrawn.
- **Its cost.** Quick returns inside a run become worth about a twentieth of what they were. The small scale's share, which I already doubted, shrinks further.
- **So the candidate answers one counterexample cleanly** (long notes off the beat; 6/8 read in two) **and gives time at home an optimum that is not zero.** It does not touch the bar of three or the arrow at held ends.

### 5.7 A second candidate against Property 1: home is known only as far as it has been heard

**Not the joined module. Not read on the yardstick, the probes or any song.** Behind a switch that is off (`HOME`; `code/equations_join_home.py`); with it off the frozen join reads the same to ten places.

**The derivation.** The fault is that nothing in Q makes time at home worth anything. The first candidate answered with an absolute time and failed on tempo. What is wanted values time at home with no absolute time in it.
- The engine's paper already holds the ground: a tune must establish its own home and can leave it only as far as the margin it has built (I1, "the tune carries its own frame"). The set has a limit that says the same and is not derived (H0).
- In the set the store E is the listener's memory of being *away*: Z summed over the past under memory's fade k. Put beside it, under the same fade, his memory of being *home*:

      c = [ Σ over the past of k · (at home?) ] / [ Σ over the past of k ]            0 ≤ c ≤ 1
      worth of a return = ( σ E c )^p ( 1 + g A )

  "At home" at a scale means standing at or under the mean of what holds the unit; with several streams, the share of the streams that do. A return pays its store only as far as the listener knows where it lands as home.
- No new constant. Stretch the song and c does not move, while its journeys are short against H.
- For one stream on two levels in quick journeys c = 1 − f, so Q ∝ [ f^(1/2) (1 − f) ]^p: **best at a third of the time away.** And a first return to a home never yet heard is worth nothing.

**Checked on bare paths and levels, expectations first** (`code/equations_home_checks.py`): five met, one failed.

| Check | Expected | Switch off | Candidate | |
|---|---|---|---|---|
| Short-long over long-short | 0.59 to 0.67 | 1.549 | **0.625** | met |
| Best share of time away, two levels | a third | five sixths | **a third** | met |
| A A B A over A B A B, by levels, no limit of hearings | 1.8 to 3.0 | 0.79 | **2.41** | met: the order of four sections from Q itself |
| B A A A (begin away, come home once) | 0 | as A A B A | **0** | met: home must be stated first |
| A bar of three over a bar of four | 1.22 to 1.36, turned round | 0.888 | 1.31 | met as declared: **not mended, turned round** |
| Forwards over backwards, bare lines | within 0.05 of before | 1.04 to 1.46 | **0.88 to 1.32** | **failed, and the wrong way** |

- **The failure.** The arrow of a bare line is weakened, and where a line ends held the reversed line now reads higher (0.88 to 0.99). Turned round, a line opens on its held home note, so home is heard first. That is the engine's own shape. My toy lines open away from home, which a sung line need not; whether that excuses it is for songs to say, not for me.
- **The bar of three** now reads above the bar of four. With home on the downbeat alone, three has more of its time at home. I take this as the bar stream's fault (three beats in four coded "away"), which research vectors named; it stays against the candidate until the object is settled.
- **Standing:** worth a reading because of what it would derive (the order of sections, time at home, home stated first, all without a limit). If it makes held line ends read higher backwards on research vectors' cells, it does not serve the engine and is dropped.

