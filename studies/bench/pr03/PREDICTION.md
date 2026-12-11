# The bench's reading of PR03, the tune is heightened speech (rule file; judging research, 11 Dec 2026)

**Mantra: engine checked** (Window 25's stress template; Window 69, setting beyond the beat; Window 124, the line in time; 27.22's key-word landing, fix 109; 27.99 fix 844 and 27.106 fix 899, Window 182, line ends; 27.28 the declamation reading, fix 161, which prints where each line's stresses fall but scores no correspondence: as PR03's own page names them, `reports/research_vectors/principles/PR03_the_tune_is_heightened_speech.md`, research-vectors at f89f69a0); **goal** (know from the notes alone that the music works: this puts the first text-setting law derived from speech through the bench's four checks, the maintainer's order of 21:09); **mathematics first** (the page's formula and prediction were written before any song was read; this file fixes how the bench computes them, before `pr03.py` or `bench2.py` has read any record, place, probe, rating or mark).

The checks are `../BENCH.md` with its amendment of 11 Dec, fixed for every reading.

## The reading, exactly (the page's formula; every choice the page leaves open is fixed here)

**Syllables.** The sung lead notes in time order. A note continues the syllable before it when its text is empty or it carries `melisma` other than "first"; its duration joins that syllable's. A syllable's pitch is its first note's; its duration the sum of its notes'; its onset the first note's.
**Words.** Production records: a word ends at a syllable whose `hyph` is false. Print-chain records with `word_start`: a word starts where `word_start` is true, and a note without the key continues the word. Other print-chain records (the text is the whole word, repeated on each syllable): a new word starts where the text changes or the line changes. A lyric that repeats a word back to back is read as one word there (said now; rare).
**Lines:** the record's own (section, line).
**Spoken prominence s(i)** (the page): 0 when the syllable is unstressed (the record's `stress` false); 1 stressed in a function word; 2 stressed in a content word; **3 the nuclear accent**: the stressed syllable of the line's last content word (its first syllable if none is marked). Function words: J6's list, unchanged (copied into `pr03.py`). No record names a focus word, so the default is used throughout.
**Musical prominence m(i) = z(metric weight) + z(log duration) + z(pitch − the line's median)**, each z within the line (a term with no spread in the line contributes 0). **Metric weight** at the onset's place in its bar (bar length L ticks, beat 18 ticks in x/8 with x a multiple of 3, else 12): 3 on the downbeat; 2 at L/2 when L/2 is a beat; 1 on any other beat; 0 off the beat (so 6/8 is 3 · 0 0 2 0 0 by eighths, 3/4 is 3 1 1, 4/4 is 3 1 2 1).
**A line is read** when it has 3 or more syllables and both s and m vary in it.
- **PROSODY_FIT** = Spearman ρ(s, m) over the line's syllables.
- **FORBIDS** (the page's four, counted per read line): (1) the nucleus has metric weight 0 and the line's shortest duration; (2) the line's last stressed syllable is shorter than the median duration of the line's stressed syllables (needs 2 or more stressed); (3) the syllable with the line's highest m (the first, on a tie) has s of 1 or less; (4) a statement line (no "?" in its text) whose stressed syllables' pitches have a least-squares slope above 0 (needs 2 or more stressed).
- **NUCLEUS_PEAK** = 1 when the nucleus's m equals the line's highest m.
Also printed, deciding nothing: FINAL_LENGTH (the page's ratio) per song. The page asked for its pass mark to be read from Klatt 1976 and Wightman et al. 1992 before the bench runs; those papers are not in hand, so no pass mark is used and forbid 2 (ratio below 1) stands in its place. Said now.

## Through the bench

**FIT** (cost = −PROSODY_FIT) is the reading of record; **FORBIDS** (cost = violations per read line) is reported on B1 and B4.
- **Place cost** (B1): the mean over the read lines with a syllable onset in the place's bars (1-based inclusive in PLACES.json, read 0-based through `oh_measures.Rec`'s bars). No read line at the place: None (counts against). Also reported, as the page's own B1 claim: a pair is right when the set-aside side has the lower fit **or** more forbids at the place; the page predicted 8 or more of the readable pairs.
- **Song cost** (B2, B4): the mean over all read lines.
- **B2, breaks with a control:** breaks are T1's **k5_even_rhythm s1 and s2** (`studies/framework/degraded/`; the cost must rise); the control is test songs' **P03_ctrl** (each section's first line up a whole tone), ignored when the cost moves by **1e-9 or less** (pitch enters only as a z within the line, so the page says unchanged). Pairs, telling, power and verdict: BENCH.md's B2 rule, with the amendment's control rule.
- **B3, CoCoPops** (the page: "arousal at the nuclear syllable's bar is higher where NUCLEUS_PEAK = 1; a weak test"). Notes, bars and syllables by J6's `parse`, `words_and_stress` (CMUdict stress; a syllable whose stress is unknown is left out of its line) and `features` (J6's lines: a new line after a rest of a beat or more), all unchanged. A syllable is a note with a syllable that is not "_"; a "_" note's duration joins the syllable before. Metric weight as above, in twelfths of a quarter. The nucleus: the stressed syllable of the line's last content word that has a stressed syllable; a line without one is not read. **Rows:** the analysable bars (BENCH.md) that hold a read line's nucleus; **bar value** = NUCLEUS_PEAK (the mean, where two nuclei share a bar). Predicted sign: **higher arousal** (+). Power, the cluster fit and the verdict are BENCH.md's B3 rule.
- **B4:** the song's FIT cost.

**Counted alpha-tests: B2 FIT and B3 NUCLEUS_PEAK, K = 2, alpha = .025.** B2: the critical count is 7 of 7 songs, power .8^7 = 0.21 (counted). B3: power from the realised rows, printed before any rating is read.

## Predictions (the page's, made exact)

- **B2: passes.** Even rhythm over each line flattens the metric and duration terms of m, so the fit falls on all seven songs at both strengths; P03_ctrl leaves it exactly unchanged on all seven.
- **B1: unsettled or better**: the page predicts right on 8 or more of the readable pairs. On the bench's count of all 11 (ties and unread against) I expect 6 to 8: the chant pairs (17, 18, 18b, 16) should read right where the set-aside side puts its stresses on one repeated note with even lengths (two of m's three terms flat), and song 29's seed (pair 8) should read **wrong** on forbid 4, which songwriting found (20:55) marks the kept side.
- **B3: unsettled** (the page calls it weak); sign positive.
- **B4: no prediction from the page.** Expected, said now: the nines (production records, set by hand and by ear line by line) read the better fit, so B4 is "not ruled out"; but this is a guess, not a derivation.

## What this reading cannot say

The records' `stress` marks come from the engine's or the session's scansion, not from a listener, so s inherits their errors; the nucleus is the default rule, not the writer's focus; a pass on B2 says the code sees its own law. P1's set-aside sides differ from the kept in more than setting, so a right answer there is not credit to prosody alone.
