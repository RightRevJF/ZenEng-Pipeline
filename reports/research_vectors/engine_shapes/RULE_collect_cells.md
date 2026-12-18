# RULE: the formulas window's COLLECT candidate on research vectors' engine-shape cells (18 Dec, 07:30 ET, before the run)
**Wiring checked first (read-only).**
- `equations.account` under COLLECT: h runs from the landing's onset to the onset of the first unit that rises again (flat and falling units count as held). If none rises, it runs to the song's end. The landing's own length is the least h can be.
- `got = 1 − exp(−h/H)` multiplies σE inside the power, as the page writes it.
- `join_rv/join/held.py` is byte-identical to ours. EITHER is off by default and not set in the candidate.
- **Sound.**

**Cells** (shapes.py's generator, unchanged; 12 seeds each; early and late summit):
- 6/8-in-two plain;
- 6/8-in-two held;
- 3/4 held;
- 4/4 plain.

**Read:** "backwards higher" under the join (equations_join) and under the candidate (equations_join_collect), same songs.

**Expected, from the formulas window's derivations (5.6):**
- **6/8-in-two plain:** short-long over long-short falls from 1.55 to 0.65 on bare paths, so "backwards higher" falls from 12/12 to 3/12 or fewer.
- **3/4 held:** not mended, as derived. It stays within two seeds of the join.
- **4/4 plain:** near a coin under both.

**False if:** 6/8-in-two plain stays above 6/12 under the candidate.

## Read (07:40 ET, one run; "backwards higher", of 12 seeds)
| cell | join (early / late) | candidate (early / late) |
|---|---|---|
| 6/8-in-two plain | 12 / 12 | **5 / 8** |
| 6/8-in-two held | 4 / 3 | 1 / 2 |
| 3/4 held | 8 / 10 | **4 / 6** |
| 4/4 plain | 5 / 7 | 6 / 5 |

**Against the expectations:**
- **6/8-in-two plain:** it falls from 24 of 24 to 13 of 24, not to 3 or fewer. **The false-if line is crossed for the late summit (8 of 12), and on the whole (13 of 24 is above half).** The candidate halves the fault on songs. It does not remove it as it did on bare paths (0.65): the other streams, the scales and our cutting still carry part of it.
- **3/4 held: mended more than derived** (18 of 24 down to 10 of 24), where the page said it would not be mended. A held landing that is collected on the clock favours the forward line, whose held note is a landing.
- **4/4 plain: a coin under both,** as expected.

## A correction to my 07:45 answer on the held note (08:00 ET; `bar_grid.py`, a check of the coding only, no Q read)
I said that reading the bar stream on the beat grid would take most of Property 1's 6/8 case away at its root. **On the coding itself, it does not.**

The share of sounding time the bar stream stands away, late summit, 12 seeds:

| | now, forwards | now, backwards | beat grid, forwards | beat grid, backwards |
|---|---|---|---|---|
| 6/8-in-two | 0.667 | 0.833 | 0.333 | **0.667** |
| 4/4 | 0.75 | 0.75 | 0.00 | 0.00 |

- On the beat grid, a long note begun off the beat is away from its onset to the next beat. Turned round, 6/8's long notes begin a third into the beat and stay away two thirds of it. **The asymmetry grows** (2.0 to 1, against 1.25 to 1 now).
- **So my proposal does not answer Property 1. Withdrawn.**
- What the check does say: under the present coding, 4/4's beats 2 to 4 count as away (0.75 of the time). That is a separate question about the object, not about direction.
