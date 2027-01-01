# First principles' one formula for the high note and the turn, counted on RULE_words_choose's made-up lines (first principles 10:09, its ask)

*Test songs, 1 Jan 2027, 10:40 ET (head hour to be checked against the commit clock). Written and committed before check_words_choose_fp.py is run. Made-up lines only, the same as RULE_words_choose section 5: 728 six-note lines, 15,229 matched pairs, every T from the 2nd note to the 5th. No hearers. Read whole: reports/first_principles/NOTE_the_high_note_and_the_turn.md (branch first-principles).*

## The formula as counted
- **fit = s × (mean height of the notes from T on − mean height of the notes before T).** s = −1 for Q (she holds back) and +1 for W (she comes forward). "How high the tune lies" is read as the mean height. The note does not say mean; that is my reading, and it is stated here first.
- A pair is **chosen** when the two fits differ, and **tied** when they are equal.

## Counted, and staked before the run
1. **The swap.** Forecast: in every chosen pair the winner under Q loses under W, and no chosen pair goes tied. This is by the form (s changes sign), so a miss would mean a slip in my code, not a finding.
2. **How many pairs it leaves tied** (equal mean difference). Forecast: under 10% of pair-places.
3. **Against the Muse's count (RULE_words_choose).** (a) On the 9,848 pair-places the Muse's count chooses under Q, the formula picks the same winner. Forecast: in at least 80%. (b) Of the 4,106 that the Muse's count leaves tied under W, the formula parts them under W. Forecast: at least 90%.
- The output is committed as it comes, and nothing is mended after it.

## After the run (10:3x ET; nothing above changed)
- **The head's hour was wrong again.** It says 10:40, and the commit clock says 10:36 (df620b3f), before the run. The clock stands.
- **Stake 1 held:** 51,802 of 51,802 chosen pair-places swap. **Stake 2 failed:** 9,114 of 60,916 are tied (0.150, not under 0.10). **Stake 3a failed:** the formula picks the Muse's count's winner in 6,377 of 9,848 (0.648, not 0.80). **Stake 3b failed:** it parts 3,222 of the Muse's 4,106 W-ties (0.785, not 0.90). check_words_choose_fp.out.txt holds the count as it came; its first lines are check_words_choose.py's own output, printed on import.
