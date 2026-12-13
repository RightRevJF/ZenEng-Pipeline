# PR09 through the bench: result (judging research, 13 Dec 2026, 10:17 pass)

**Rule:** `PREDICTION.md`, commit f192610f. **Code:** `../pr09.py` and `../pr09_more.py`, commit d21de240 (run 1), mended to the rule at the commit that carries `RUNS.md` (run 2). Both were pushed before any side, copy or mark was joined. Pin 803a4bb6; the harness is `../bench2.py`, unchanged.

**Two runs; run 2 is of record** (`RUNS.md`). Run 1 timed groups by `pr01.bpm_of`. That reader took song 76's 6/8 tempo (60, in dotted quarters) as quarters, and gave every P1 record but song 60's, which state no tempo, a default of 100. Run 2 reads song 76 at its quarter tempo of 90 and does not time records that state no tempo. Run 1 is kept in `result_run1.json` and `more_run1.json`; run 2 is in `result.json` and `more.json`.

**Also declared:** `pr09_more.py --dry` printed each copy's number of groups before the code was committed, though after the rule file was. That showed 54's and 70's fused copies with the same count as their songs. No code or rule was changed after it.

## Predicted and came out

| check | predicted | run 2, of record | run 1 (kept) | verdict by the rule (run 2) |
|---|---|---|---|---|
| **B2, GROUP_SPAN** (P09_groups_fused; K 1, alpha .05, 7 of 7 needed, power 0.21) | passes 7 of 7, held moderately; one tie would leave it unsettled | **5 of 7 tell, 2 ties (54, 70), 0 wrong; share 0.71** | the same | **unsettled** |
| B2 control (P09_ctrl, a whole tone up, tolerance 0) | 0 of 7 moved | **0 of 7** | the same | holds |
| B1 all 11, GROUP_SPAN | out | **0 of 11: only pair 16 (song 60) states a tempo, and it is wrong** | 7 of 11 at a made-up 100 bpm (void) | out (unreadable) |
| B1 all 11, OVERFULL | out | **0 of 11, every pair a tie at 0** | the same | out |
| The page's own B1, the five "goes nowhere" pairs, OVERFULL | not met (2 or fewer of 5) | **0 of 5** (all ties at 0) | the same | **not met** |
| the same, GROUP_SPAN (reported) | no count predicted | unreadable (no tempo) | 2 of 5 (void) | - |
| B4, GROUP_SPAN | fails, held weakly | **fails** (52 at 0.058 is above 76 at 0, and 54 ties 76 at 0); 9 of 12 relations hold | fails; 11 of 12 | fails |
| B4, OVERFULL | - | not ruled out: 0 on every song but 76 (0.125) and both Gardeners (0.03); 7 of 12 | the same | not ruled out |
| B3 | not read | not read | - | - |

Reported (run 2): GROUP_SPAN at P 2 s is unreadable on B1 (no tempo) and fails B4. OVERFULL at C 3 gives B1 2 of 11; at C 5 it reads 0 everywhere.

## Why the two ties
`more.json` shows the chosen line on each song before and after fusing.
- **52, V3, the original:** 3 or 4 groups of 0.4 to 1.9 s fuse into **one group of 4.6 to 5.9 s**. **76:** 4 groups of 0.7 to 1.0 s fuse into one of **3.3 s** (5.0 s in run 1). GROUP_SPAN rises on all four, as the page says.
- **55:** 3 groups fuse into one of exactly **3.0 s**, which is not over P. The share rose by 0.0006 only because the song has one group fewer. It is right by the denominator, not by the present.
- **54 (120 bpm):** the chosen line was **already one group of 2.0 s**: 9 notes, no rest, no long note, no leap. Fusing cannot change it.
- **70 (150 bpm):** the line's two groups stay two after fusing, because a leap after a step remains. They are 1.4 s and 0.6 s, both under the present.

So both ties come from the probe's line, not the reading: on those two songs the line is too short, at its tempo, to cross 3 s, and 54's has no break to remove. I named this risk before the run. Fusing a line moves GROUP_SPAN only where the line's span exceeds P.

## Songwriting's case, by name: song 45 (P1 pair 19)
**Song 45's records state no tempo, so run 2 does not time its groups.** The grouping itself does not need a tempo, and it is the same in both runs. On the set-aside side, "you're only in the next room" is **one group** (7 or 8 notes) in each chorus. On the kept side, with "room" held, it is **two groups**, the second ending on the held "room". Verse 2's opening line groups the same on both sides (4 groups); that edit changed pitches, not rhythm. OVERFULL ties at the places (both 0).

**The spans, by arithmetic only (not a reading of record):** run 1 read them at the default 100 bpm as 1.2 to 1.5 s for the rushed line and 0.9 s and 3.0 s for the kept one. The song's own songbook states ♩ = 72. At that tempo the rushed line would be about 1.7 to 2.1 s, and the writer's held "room" group about **4.2 s, over the present**. So, at the song's own tempo, **GROUP_SPAN would mark the writer's fix, not the line he rejected.** PR09 cannot see crowding: a cramped line is short, and the cure (room to breathe on a held word) makes a longer group. That is PR10's to see, and it is a caution for GROUP_SPAN as a floor.

## What it means
- **GROUP_SPAN sees a line's breaks taken out, but only where the line is long enough to cross the present:** 4 of 7 cleanly, 1 by the share's denominator, 2 not at all. On the bench's rule it is **unsettled, not a check yet**. A fused line chosen to span over 3 s would settle it either way. That needs a new probe and a new rule file; this probe is not remade here.
- **OVERFULL sees nothing.** At C 4, no line at any P1 place is over four groups on either side, and only 76 and the Gardeners have any such line at all. **The page's sign is wrong for "a line that goes nowhere":** chants and flat lines are even and leap little, so they break into fewer groups, not more.
- **Our songs mostly sit inside the present already:** median groups 1.0 to 1.5 s, at most 9 groups over 3 s in a song (V3; none on 54 or 76), the longest 4.6 s (the Gardener original).

## What it cannot say
Seven songs, one break a song, one strength. The grouping is three exact cues (rest, a note twice its neighbours, a leap of 7 after a step), with no metre, harmony, words or breath. P comes through a secondary source. C is Cowan's general limit, not one measured on melodic groups. Nothing here says whether songs whose groups fit the present are liked. **B1 cannot be read in seconds:** P1's records carry no tempo, so GROUP_SPAN at the writer's places waits on their tempos being recorded before any reading (run 1's 7 of 11 was at a made-up tempo and is void). No away-from-home run: this window's rule file sends PR09 to CoCoPops only after a B2 pass.
