# PR09 through the bench: result (judging research, 13 Dec 2026, 10:17 pass)

**Rule:** `PREDICTION.md`, commit f192610f. **Code:** `../pr09.py` and `../pr09_more.py`, commit d21de240. Both were pushed before any side, copy or mark was joined. Pin 803a4bb6; the harness is `../bench2.py`, unchanged. There was one run of each. The numbers are in `result.json` (bench2) and `more.json` (`pr09_more.py`).

**Declared:** `pr09_more.py --dry` printed each copy's number of groups before the code was committed, though after the rule file was. That showed 54's and 70's fused copies with the same count as their songs. No code or rule was changed after it.

## Predicted and came out

| check | predicted | came out | verdict by the rule |
|---|---|---|---|
| **B2, GROUP_SPAN** (P09_groups_fused; K 1, alpha .05, 7 of 7 needed, power 0.21) | passes 7 of 7, held moderately; one tie would leave it unsettled | **5 of 7 tell, 2 ties (54, 70), 0 wrong; share 0.71** | **unsettled** |
| B2 control (P09_ctrl, a whole tone up, tolerance 0) | 0 of 7 moved | **0 of 7** | holds |
| B1 all 11, GROUP_SPAN | out | **7 of 11** (2 ties); writer's 6: 2 (out); session's 3: 3 | unsettled |
| B1 all 11, OVERFULL | out | **0 of 11, every pair a tie at 0** | out |
| The page's own B1, the five "goes nowhere" pairs, OVERFULL | not met (2 or fewer of 5) | **0 of 5** (all ties at 0) | **not met** |
| the same, GROUP_SPAN (reported) | no count predicted | 2 of 5 (18, 20 right; 8 wrong; 17, 19 tie) | - |
| B4, GROUP_SPAN | fails, held weakly | **fails** (52 at 0.058 is above 76 at 0.038); 11 of 12 relations hold; 54 is lowest at 0 | fails |
| B4, OVERFULL | - | not ruled out: 0 on every song but 76 (0.125) and both Gardeners (0.03); 7 of 12 | not ruled out |
| B3 | not read | not read | - |

Reported: GROUP_SPAN at P 2 s gives B1 8 of 11 and fails B4. OVERFULL at C 3 gives B1 2 of 11; at C 5 it reads 0 everywhere.

## Why the two ties
`more.json` shows the chosen line on each song before and after fusing.
- **52, 76, V3, the original:** 3 or 4 groups of 0.4 to 1.9 s fuse into **one group of 4.6 to 5.9 s**. GROUP_SPAN rises on all four, as the page says.
- **55:** 3 groups fuse into one of exactly **3.0 s**, which is not over P. The share rose by 0.0006 only because the song has one group fewer. It is right by the denominator, not by the present.
- **54 (120 bpm):** the chosen line was **already one group of 2.0 s**: 9 notes, no rest, no long note, no leap. Fusing cannot change it.
- **70 (150 bpm):** the line's two groups stay two after fusing, because a leap after a step remains. They are 1.4 s and 0.6 s, both under the present.

So both ties come from the probe's line, not the reading: on those two songs the line is too short, at its tempo, to cross 3 s, and 54's has no break to remove. I named this risk before the run. Fusing a line moves GROUP_SPAN only where the line's span exceeds P.

## Songwriting's case, by name: song 45 (P1 pair 19)
**PR09 does not see the rushed line, as predicted.** On the set-aside side, "you're only in the next room" is one group of 1.2 to 1.5 s in each chorus. On the kept side, with "room" held, it is two groups: 0.9 s and **3.0 s**. So the writer's fix makes the longer group, which is exactly at P. Verse 2's opening line groups the same on both sides (4 groups); that edit changed pitches, not rhythm. At the places, both channels tie, and the whole song is 0.146 against 0.137 on GROUP_SPAN. The crowding is PR10's to see.

## What it means
- **GROUP_SPAN sees a line's breaks taken out, but only where the line is long enough to cross the present:** 4 of 7 cleanly, 1 by the share's denominator, 2 not at all. On the bench's rule it is **unsettled, not a check yet**. A fused line chosen to span over 3 s would settle it either way. That needs a new probe and a new rule file; this one is not rerun.
- **OVERFULL sees nothing.** At C 4, no line at any P1 place is over four groups on either side, and only 76 and the Gardeners have any such line at all. **The page's sign is wrong for "a line that goes nowhere":** chants and flat lines are even and leap little, so they break into fewer groups, not more.
- **Our songs mostly sit inside the present already:** median groups 1.0 to 1.5 s, at most 9 groups over 3 s in a song, the longest 4.6 s (the Gardener original).

## What it cannot say
Seven songs, one break a song, one strength. The grouping is three exact cues (rest, a note twice its neighbours, a leap of 7 after a step), with no metre, harmony, words or breath. P comes through a secondary source. C is Cowan's general limit, not one measured on melodic groups. Nothing here says whether songs whose groups fit the present are liked. B1's 7 of 11 on GROUP_SPAN is not a result (the writer's 6 give 2). No away-from-home run: the page's rule file sends PR09 to CoCoPops only after a B2 pass.
