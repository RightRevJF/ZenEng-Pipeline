# Round 2, the Inventor

**I accept** these points:
- The within-artist claim is restated per SD, with joint_rep3, log note count and source held.
- Snapping to the scale may help ±1 restorations within artist.
- O2 becomes notes-only.
- O3's unweighted share restored is repetition, so O3 becomes notes-only.

**I contest** two points:
- O1 was never meant as the lead. Being far from unison_share is its point.
- Its gap over the engine survives with I1 and repetition held (+7.8 points). Both sources are on the scale, so snapping cannot explain that gap.

**O1, the counted prediction.** Fit z(O1 song score) within artist on z(y_foreign). The coefficient is **+0.015 per SD** (positive), with the controls above. It is killed if +0.015 lies outside β ± 1.96 SE. I keep it small because peak_o3 gave +0.007.

```
Hooktheory: each 4/4 clip with >= 24 notes, its first 60 notes -> O1 percentile; song = mean over scored clips
Lakh: skyline cut into consecutive 32-beat (8-bar) windows from the first note; windows with >= 24 notes,
      first 60 notes each, at most the first 8 windows -> O1 percentile; song = mean over windows
O1 = att(p, [0,-1,1,-2,2]) percentile over edits ±1, ±2 (experiments/peak17/pilot2.py)
```
