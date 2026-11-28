# The melisma share against the syllable rate, on 848's own source: the rule, before any code or run

28 November 2026, 14:18 ET. Proposed 14:1x ET from the world-music branch's pass 5 (melisma grows as tempo falls; read there through a summary). No answer yet from the songwriting session; it is a count on allowed 4/4 data already used for 848 (CoCoPops Billboard, CC BY-NC 4.0, outside the repository, derived counts only), it changes nothing, and the writer has asked for results on 3/4, so I make it and say so. It decides only what 749.264's rule file proposes.

**What is counted.** The 214 Billboard songs, read as `studies/words/parse_words.py` reads them (the first melody spine and its words; a syllable's later notes marked "_"). Notes under a 4/4 signature only.
- A song's **melisma share**: syllables on two or more notes, in a hundred syllables (848's figure; the check: the songs' quartiles come out 3.8, 8.6, 16.2 or within 0.5 of each, else the count is void).
- A song's **seconds a quarter**: from the file's own timestamps (given at line starts): the median, over neighbouring stamped lines, of seconds apart over quarters apart.
- A song's **syllable rate**: the median over its lines (a line: from one "newline" to the next; at least four syllables) of syllables over the seconds from the line's first syllable to the end of its last.
- Beside, deciding nothing: syllables a bar (median over bars that hold a syllable), and seconds a bar.
Songs with fewer than 50 syllables, fewer than five lines or no usable timestamps are left out; at least 150 songs must remain or there is no reading.

**Marks.**
1. Spearman's rank correlation of share against syllable rate. **At or below -0.20: the share hangs on the rate.** Above -0.20: it does not, and 749.264 goes ahead as described (with 749.268's switch).
2. If mark 1 is met: the songs are cut in three by rate, and each third's quartiles of share are printed. These would be what 749.264's form draws from by the lyric's own rate (syllables a second at the plan's slots). Only a proposal: the form is the songwriting session's to rule.
3. Printed beside: the same correlation against syllables a bar and against seconds a bar, so it can be seen whether the rate, the density or the tempo carries it.

## What I expect
A correlation near -0.3: faster-worded songs stretch fewer syllables. I have the Jingju report and song 68 behind that, and no count.
