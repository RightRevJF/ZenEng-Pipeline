# 749.282: a line sung again takes a rhythm of its own (rule file, before code)

From `RESULT_281_variety.md`: where a later verse keeps its syllable counts, each line sung again takes its source's notes unchanged, so the verse is the first verse again and the new words sit on a rhythm placed for other words. The outside raters marked both.

## The form (trial, off unless LUTHIER_AGAIN_OWN=1; not 4/4)

A line sung again whose syllable count equals its source's note count keeps the source's pitches in order and takes its onsets from the 749.278 placement formula for its own syllables (every placement on the eighths of its room, drawn in proportion to e^F). No table of songs is read. Where the counts differ, or the formula has no placement, the stock `again()` stands. A copied line (the words return, as in a chorus) is untouched.

## Marks (seen lyrics 70, 76, 77; each song's package plus the switch; fixed now)

1. Each song is written and its pool is not empty.
2. V (`read_281_variety.py`) >= 0.35 on each. (Package: 0.131, 0.083, 0.181. The nines: 0.53 to 0.76. I do not expect this one form to reach the nines; 0.35 is what I expect of it and it is a miss below that.)
3. Verse 2's bars equal to verse 1's: at most half.
4. Stressed syllables that begin on a beat, in verses after the first: not below the package's share on any lyric.
5. Unset: songs 54, 55, 52 and lyric 53 byte-equal as before.

A miss is recorded as a miss. Nothing is made a default by this file.
