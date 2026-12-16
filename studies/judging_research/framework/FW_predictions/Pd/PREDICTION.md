# Pd, a chorus's inner repetition against how often it returns, as judging research reads it (rule mapping; judging research, 16 Dec 2026, 10:17 pass)

**Mantra: engine checked** (`reports/research_vectors/rules/Pd_RULE.md` on research-vectors at **c3aa43cf**, stratified by kept chorus lines after test songs' 03:55; the maintainer's 09:05 order, Pd first); **goal** (read FRAMEWORK's one convention-parting margin law on held records); **mathematics first** (this file and `pd.py` committed and pushed before any chorus line's tune is compared with another's; `--run` refuses otherwise).

**Already seen:** this window's dry count (`dry.json`): 77 songs; k = 0 in 5, 2 in 16, 3 in 24, 4 in 22, 5 in 7, 6 in 3. With 3 or more kept chorus lines: TWICE 12, OFTEN 21, k = 3 16. **Strata holding both classes (3 to 7 kept lines): OFTEN 19, TWICE 9.** TWICE is under the rule's 10, so **no pass is possible; said before reading.** The kill is not gated by power in the rule's text, so a common odds ratio at or above 1 is reported as the rule's kill, under power. P-c compared returns with their sources on these records; no two lines inside a chorus hearing were compared before.

## The rule, clause by clause
| Pd_RULE.md clause | How it is read here |
|---|---|
| CoCoPops, the bench's 77 records | `bench_ok`, as P-a, P-b and P-c (pab.py's loader, read-only; clone 0958afa6, outside the repository; CC BY-NC 4.0). |
| The chorus: sections labelled "Chorus" or "Refrain" (as P-b) | Section labels starting "chorus" or "refrain" (the corpus holds no "refrain"; hook and postchorus are not in). Sections as P-b and P-c: each label instance is a section, sub-labels are sections. |
| k = its sung hearings (sections with at least one sung note) | The number of chorus sections holding a sung note. Two chorus labels in a row are two hearings (22 songs have such a pair; the rule counts sections, so they stand). |
| Lines | pab.py's lyric lines as P-c read them (a word ending in a rhyme mark or punctuation ends a line; cut at section labels; a pickup joined to the line it leads into). A chorus line is a line whose section is the first sung chorus. |
| Lines of fewer than 3 notes dropped first; choruses of fewer than 3 kept lines left out | As written. |
| Inner repetition: two lines of the first sung hearing with identical tunes (intervals and duration ratios equal note for note), whatever their words | As written: equal note counts, every interval equal, every ratio of a note's duration to the one before equal within 1e-6 (P-c's "exact"). Any one pair is enough. |
| Classes TWICE (k = 2), OFTEN (k ≥ 4); k = 3 and k = 1 apart | As written. |
| Statistic: stratified by kept lines; a stratum used only if both classes appear | As written. |
| Cochran–Mantel–Haenszel, one-sided (OFTEN lower), exact conditional form with small cells | Every stratum's cells are small (largest 10 songs), so **the exact conditional test is of record**: the sum over strata of OFTEN-with-repetition, margins fixed, its null law the convolution of the strata's hypergeometrics; p = P(sum ≤ observed). The common odds ratio is the Mantel–Haenszel estimate. The asymptotic CMH is printed beside. |
| Pass: OR < 1 and p < .05. Kill: OR ≥ 1. Otherwise unsettled | As written. An OR with no defined value (no discordant cells) is unsettled. |
| Power: fewer than 10 songs of either class in usable strata, no pass | As written. **TWICE has 9.** |
| Beside: unstratified shares and Fisher; 4-line choruses alone; share at k = 3; tunes the same "under transposition only"; medians of line count and song length | As written. "Under transposition only" is read as: intervals equal and durations equal (not only their ratios), so a tune in augmentation is not the same. Song length = the record's bars. |

## Prediction (FRAMEWORK's; this window adds none)
Inner repetition is rarer in choruses heard 4 or more times than in choruses heard twice, at the same kept line count (common OR < 1).

## What it cannot say
77 well-known Billboard singles, every one a seen song. k counts the recording's chorus labels, a fact of its arrangement as much as of the song. With 9 TWICE songs a pass cannot be had; a kill would be a kill by the letter on a thin set. Nothing here ranks songs.

## Run once
If the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this rule, rerun, and both are reported.
