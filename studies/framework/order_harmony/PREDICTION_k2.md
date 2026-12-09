# The order of sections (k2): TURN_SALIENCE and NEWNESS_SHAPE, the rule before any copy is read (songwriting session, 9 Dec 2026)

**Asked by:** the maintainer, 18:46. "A section order is right when each section's entry is prepared and the largest change falls at the turn. Research vectors' TURN_SALIENCE and NEWNESS_SHAPE read exactly that; songwriting, try both on the k2 copies, rule file first." These are research vectors' recipes, written into code as their tables give them (vector 66 T1; vector 68 M3). Where a recipe needed a choice of mine on a record with parts, the choice is named below.

**Read before this commit:** the seven originals' section lists only. Neither measure has been computed on any original or copy.

## The two measures (`k2_measures.py`)

- **TURN_SALIENCE** (vector 66, T1). Boundaries are the starts of the sung sections. At each boundary, the change from the 4 bars before to the 4 bars after is read on five axes:
  - the median sung pitch, as an absolute difference in semitones;
  - the voice's onsets per bar, as the absolute log ratio;
  - the mode, 1 if the key in force changes between major and minor;
  - the parts: the Jaccard distance between the sets of parts sounding before and after. This stands in for vector 64's layer change.
  - the chord step: the distance on the circle of fifths between the last chord before and the first chord after, plus the pitch classes the second chord adds. This is a stand-in for Lerdahl's distance, coarser than T3.

  Each axis is z-scored across the song's boundaries, and the salience is their sum. **The turn** is the first section of bridge kind (song 52's Bridge, song 70's Bridge, the Gardener's "The Name"); where a song has none, the last refrain (songs 54 and 55). Song 76 has neither, so it gets no reading. The value is 1/rank of the turn among the boundaries, so 1 means the largest change in the song.
- **NEWNESS_SHAPE** (vector 68, M3). Each bar's newness is 1 minus its greatest similarity to any earlier bar within 64 bars. The similarity is the Jaccard overlap of the bar's events:
  - for the voice, its onset place in the bar, its pitch class from the tonic, and its length;
  - for each part, the part's name, its onset place, and its pitch classes from the tonic.

  Bars with no events are left out. The mean is taken by tenth of the song. **The reading judged is LATE_NOVELTY,** the highest of the tenths 6 to 9 (vector 68's "late novelty"; its direction is stated there in advance: "a late-novelty bump present"). FLOOR (the mean of tenths 8 to 10) and EARLY_REPEAT (the mean of tenths 1 to 5 against 6 to 10) are reported as readings, not judged.

## The rule

- **Scope:** k2 only, 14 pairs. TURN_SALIENCE is read on the 12 pairs of the six songs that have a turn.
- **Reading a pair:** right when the song reads strictly above its copy; ties count against.
- **Verdicts:** pass at a share of 0.75 or more with a one-sided binomial at p < 0.025 (K = 2); out below 0.60.
- Both are also read on every other kind, as information only, with no verdict.

## Predictions

- **TURN_SALIENCE: unsettled.** I don't know that our songs place their largest change at the turn; nothing has measured it. Songs 54 and 55 turn at their last chorus, which may be no change at all after a verse.
- **LATE_NOVELTY:** right where a bridge sits late (songs 52 and 70, the Gardener's two versions), because a shuffle can pull the bridge forward. Wrong or tied where there is no bridge (54, 55, 76), because a shuffle can push the first chorus late and make the copy's late tenths newer. **Overall unsettled, about 0.5.**
- If both fail, the order of sections is not read by either recipe as written, and k2 stays the open gap.
