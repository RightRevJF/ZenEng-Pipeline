# Sung 3/4 against 4/4 on PDMX's worded scores: the result

28 November 2026, 15:54 ET. Rule: PREDICTION_pdmx_sung.md (143ffd4), before the code. Figures from `RESULT_pdmx_sung.json`, by `count_pdmx_sung.py`. Raw files outside the repository.

**What was read:** 15,522 scores selected and extracted; 5,951 English scores read (as `score_words.english` takes English): **3,360 public domain, 2,591 CC0**, no other licence.

| Category | Metre | Scores | Melisma share: 25th, median, 75th | Syllables a bar (median) | Notes a bar (median) |
|---|---|---|---|---|---|
| Popular | 4/4 | 480 | 0.9, 2.64, 6.54 | 4.01 | 4.23 |
| Popular | 3/4 | 38 | 0.11, 4.92, 14.81 | 2.45 | 2.61 |
| Popular | 6/8 | 15 | 2.94, 3.94, 6.03 | 2.86 | 3.0 |
| Folk | 4/4 | 186 | 0.0, 4.46, 12.63 | 3.46 | 3.73 |
| Folk | 3/4 | 42 | 0.93, 2.74, 14.36 | 2.38 | 2.59 |
| Hymns and sacred | 4/4 | 206 | 1.51, 5.27, 9.78 | 3.31 | 3.57 |
| Hymns and sacred | 3/4 | 60 | 0.68, 4.36, 15.74 | 2.44 | 2.67 |
| Other classical | 4/4 | 1,360 | 2.27, 5.29, 11.88 | 3.0 | 3.3 |
| Other classical | 3/4 | 348 | 3.12, 9.47, 18.82 | 2.31 | 2.77 |
| No genre tag | 4/4 | 1,067 | 0.0, 2.63, 6.98 | 3.75 | 3.97 |
| No genre tag | 3/4 | 170 | 0.0, 3.09, 9.74 | 2.5 | 2.73 |

**Mark 1: the popular category decides, it is readable (medians 4.92 and 2.64; 38 scores), and its factor is 1.864: outside the band.** By the rule, a factor between metres is borne out on a sung source, and it is larger than 749.268's 1.31. I do not propose dropping the switch. My expectation (inside, near 1) was wrong.
- The other categories do not agree with each other: folk 0.614, hymns 0.827, other classical 1.79, no tag 1.175; the median of the five is 1.175. At the 75th every category is over 1 (1.137 to 2.265). So the direction (3/4 stretches more) is fairly steady at the top; the size is not.
- Popular 3/4 is 38 scores. That is thin for a number to build in.

**Mark 2: met.** Share against syllables a bar within 3/4 scores: Spearman -0.315 (658 scores); popular alone -0.243 (38 scores, p 0.14). In 4/4: -0.26 (3,299). The Billboard finding carries: in 3/4 too, wordier songs stretch fewer syllables.

**Beside the marks, and it may explain mark 1:** a 3/4 bar holds fewer syllables **per beat** than a 4/4 bar in every category (popular: 2.45 over three beats, 0.82 a beat, against 4.01 over four, 1.0 a beat). So 3/4 songs are slower-worded, and slower-worded songs stretch more (mark 2). The factor between metres may be the rate's effect counted a second time. 749.269 already draws by the rate; 749.268's factor laid on top would then double it. Not counted yet: the factor at like syllables a beat.

**How real writers set a wordy 3/4 line (the densest quarter of 3/4 scores, 2.83 syllables a bar or more, 165 scores):** melisma share 0.0, 3.33, 8.28 against all 3/4's 1.69, 6.03, 16.45; notes a bar 3.17, 3.53, 3.84. So wordy 3/4 songs about halve their melismas and sit at 3.5 notes a bar, with a 75th of 3.84, which is the pop table's ceiling (3.85).
