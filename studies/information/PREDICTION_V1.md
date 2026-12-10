# V1: the load at the places where the writer's ear chose (maintainer, 10 Dec 2026, 16:28 ET). RULE FIRST; no P1 record has been read by this code.

Theory: `coord/THEORY_information_in_time.md`. Tool: `load.py` (this commit). Data: `studies/ears_to_notes/P1/PLACES.json` (11 pairs with both sides as records and the place the chooser named).

**How the load is computed here (fixed now).** Units: bits a beat (the P1 records carry no tempo), in windows one bar long stepping a beat, only windows in which the voice sings.
- **Pitch:** each note as (scale degree, interval); P = half the engine's long-term model (`lib/pop/pop_ppm.pkl`) and half a model of this song so far (same form, learning note by note).
- **Rhythm:** each note as (time since the last note, place in the beat); P = half a model of this song so far (order 2) and half a flat chance of 1 in 32.
- **Harmony:** each chord as (root against the tonic, major or minor); P = half this song so far (order 1) and half 1 in 24.
- **Words:** each word once, at its stressed syllable; P = half its frequency in English (`wordfreq`) and half this song so far (the word after the word before). A line sung again therefore carries few bits.
- **Parts:** left out of V1 (P1's records hold the voice and chords only). Said now, so no one reads V1 as a test of the parts.
**The band (provisional, set away from P1):** the 5th and 95th percentiles of the load over the sung windows of the three rated nines (songs 52, 54, 55; none is in P1). Research vectors is asked for the listener's constants; when they come the band is re-set from them and V1 re-read.

**Readings at each pair's place, each side at its own bars.**
- **OUT_OF_BAND (law 1):** the mean distance of the place's windows outside the band, below or above. Right when the set-aside side is further out than the kept side. A tie counts against.
- **TIME_FOR_WORD (law 2):** the share of the place's lines in which the word with the most bits sits on a note at least as long as the line's median note. Right when the kept side is higher.
**Rule.** 11 pairs (two share a kept side with another; said, not corrected for). A reading passes at 9 or more right, is out at 6 or fewer, else unsettled.
**Predictions.** OUT_OF_BAND: about 7 of 11, unsettled. Right on the chants (51, 49, 49b) and on 45; wrong or tied on song 29's two pairs, whose fault is law 4 across sections and cannot show in one-bar windows; unsure on 25, 43, 60, 32. TIME_FOR_WORD: about 6 of 11; right on 25, 45 and 29's seed.
**If it fails:** the theory is not rescued by changing the windows after the fact. A failure is reported with which pairs and why, and the law or the tool is amended in the open.
