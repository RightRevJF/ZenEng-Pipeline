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
