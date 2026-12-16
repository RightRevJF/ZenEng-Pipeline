# Research vectors' Pe (the cue route) on the Open Hymnal tunes, as judging research reads it (rule mapping; 16 Dec 2026, pass run early by the maintainer at 14:05 ET)

**Mantra: engine checked** (`reports/research_vectors/rules/Pe_CUE_RULE.md` at research-vectors fcea7496, unchanged at 41de2c42: the derivation dba70b44, one-text tunes of record e5bb3d92, the refrain, H and shared tune made exact e1614c07, power fcea7496; test songs' steps 11:52; `tables/metre_atlas/hymn_parse.py` and `hymn_atlas.word_stresses` at main 9e83dfe4; the maintainer's 14:05 run note: Pe as amended to 13:49, one-text tunes of record, power said; HYMN_RETURN_RULE not read this pass); **goal** (a derived route read where it could be killed, on a bench not drawn from); **mathematics first** (this file and `pe.py` committed and pushed before any leap or stress is read; `--run` refuses otherwise).

**Already seen before this file (`dry.json`; structure only, no leap and no syllable stress counted):** 299 public-domain files (range_law's class "in"); 58 refrain hymns with H ≥ 2 and a refrain of 4 or more sung notes. Every refrain's interval string is unique, so all 58 carry one text and **the reading of record and the reading beside (each tune once, at its largest H) are the same 58**. H takes 3 values (3: 12 hymns, 4: 17, 5: 29). Refrains run 11 to 94 sung notes (median 23.5). No refrain line is an Amen; no refrain line carries a repeat sign. All 58 are in the Complete folder. Metres: 4/4 35, 3/4 11, 6/4 4, none written 4, 6/8 2, 2/2 1, 9/8 1. Checking for Amen lines meant reading the refrain lines' words as letters, but not their stresses or where leaps land.

## The rule, clause by clause
| Pe_CUE_RULE.md clause | How it is read here |
|---|---|
| Every OHP hymn, public domain by its header, as range_law recorded | `range_law.classes()`, files with why = "in" (299; Choir folder and two copyrighted tunes out). Range_law's one-file-per-tune-name step is not used: Pe has its own shared-tune test. |
| A refrain line: a soprano line with exactly one `w:` line beneath it, in a hymn whose other soprano lines carry two or more | hymn_parse's own loop (`parse_lines`), with each `[V: S1V1]` line kept apart and the `w:` lines under it counted. Soprano lines with no `w:` line (instrumental) are neither refrain nor "other". A hymn qualifies when it has at least one line with one `w:` line and at least one with two or more. The refrain is all its refrain lines together; at least 4 sung notes. |
| H = the number of stanzas (most `w:` lines under any non-refrain line), × 2 where the refrain sits inside a repeat the parser expands | As written. **hymn_parse expands no repeat** (repeat signs are read as bar lines), so the × 2 never applies; no refrain line carries one anyway. Sung at least twice: H ≥ 2. |
| Two files share a tune when their refrains' soprano interval strings match; tunes carrying one text are of record; every refrain tune once at its largest H beside | Interval string = successive differences of the refrain's sung pitches. Of record: refrain hymns whose string occurs once. Beside: each string once, its file of largest H (ties: first by path). Both are 58 here. |
| Sung notes | Soprano notes with a pitch, not tied from the note before (a tie is one sung note); a chord's top note (hymn_parse). |
| A leap: 5 semitones or more between consecutive sung soprano notes within the refrain, scored on its landing note | Consecutive in the soprano's whole sung sequence, with both notes in refrain lines (so no leap is made across a verse line). |
| The landing syllable's stress, by `hymn_atlas.word_stresses` (CMU primary or secondary stressed; monosyllable stressed unless a function word); no reading → left out, counted | Syllables aligned by hymn_parse's rule (one syllable a note; `_` holds the syllable over a note; `*` skips a note; tied notes take none). Words are rebuilt from the joins over the refrain's syllables in order (`hymn_atlas.stanza_words`). **A landing note that carries no syllable of its own** (a held melisma or a skip) **has no landing syllable: left out and counted.** So is a word with no CMU reading of matching length. Stress 1 or 2 → FIT; 0 → MISFIT. |
| MISFIT share, FIT share: leaps ÷ the refrain's sung notes after the first | As written. |
| Test of record: Spearman rho(H, MISFIT), one-sided (negative), α .05. Kill: rho ≥ 0 or p ≥ .05. Under 20 refrain hymns or H under 3 values: no reading | `scipy.stats.spearmanr(..., alternative="less")`. Pass needs rho < 0 and p < .05. |
| FIT rho beside: clearly negative (p < .05) → unsettled, even if MISFIT passes | As written, one-sided p for rho < 0. |
| Metre held, beside | Within each written metre with 3 or more hymns and H varying, ranks of H and of the share are centred; pooled Pearson; one-sided t on n − strata − 1 df. Hymns with no M: line form their own class ("none"). Not the test. |
| Counts beside | Refrain hymns, MISFIT and FIT leaps, leaps left out. |
| Power: under 40 refrain hymns a kill is "killed under power" | **N 58, so a kill is a full kill by the rule.** Power at N 58, by pe_power.py's own simulation (H uniform 2 to 6, 24 notes, base 8%, 2,000 books, seed 20261216): **0.68 and 0.66 at k 0.5** (PA2005, Glenberg); **0.99 at k 0.8.** Our H runs only 3 to 5, which is narrower than the simulation's 2 to 6 (said: real power is lower than printed). |

## Prediction (research vectors'; this window adds none)
rho(H, MISFIT) < 0 with one-sided p < .05; rho(H, FIT) not clearly negative.

## What it cannot say
- Fifty-eight refrains from one nineteenth-century book. H is the stanzas written under the music; stanzas printed only below the score are not counted. Hymns with more stanzas may differ in age or style (the metre-held rho is beside for that).
- A pass supports assumption S and the cost form together, not either alone. It says nothing of our songs, and the 10:28 rows are not read.
- A kill withdraws the route by the rule's letter, at a power that rules out a strong effect (k 0.8) better than a middling one.

## Run once
If the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this rule, rerun, and both are reported.
