# 749.264, the melisma share drawn by the lyric's syllable rate, and the density read as sung: the form and marks, before any code or run

28 November 2026, 14:24 ET. Ordered by the songwriting session (13:07, 14:00, 14:17 ET). Counts behind it: RESULT_count_dense_fast (not tempo), RESULT_melisma_by_rate (share against syllables a second, Spearman -0.409 on 198 of 848's songs), RESULT_bars_with_a_note (a two-bar slot is never silent), RESULT_count_4 with the ruling 749.268.

## The form (two switches, both unset by default; nothing moves where they are unset)
**LUTHIER_MELISMA_RATE=1, outside 4/4 only in this trial:**
1. The plan works out the lyric's syllable rate at its slots, before 749.243's step: the median over sung lines of syllables over the slot's seconds (slot bars times the bar's seconds at the lyric's tempo).
2. The rate picks a third of 848's own songs (cuts at 1.76 and 2.17 syllables a second), and 848 draws the song's share from that third's quartiles with its own chances (.25, .5, .25) and its own draw (the same seeded draw, so only the three values change): slow 6.0, 13.4, 21.9; middle 4.9, 8.8, 16.8; fast 1.6, 4.4, 7.4.
3. 749.243's step (where LUTHIER_SECTION_DENSITY is set) reads a section's syllables times one plus the share drawn, against the table's 75th, with no new weight.
The record's spec carries the rate, the third and the three values.

**LUTHIER_MELISMA_3_4=1 (749.268, as ruled 14:00):** in 3/4 the base quartiles are (3.8, 11.3, 16.7). *How the two combine, as asked:* 749.268's factor at each quartile (1, 11.3/8.6, 16.7/16.2) multiplies the third's quartile at the same place. So in 3/4 with both set: slow 6.0, 17.6, 22.6; middle 4.9, 11.6, 17.3; fast 1.6, 5.8, 7.6 (rounded to one place).

**Known and said:** the songs' rate was measured from a line's first syllable to its last note's end; the plan's is over the whole slot, so on padded four-bar slots it reads slower than the songs' measure, and so draws more melismas, not fewer. On a dense lyric (two-bar slots) the two agree. The result prints both rates for each pick.

## The package
RESULT_261's, with LUTHIER_MELISMA_RATE=1 and LUTHIER_MELISMA_3_4=1 added.

## Marks
0. Unset: songs 54, 55, 52 and song 53's Essen arm byte for byte; room files.
1. **Seen seed 13 first, committed alone:** both seen lyrics (song 55's and song 49's words) and song 49's words at 180, read and posted before any fresh seed. No fit is made on it: the form's numbers are all above.
2. **Fresh seeds 16, 17, 18, the bar for ready as it stands, K2 on the table's denominator (749.267):** every figure mark on the pool's median; the six-mark share 76.2 or more; no pick with a leap past an octave; every pick in the voice. On **song 55's words, song 49's words, and song 49's words at 180**: nine pools. Met only if all nine pass.
3. Printed beside, deciding nothing: each run's rate (plan's and as sung), third, share drawn, bars added by 749.243's step, second notes, K2 both ways.
Song 68 is not run by me. If the marks are met, the songwriting session may read its copy again as a description.

## What I expect
Song 55's and song 49's words pass at all three seeds (they did without the form, and the form mostly changes which share is drawn). Song 49's words at 180 I have never run: I lean to a pass, with K6 the mark most at risk. If it misses I say which mark and count the cause before proposing anything.
