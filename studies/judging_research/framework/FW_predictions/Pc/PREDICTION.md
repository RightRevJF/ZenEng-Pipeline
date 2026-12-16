# FRAMEWORK prediction P-c, where returns vary, as judging research reads it (rule mapping; judging research, 16 Dec 2026, 02:17 pass)

**Mantra: engine checked** (`reports/research_vectors/rules/Pc_RULE.md` on research-vectors at **ce607348**, with test songs' 00:43 and 01:15 mends; the maintainer 01:04: adjacency the read of record); **goal** (tell route AA from route L10 on held records); **mathematics first** (this file and `pc.py` committed and pushed before any D, A, share or correlation is computed; `--run` refuses otherwise).

**Already seen:** this window's dry count (`dry.json`): 77 songs, 3,542 lines, 1,345 returns, 240 with a note count unlike their source's, 42 songs qualify for (i), **12 for (ii-a)**, 216 varied returns with equal counts for (ii-c). P-a and P-b read line lengths and section bands on the same records; no return was compared with its source before.

## The rule, clause by clause
| Pc_RULE.md clause | How it is read here |
|---|---|
| Data: the bench's 77 CoCoPops records | `bench_ok`, as P-a and P-b (pab.py's loader, read-only). |
| A sung line | pab.py's lyric lines (LINE_END_HOLD's on CoCoPops: a word ending in a rhyme mark or punctuation ends a line), cut at section labels; **a pickup is joined to the line that follows** (`pickup="merge"`), so a section cut does not make a fragment its own line. Sung notes by pab's rule; graces kept. |
| Words, lower-cased, punctuation stripped | Syllables joined (a syllable written "-x" continues the word), hyphens and every character but a-z, 0-9 and space removed. A line with no words is not a line for returns. |
| Source; hearing number h | The first line with those words is the source (h = 1); each later line with the same words is a return, h = 2, 3, ... in order. |
| Exact: intervals and duration ratios equal note for note | Equal note count, and every interval and every ratio of each note's duration to the one before equal (ratios within 1e-6). Otherwise varied. |
| Changed notes, equal counts only | Positions 2..n where the interval into the note or its duration ratio differs from the source's. The changed share = changed ÷ the line's notes. |
| (i) D_i, songs with 2 exact and 2 varied; sign test; pass, kill, power 20 | As written. A varied return includes those whose note count differs. One-sided binomial on the signs, zeros dropped and counted. **42 songs qualify.** |
| (ii-a) adjacent: directly follows its source's previous hearing | The previous line in sung order (with words) is the previous hearing of the same words. |
| Varied ending: the last two notes differ in interval or duration ratio; equal counts only | A change at position n−1 or n (the intervals and ratios into the last two notes; in a two-note line, position 2 only). Exact returns have no varied ending. |
| Matched by h; weight the smaller count; A_i the weighted mean; 2 adjacent and 2 non-adjacent at matched h | As written, over returns with equal counts. |
| Sign test; pass, kill, power 20 | As written. **Only 12 songs qualify: under power, so no pass is possible (said before reading).** The kill clause is not gated by power in the rule's text, so a median A_i ≤ 0 is reported as the rule's kill, under power. |
| Mean h beside | Each qualifying song's mean h for adjacent and non-adjacent returns (all h). |
| (ii-c) Spearman of changed share against note count, varied returns with equal counts; kill at ≥ 0 | As written, pooled over songs (216 returns). The rule names no pass: rho < 0 is "not killed". |
| (ii-b), printed beside | For each line returned at least twice with equal counts and some change: is the last hearing's changed count the largest? |
| Where the routes part, printed beside | Varied returns with equal counts in the last third of each song's returns (by order): share with a change at a position ≤ n/2. |

## Predictions (FRAMEWORK's; this window adds none)
(i) varied returns sit at higher h than exact ones (median D_i > 0). (ii-a) varied endings are commoner on adjacent returns at matched h (median A_i > 0). (ii-c) the changed share falls as the line lengthens (rho < 0).

## What it cannot say
77 well-known Billboard singles, hand-transcribed; every one a seen song. Transcribers may notate an ad-lib or a rhythmic nuance on one hearing and not another, which reads as variation. A pass is a lead. Nothing here ranks songs.

## Run once
If the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this rule, rerun, and both are reported.
