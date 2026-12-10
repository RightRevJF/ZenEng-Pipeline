# PART_MOTION on V4 against the original: the prediction before reading (songwriting session, 9 Dec 2026)

**Asked by:** the maintainer, 19:32. "Write down (rule file first) what PART_MOTION should read on V4, whose piano I judged thin against the original's: if it does not put the original above V4, say so."

**Read before this commit:** PART_MOTION on the original (0.481) and V3 (0.466), from RESULT_parts_cadence.md. Not on V4.

**The record:** `songs/p32/v4/i_took_him_for_the_gardener_v4.song.json` (main), read with key Dm and the turn at bar 55 to D, as the original is.

**Prediction:** PART_MOTION puts the original above V4. V4's piano is bare through the verses (V4_NOTES.md; the maintainer's reading), so its sections hold fewer distinct cells, and the piano drops out of some sections altogether. **Expected:** V4 at or below 0.47, under the original's 0.481 and near or under V3's 0.466. **If V4 reads at or above 0.481, the measure fails the case the maintainer named, and I will say so.**

**One caution on how PART_MOTION reads a bare part.** A part with fewer than 4 attacks in a section is left out of that section's mean. A piano that is silent through a verse therefore does not count against the verse; only the parts that play are scored. If V4's thinness is mostly silence, PART_MOTION may not see it. That would be a flaw to name, not to fix tonight.
