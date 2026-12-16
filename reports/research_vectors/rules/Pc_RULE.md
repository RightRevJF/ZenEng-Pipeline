# Rule file: FRAMEWORK prediction P-c, where returns vary (written 16 Dec, before any reading)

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

## (ii) Route L10: a mark, where the continuation differs, and no bigger with length
- **(ii-b) The last differs most.** For each line with 3 or more hearings and the same note count throughout: is the hearing with the most changed notes the last hearing? (Ties go against the prediction.)
  - Chance is 1/(number of returns) for each line.
  - **Test:** the count of lines where the last differs most, against the sum of their chances: one-sided exact Poisson-binomial at α = 0.05.
  - **Kill:** the count at or below its chance expectation.
- **(ii-c) The mark does not grow with the line.** Over varied returns with the same note count as their source: the Spearman correlation between the number of changed notes and the line's note count.
  - **Prediction:** ρ near zero, while the changed **share** (changed ÷ notes) falls with length.
  - **Kill:** the changed share does not fall with length (Spearman of share against note count ≥ 0). That would mean the change is in proportion to the line: variation for its own sake, not a mark.
- **Power:** fewer than 30 qualifying lines (ii-b) or 60 varied returns (ii-c) is under power, and no pass.

## Where the routes part (printed beside, not read for a verdict)
- Among varied returns in the last third of the song's hearings, the share whose changes reach the line's first half. Route (i) allows it; route (ii) says the change sits at the end.

## What each outcome withdraws
- **(i) killed:** route AA's account of variation (past n*) is withdrawn; RETURN_KEPT keeps only route (ii).
- **(ii-b) or (ii-c) killed:** the mark account (L10 in both pages) is withdrawn at the line scale. FORMULAS L10 and FRAMEWORK's F5 route fall together.
- **All three killed:** v17's gap returns, stated as a gap.
