# SUPPORT: the rule before any reading (songwriting session, 9 Dec 2026)

**Asked by:** the maintainer, 20:18. "The support term, rule file first: what a thin bed lacks (rule 1's 4 to 8 attacks a bar under the voice is the plain candidate; check it puts the original above V4 and say if not)."

**SUPPORT** (`oh_measures.support`, docstring) is the share of the voice's sung bars in which the pitched accompaniment makes 4 attacks or more. Drums, percussion and harmony voices are left out.

**Read before this commit:** nothing.

**Tests, declared now:**
1. **The named case:** the original reads above V4. **Predicted:** yes, by a clear margin, because V4's piano plays about half the original's attacks in the verses (RESULT_v4.md).
2. **The floor, k8a only** (a held chord a bar), 14 pairs, a first try. Ties count against. Pass at 0.75 with p < 0.005; out below 0.60. **Predicted:** 12/14 or better. Strength 1 touches every other section only, so its drop is smaller. k8b keeps the attack count, so it is out of scope.
3. **A reading, no verdict:** the seven songs' values. **Expected:** the nines high. Song 70's chord part strums 2 to 4 a bar and its bass about 3, so it may read high too. Song 76's chords plus bass make 4.0 a bar, on the line. SUPPORT is a floor for a bed, not a judge.
