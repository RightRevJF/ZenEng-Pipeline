# Round 1, the Listener: three numeric laws (stated before looking at any pop distributions)

**Law 1. A phrase lasts one breath (seconds; notes only).**
Find phrase breaks where there is a silence of at least 0.3 s or where a note runs 1.5 times the song's mean length or more, then is followed by a new start. The median phrase lasts **4.8 s ± 1.0** (inside the 3.5-6.5 s breath band) and **at most 5% of phrases run past 9 s** (the breath cap). The median does not move with tempo: slow and fast songs, split at the median BPM, differ by under 1 s, because breath is counted in seconds, not beats. Hits: **on the value.** They are sung by a crowd, so they keep to the Western 4.5 s.
Kill: the median falls outside 3.5-6.5 s, or more than 10% of phrases run past 9 s, or the phrase length scales with the beat (tempo split gap over 1.5 s).

**Law 2. Total information has a sweet spot (bits; tested on uptake, an inverted U).**
For each section (chorus or verse) compute T = H(chroma, duration) x the length left after stripping repeated runs. Working memory holds about 4 chunks of 7±2 items. At about 3.5 bits per note, a section that can be learned from one hearing holds about 25-35 new notes, which comes to roughly 100 bits. The folk band is 80-144 bits, with a geometric middle of 107. Location: **T* = 100 bits, tolerance ±25.** Hits: **inside the band, on its low side** (median section 70-100 bits, between the child band and the folk band), because a hit has to be learned in one hearing. Within an artist, distance from T* (|log(T/100)|, standardized) predicts lower uptake: **β = -0.04 ± 0.03 log-odds per SD.** Add a squared term to test the inverted U; the peak should fall between 75 and 130 bits.
Kill: the sign is zero or positive on the held-out third, or the fitted peak falls outside 60-160 bits, or uptake rises steadily with T (that would mean more information is simply better).

**Law 3. Rhythm runs on a few simple ratios (count; notes only, free of key and metre).**
Across adjacent notes, **at least 86% of duration ratios round to 1:1, 2:1 or 3:1** (either order, ±15% tolerance on the seconds). **Four or fewer distinct durations cover at least 90% of a melody's notes.** **Rhythm repeats more than pitch**, by **20 ± 10 points** of repetition fraction (71 vs 51). Hits: **inside, meaning simpler.** I expect 1:1 alone above 55%, because pop sets syllables on an even grid, and rhythm repetition near 75-80%.
Kill: simple ratios fall below 80%, or more than 25% of songs need 5 or more durations to cover 90% of their notes, or rhythm repetition is not above pitch repetition in at least 70% of songs.

Note: the Lakh skyline and quantization will push Law 3 toward the simple ratios. Read Law 3 on Hooktheory first, and treat Lakh only as a replication.
