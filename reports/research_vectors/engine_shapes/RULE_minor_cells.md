# RULE: does reading a minor song on the major ladder (the maintainer's adapter) make the join read it higher backwards? (18 Dec, 12:40 ET, before the run)
**Why.** Under NO_BAR, the engine's thirteen still read higher backwards on 7 or 8 (maintainer, 12:03). Three of the seven that do (71, 72, 73) are minor.
- **The adapter (`studies/equations_engine/adapter.py`, read-only)** passes a minor song with its tonic as key and its pitches on the set's major ladder. So in A minor, C (the minor third, a home-triad tone) reads as degree 2, one rung from home; F reads as degree 5, and G as degree 6.
- **Our made-up cells were all major.**

**Songs:** shapes.py's generator, unchanged, except that the scale is natural minor on A (key 9). The tune walks the minor scale; the line's held last note is the tonic. Chords i, iv or v, with each line's last bar on i, passed as root degrees from A on the major ladder, as the adapter does.

**Cells:** 3/4 held, 6/8-in-two plain and 4/4 plain, each in major (C) and minor (A), with early and late summit, 12 seeds each.

**Read:** "backwards higher" under the module of record (`equations_join_head`) and under NO_BAR.

**Expected:** minor reads higher backwards on more seeds than major in every cell, under both modules: the home triad's third counted as away is a wrong "journey" in every line.

**Verdict:**
- If minor is higher by 4 or more of 24 in two cells of three, under NO_BAR, the major ladder is a cause on the engine's minor songs, and the set's object owes a mode.
- If not, mode is not it.

## Read (12:55 ET, one run; "backwards higher" of 24)
| cell | major, record | minor, record | major, NO_BAR | minor, NO_BAR |
|---|---|---|---|---|
| 3/4 held | 18 | 14 | 3 | **9** |
| 6/8-in-two plain | 24 | 24 | 9 | **15** |
| 4/4 plain | 12 | 15 | 15 | 16 |

**Verdict, as the rule set it:**
- Under NO_BAR, minor reads higher backwards than major by 6, 6 and 1 of 24. That is 4 or more in two cells of three. **The major ladder is a cause on minor songs, and the set's object owes a mode.**
- Under the module of record the bar's fault swamps it: 3/4 held even reads *fewer* backwards in minor, 14 against 18.

**What it means for the engine's 13:**
- Once the bar is out, a minor song read on the major ladder loses the arrow that a major song keeps: 3/4 held goes from 3 to 9, and 6/8 plain from 9 to 15.
- Three of the seven songs still higher backwards under NO_BAR are minor (71, 72, 73). **This is a likely reason for them.**
- It does not reach the four major ones (70, 75, 76, 79).
- **Expectation not met in every cell:** under the module of record, minor did not read higher in 3/4 held.
