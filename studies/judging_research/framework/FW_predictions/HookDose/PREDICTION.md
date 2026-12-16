# The hook law in dose form (FORMULAS §8.4), as judging research reads it (rule mapping; judging research, 16 Dec 2026, 10:17 pass)

**Mantra: engine checked** (`reports/formulas/rules/HOOK_DOSE_RULE.md` on formulas at **44544cca**, the OTHER lines of record; the maintainer's 09:05 order, second); **goal** (read on held records the one term FORMULAS has and FRAMEWORK does not); **mathematics first** (this file and `hook.py` committed and pushed before any leap share, surprise or ρ is computed; `--run` refuses otherwise).

**Already seen:** this window's dry count (`dry.json`): 77 songs, all labelled; 3,524 lines with words; 1,820 units, 517 under 5 notes; kept: OTHER 935 (h = 1: 849, 2: 72, 3: 9, 4 to 6: 5), CHORUS 368; 40 units straddle the groups; **37 songs qualify on the OTHER lines** (4 units, 2 values of h). P-c read these records' returns (exact or varied, by position); no line's leap share has been read.

## The rule, clause by clause
| HOOK_DOSE_RULE.md clause | How it is read here |
|---|---|
| The bench's CoCoPops records, the lead vocal line | `bench_ok` (pab.py's loader; clone 0958afa6, outside the repository; CC BY-NC 4.0); sung notes by pab's rule. |
| Lines and returns as P-c read them | P-c's lines exactly (pab lyric lines, cut at section labels, a pickup joined to the line it leads into); a line without words is not a line. |
| Distinct lines by P-c's matching; h = the number of times sung exactly, itself counted, capped at 6; confound 3: a tune returning with new words and with the same words both count in h | The rule asks for both P-c's word matching and tune returns with new words, so **a unit is a class of lines joined when they carry the same words (P-c's matching) or the same tune exactly (P-c's exact: intervals and duration ratios note for note).** Its source is its first hearing. **h = the hearings whose tune is the source's exactly, whatever their words, source counted, capped at 6.** Each unit counted once. |
| Groups from section labels only: CHORUS (chorus or refrain), OTHER; no labels, dropped | A unit's group is its source's section. Units whose hearings straddle groups are counted (40) and kept with their source's group. No record lacks labels. |
| Fewer than 5 notes dropped | The source's note count, after joining. |
| Bold of record: share of moves of 5 semitones or more over all moves (repeat = 0); not the move into the first note | As written, on the source's notes. |
| Per song, OTHER lines only: Spearman ρ of h and leap share, at least 4 units and 2 values of h | As written. **If every unit has the same leap share, ρ is 0** (no relation; a zero, left out of the sign test and counted). |
| Sign test on ρ, zeros out, one-sided ρ > 0, α .05; under 20 non-zero songs, no pass | As written. |
| Rising / flat (positives within 40% to 60%) / falling; kill by the letter: positives ≤ negatives at 20 or more; under 20, unsettled | As written. A level count (positives = negatives) at 20 or more is the kill by the letter. Between 60% and the pass, unsettled. |
| Confound 2: a kill on the exact count with a pass on the near count is unsettled | Applied in code. The near count = the unit's whole class (exact and varied returns together, by P-c's matching), capped at 6. |
| Q3: if the mean surprise rises where the leap share is flat, unsettled | Applied in code: "rises" read as the same sign test passing (p < .05, 20 non-zero songs). |
| Beside: step between groups | Per song (both groups present): mean CHORUS leap share minus mean OTHER; songs each way; two-sided sign test printed. |
| Beside: CHORUS read the same way, whole and with each song's most-heard line left out | As written; the most-heard unit is the one with the largest h, the first heard on a tie. |
| Beside: three levels (h = 1, 2 or 3, ≥ 4) in each group | Pooled mean leap share per level and group, and the number of songs with all three levels whose means rise strictly. |
| Beside: near count; share ≥ 7; mean absolute move; Q3's mean surprise a note | As written. Surprise = −log₂ of the move's (signed interval's) frequency among the song's units' moves, each unit counted once, both groups. |
| Beside: h with same-words returns only, new-words returns only | Same words: exact hearings with the source's words. New words: the source and exact hearings with other words. |
| Counts dropped at each clause | In `dry.json` and the result. |

## Prediction (FORMULAS'; this window adds none)
Inside the OTHER lines, the leap share rises with h: more songs with ρ > 0 than ρ < 0, one-sided p < .05.

## What it cannot say
Seen songs; 849 of 935 OTHER units are heard once, so most songs' ρ rests on a few returned lines. A verse tune is counted returned only when it comes back exactly, which favours plain lines (confound 2, against the law). A pass is a lead and ranks nothing; the judge's form is the hook pair at three levels, which no record we hold supplies.

## Run once
If the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this rule, rerun, and both are reported.
