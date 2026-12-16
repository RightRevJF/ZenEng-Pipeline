# Rule file: FRAMEWORK prediction P-c, where returns vary (written 16 Dec, before any reading; (ii) mended the same night after test songs' L10 check, 00:43, still before any reading)

**Mantra: engine checked** (FRAMEWORK v18's P-c; test songs' AA; FORMULAS v5's L10; the paper's Window 120, which already holds that a return's change sits at its end: that is **not** read here as a prediction); **goal** (test the two routes that give variation a worth: (i) past n*, (ii) a mark where the continuation differs); **mathematics first** (written before any record is read; it reads held records, not a judge).

- **Data:** CoCoPops, the bench's 77 records. No new corpus.
- **A return:** a sung line whose words (lower-cased, punctuation stripped) equal those of an earlier line in the same song. Its **source** is the first line with those words. Its **hearing number** h is 2, 3, … in order.
- **Exact or varied:** a return is **exact** if its intervals and its duration ratios equal its source's, note for note. Otherwise it is **varied**.
  - **Changed notes:** counted only where the return and its source have the same number of notes, as the count of positions where the interval into the note or its duration ratio differs.
  - Returns whose note count differs from the source's are **varied**, but are left out of the changed-note readings, and their number is printed.

## (i) Route AA: varied returns come later
- **Per song with at least 2 exact and 2 varied returns:** D_i = mean h of varied returns − mean h of exact returns.
- **Test:** one-sided sign test on D_i across songs at α = 0.05; zeros dropped and counted.
  - **Pass:** median D_i > 0 and p < 0.05.
  - **Kill (test songs' AA):** median D_i ≤ 0.
  - Otherwise unsettled.
- **Power:** fewer than 20 qualifying songs is under power, and no pass.

## (ii) Route L10: a mark, only where nothing else tells which hearing this is (mended after test songs, 00:43)
- **Test songs is right:** the verse just sung already tells a listener which refrain this is, and a bridge (heard once) tells that the refrain after it is the last. So by L10's own exception, and by F5 (a mark keeps the next arrival known only where nothing else does), **a mark is needed only between adjacent identical units:** a line sung twice in a row, or a chorus followed directly by its repeat.
- **(ii-a) Adjacency, the read of record.**
  - A return is **adjacent** if it directly follows its source's previous hearing, with no other sung line between.
  - A **varied ending:** the return's last two notes differ from its source's last two, in interval or duration ratio. This is read only where note counts are equal.
  - **Position held by matching (mended 16 Dec, 01:2x, after test songs 01:15, before any reading):** h ≥ 3 alone does not hold position apart, since adjacent returns may sit at higher h.
    - Within each song, returns (h ≥ 2) are grouped by hearing number h.
    - At each h that has both adjacent and non-adjacent returns: the difference in the share with a varied ending (adjacent minus non-adjacent), weighted by the smaller of the two counts at that h.
    - **A_i** = the weighted mean of those differences over the song's matched h.
    - A song needs at least 2 adjacent and 2 non-adjacent returns at matched h.
    - **Printed beside:** each song's mean h for its adjacent and its non-adjacent returns, matched and unmatched.
  - **Test:** one-sided sign test on A_i at α = 0.05; zeros dropped and counted.
    - **Pass:** median A_i > 0 and p < 0.05.
    - **Kill:** median A_i ≤ 0.
    - Otherwise unsettled.
  - **Power:** fewer than 20 qualifying songs is under power, and no pass.
- **(ii-c) The mark does not grow with the line,** unchanged. Over varied returns with the same note count as their source: Spearman of the changed share (changed ÷ notes) against the line's note count. **Kill:** that correlation is ≥ 0.
- **(ii-b), the last differs most, is printed beside, not read:** under the mend, the last refrain needs a mark only where it directly follows another, so (ii-b) is no longer the law's prediction.

## Where the routes part (printed beside, not read for a verdict)
- Among varied returns in the last third of the song's hearings, the share whose changes reach the line's first half. Route (i) allows it; route (ii) says the change sits at the end.

## What each outcome withdraws
- **(i) killed:** route AA's account of variation (past n*) is withdrawn; RETURN_KEPT keeps only route (ii).
- **(ii-a) or (ii-c) killed:** the mark account (L10 in both pages) is withdrawn at the line scale. FORMULAS L10 and FRAMEWORK's F5 route fall together.
- **All three killed:** v17's gap returns, stated as a gap.
