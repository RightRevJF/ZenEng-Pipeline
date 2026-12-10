# CADENCE rewritten as motion into home: the rule before any reading (songwriting session, 9 Dec 2026)

**Why:** CADENCE read 0.23 on the floor, backwards, because it credited ending on the home chord and a tonic-throughout copy always ends there (RESULT.md). The maintainer, 18:46: CADENCE stays out until rewritten. **CADENCE_ARRIVAL** (`oh_measures.cadence_arrival`, docstring) is the share of sung lines that close with a prepared arrival. The chord under the line's last note has the tonic as root. The last different chord before it, within two bars, is V, IV, vii or bVII. The last note is a tone of the home triad. With no motion into home, the line scores 0. Read per line, not per section, because our verses mostly close open (RESULT.md) and lines carry more of the closes.

**Read before this commit:** nothing. Not on the originals, not on any copy.

**Rule (as in PREDICTION.md):** the scope is k1, k6, k9a and k9b (56 pairs). A pair reads right when the song is strictly above its copy, and ties count against. Pass at 0.75 or more with a one-sided binomial at p < 0.005. Out below 0.60.

**Prediction:**
- k9a passes near 14 of 14, since the copy has no motion into home at all;
- k9b is about 0.7, since a shuffle can make an arrival by chance;
- k6 is about 0.6, since a random tune lands on a home tone a third of the time;
- k1 is about 0.6;
- overall it is unsettled, about 0.7;
- song 76 is likely 0 against 0, a tie, since its lines close on F.
