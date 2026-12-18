# RULE for the third form, U (written 17 Dec, 19:55 ET, before any run of it). The last form this round: a fourth after three readings would be tuning (this window's rule of 13 Dec).

## The form
**U(S) = (1/D) · [ saving at level 1 + saving at level 2 ]**, in bits per beat. It is the information the listener learns about the song's own units, where the units are cut at the song's closes. EQUATIONS 2d gives the reasons.

**Closes (the style's cue, F1).** A note closes a unit when all three hold:
- it repeats the pitch before it (a held note: F1's lengthening, on an even grid);
- it is a note of the home triad (degrees 1, 3, 5 of the key the whole tune's notes favour, as PATH has it);
- it falls on the last position of a bar (position 3 or 7 of each 8-note span).

**Units.** A unit is the run of notes from just after one close up to and including the next close. Notes after the last close are not a unit. A song with no closes has no units, and U = 0.

**Level 1, the units themselves.**
- Each unit is coded in turn by a learner that may name a unit already heard. A unit heard n times before costs −log₂(n/(m+1)), where m is the number of units so far. A new unit costs −log₂(1/(m+1)) plus its notes' cost under a flat 12-tone code, log₂ 12 bits a note.
- The level-1 saving is the cost of all units coded as new, minus this cost.

**Level 2, runs of units.**
- The sequence of unit labels is coded by a blend of the previous one and two labels (the same κ = 0.5 escape as `jmel2.py`), down to the level-1 counts.
- The saving is the level-1 code of the labels minus this code.

**D:** the number of notes (one note is one beat in these tunes).

## Fresh tunes (not those of the earlier checks)
- **Tune V**, in G major:
  - v1 = [7,11,2,11, 0,11,9,9], v1′ = [7,11,2,11, 9,6,7,7]
  - w1 = [2,4,2,0, 11,0,2,2], w1′ = [2,4,6,4, 2,6,7,7]
  - V = v1 v1′ w1 w1′ v1 v1′ w1 w1′.
- **Tune X**, in E minor:
  - x1 = [4,7,6,4, 11,9,7,7], x1′ = [4,7,6,4, 3,6,4,4]
  - y1 = [11,0,11,9, 7,9,11,11], y1′ = [11,0,2,0, 11,3,4,4]
  - X = x1 x1′ y1 y1′ x1 x1′ y1 y1′.
- **Probes, as in RULE_phi_check, seed 11:**
  - for each tune: its retrograde, three re-dealings of its 4-note bars, 6 wrong notes, and random notes in its key;
  - shared by both: a vamp [7,11,2,11, 0,4,2,11] ×8, and v1 ×8.

## Expectations, before the run
- **E1, order:** each tune reads above its retrograde and above each of its three re-dealings (all four, on both tunes).
- **E2:** wrong notes and random notes read below the tune.
- **E3:** the vamp and v1 ×8 read below the tune.

## Verdict
- **If E1 to E3 hold on both tunes,** U is the third form that reads order on made-up tunes. EQUATIONS then rebuilds part 2 on it, joined to J as a term of one quantity, which part 2 must then derive. **Only on made-up tunes,** until test songs read it.
- **If E1 fails,** order is posted as the set's open problem, with the three failures.
- No change to U, the closes or the probes after the run.
