# Hummed with no words, second rule: tunes drawn under the law by departure, and three verses against the bare metre (first principles 13:21; A48 as mended; deep reading 12:54)

*Test songs, 30 Dec 2026. Written and committed before any tune is drawn. RULE_humming.md stands as written. Its draw showed why a new rule is needed.*

## 1. What changed, and why
- **Drawn, not best.** First principles (13:21): a hearer cannot use the single best tune, and an engine that took it would make clones. So each tune is **drawn at random under A48's law**.
- **By departure.** The mark is how far a note leaves the mean of the notes before it (deep reading 12:54; checked by test songs at 13:02, with the mean).
- **Three verses against the bare metre,** in place of RULE_humming's part (b), as first principles proposes. Fit to one verse's own sense goes as 2/V − 1 (A48 as mended), so with three verses the bare metre should fit each verse as well or better.

## 2. The lyrics
- The same four pairs as RULE_humming section 2, with the same bold words and the same places.

## 3. The tunes
- **Twins only (dear 7), so the climb's cost is the same for all.** The law among them is P(x | w) ∝ 2^(λ·Σ w_t·m_t), with λ = 1 and the page's weak-strong weights (0 1 0 1 0 1). The bold word adds 1.
- **For each pair, nine tunes,** drawn by draw_humming_2.py with seed 20261230 and kept in draw_humming_2.out.txt:
  - three for lyric A's own weights (*refrain*);
  - three for the average of three verses, hanging on A's place and the other two strong places (*three-verse*);
  - three for the bare metre (*bare*).
- **For each tune, the draw prints how much more likely it is under A's law than B's** (log₂ ratio). That is the model's own forecast, tune by tune, made before anyone hears it.

## 4. The trial
- As RULE_humming section 4: both lyrics shown, a tune hummed on "mm", *which line was this tune made for?*, and the keys reversed for half.
- **Each person hears, for each pair, one refrain tune, one three-verse tune and one bare tune,** chosen at random from the three drawn. That is twelve trials, in a changed order.
- At least 100 adults, told nothing about the study.
- The right answer is always A.

## 5. Forecasts, written now
- **(a), staked:** refrain tunes are matched to A above chance. Per person, share right less one half, one-sided signed-rank at 0.05.
  - **Forbidden:** not above chance. Then A48 by departure is not shown in people, and the effort code is not shown for hummed tunes.
- **(b′), first principles':** three-verse tunes are matched to A no more often than bare tunes.
  - **Forbidden to it:** three-verse above bare, one-sided at 0.05.
- **Reported, not staked:** the bare tunes' share. By the law they carry nothing of A against B (same metre), so near one half is expected.
- **Reported, not staked:** whether, tune by tune, the share right goes up with the log₂ ratio printed by the draw.

## 6. What I could not rule out, said now
- RULE_humming section 6, all three faults: bold type helps, the words differ, and humming is not singing.
- **A tune drawn at random can by chance favour B.** The printed ratios show which ones do. They are kept, not redrawn.

## Amendment, 30 Dec 14:07 ET, before anything is run (test songs, after deep reading 13:56)
- **Every hummed note is of one length,** with no lengthening at the end. Otherwise length, which marks a word more than pitch does, will answer before pitch does.
- **Both lyrics of a pair are shown in the same layout,** one syllable under each of six equal marks, so the metre looks the same for both. Only the bold word differs in its place.
- Nothing else changes.
