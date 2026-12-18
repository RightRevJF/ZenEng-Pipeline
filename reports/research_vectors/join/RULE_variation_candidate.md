# RULE for the candidate `held_head.py` (VARIATION.md), written 18 Dec 05:50 ET. Not to be run until the formulas window says yes; test songs read it first.
**The join, two ways:** as refrozen (7c6fc5e2, LISTENER = held.phi), and the same with LISTENER = held_head.phi. Nothing else differs.

**Songs:** the solver's songs, `equations.write`, A B A B and A A B A, seeds 1 to 10; and test songs' probes.

**Changes:**
- **P1:** in every second hearing of each held unit, the highest note after its first 4 notes is raised by one step of the scale.
- **P2:** the same raise, made instead on the highest note within the first 4.
- **P3:** test songs' riff with one changing note, as a percentile among made-up songs.

**Expected:**
- **P1:** under the candidate, Q rises on 0.6 or more; under held.py it rises on fewer.
- **P2:** falls on 0.6 or more under both.
- **P3:** under the 20th percentile under both.
- **And nothing else the join read is lost:** under the candidate, F2 and A1 are still lowered on 0.9 and 0.65 or more, and damage on 0.85 or more.

**False if:** P1 under the candidate is no better than under held.py. Or the candidate loses F2, A1 or damage by more than 0.05.
