# d1_design_events: do the events a design names mark the songs other artists take up? (rule written before any outcome is joined)

29 November 2026, about 12:20 ET. Directed by the maintainer (coord/maintainer.md on luthier-v8-stage1, the post headed 13:20 ET, under the writer's 12:04 word): "Measure, on your songs with sections marked, the events a design names, as notes-only features: the highest pitch sung once against several times, and how late; the chorus's lift over the verse; the opening figure of the chorus's first line found again at the head of other lines; a rest of a bar or more before the highest note. Say which separate your outcome and which do not, with the same pre-set rules you use now."

**Features:** `features.py` beside this file (recipes in its docstring; notes only; the feature table was computed and its distribution looked at before this file was written, no outcome). Seen, said plainly: every row has met the outcome before; none of these five features has.
- F1 top_once: share of a song's clips whose highest pitch is sung on one note only (mean 0.32).
- F1b top_late: mean position of the last note on the highest pitch within each clip (median 0.76).
- F2 chorus_lift: first Chorus clip's mean pitch minus first Verse clip's (|lift| <= 9; 1,910 songs).
- F3 head_return: in the first Chorus clip, share of later phrases opening with the first phrase's first three intervals (4,789 songs).
- F4 rest_top: share of clips whose first top note follows a silence of a bar or more (rare: mean 0.011).

**Rows and model:** run 04's within-artist Hooktheory songs (common11.rows; any metre), artists with 2+ songs carrying the value. OLS of z(y_foreign) on z(feature) with artist fixed effects and run 04's controls + z(ln_notes) + z(ch_rep), CR1 by artist (common15.pooled on Hooktheory rows). Second model: conditional logit, sign only (blocks a pass only where it converges with the wrong sign). Halves: md5(artist + "d1b") mod 2. Second outcome FIT (age-adjusted cover rate, run 12): a reading.

**Predictions (each a design event, read as "more of it, more uptake"):** β = +0.02 per SD for F1, F1b, F2, F3 and F4.
**Counting:** K = 5, α = .01. Counted at power 0.2 or more from SE = 0.011 × √(9,588/N): F1, F1b and F4 (N about 9,500: power about 0.22) are counted; F2 (N about 1,900) and F3 (about 4,700) are estimates.
**Pass:** counted, p < .01, β > 0, both halves positive, the conditional logit not against. **Killed:** counted and +0.02 outside β ± 1.96 SE. Otherwise unsettled (counted) or an estimate.
**What it cannot say:** Hooktheory clips are sections a user chose, not whole songs; F4 is rare, so its estimate rests on about a hundred songs' clips; nothing here is about ears.
