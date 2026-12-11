# The bench's reading of PR06, sections against the adaptation level (rule file; judging research, 11 Dec 2026, 18:45 ET)

**Mantra: engine checked** (27.22 fix 110, the register plan in raw heights, a gate bound only when declared; Window 90's "sections out of order by height"; Window 49's energy between sections, not read here; PR06's page, `reports/research_vectors/principles/PR06_sections_against_the_adaptation_level.md` on research-vectors; the maintainer's first reading, `studies/information/PR06/` on luthier-v8-stage1 at 803a4bb6); **goal** (know from the notes alone that the music works: the first law for one section against another must see its own damage, ignore its control and survive its page's own kill rule on real listeners before it is more than a check); **mathematics first** (the page's formula, constants and kill rule were written before any song was read; this file fixes how the bench reads PR06 before `pr06.py` or `bench2.py` has read any record, place, probe, rating or mark by it).

The checks are `../BENCH.md` with both amendments (the pin moves to 803a4bb6 in the second); the harness is `../bench2.py`, unchanged but for the pin.

## What this window knows before the run (said plainly)

The maintainer's first reading (`studies/information/PR06/RESULT.md`, 14:46) printed, on our records, the probe (6 of 6), the control (7 of 7, 0.000), every song's refrains' FL and its cost at the values of record. **So B2 and B4 on our songs are not blind here:** the bench reruns them through its own harness as a check that the bench reads the maintainer's reader as he did. **B1 and B3 are fresh:** no PR06 reading has been taken at P1's places or on any CoCoPops rating.

## The reading, exactly

- **Our records: the maintainer's reader, unchanged.** `studies/information/PR06/fl.py` at the pin (blob e82231c8, mended 4c71e947 and after the first run, as its RESULT.md declares), imported from the read-only worktree; `pr06.py` refuses if the blob differs. `felt(rec, key, turns, tau)` gives each sung section (in song order) h, AL and **FL = h − AL**: h the median sung pitch of its stressed syllables (all its sung notes where none is marked); AL the mean of sung pitch over all sung notes before the section's first onset, each weighted by its duration and 2^(−age/τ), age in seconds from the note's middle (the record's bpm, its qbpm, the Gardener's starting mark, else 90). Refrains: the sections whose form kind is refrain or chorus, or whose name begins so.
- **Cost of a song** = `fl.cost(F, δ)`: the sum over refrains of max(0, δ − FL) (law 1, arrival) and, from the second refrain on, max(0, (FL of the previous refrain − δ) − FL) (law 2, no let-down). A song with no refrain costs 0 (song 76; the law reads nothing there). Laws 3 and 4 need a design's declarations and are not read.
- **At a place** (B1): the sum of the law shortfalls of the refrains that have a sung note in the place's bars; no refrain there: **None** (counts against, BENCH.md).
- **Constants: τ = 20 s, δ = 1 semitone of record.** τ = 60 s is read the same way and reported (`../pr06_t60.py`, folder `../pr06_t60/`); it decides only the page's own kill rule. δ = 2 is not run by the bench (the maintainer printed it).
- **CoCoPops (B3): the same formula on J6's parse** (J6's `parse`, `words_and_stress` and `features`, unchanged), written in `pr06.py` as `felt_cc` because fl.py reads our record format only. A section is one labelled instance (J6's `inst`); its sung notes are the notes parsed in it; stress is CMUdict's as J6 reads it (True; False and unknown are not stressed, as fl.py reads a missing mark). Seconds: one tempo per song, as fl.py reads one, the median over consecutive time-stamped bars of seconds per quarter. Refrains: labels beginning "chorus" or "refrain". **Bar values: each refrain's first two bars carry that refrain's FL** (the page: "arousal at a refrain's first two bars rises with FL"). Sign predicted: **+1**.

## Through the bench

- **B1:** cost at the place, BENCH.md's three ways (all 11; the writer's 6; the session's 3).
- **B2, one counted test, FL:** break **P06_refrain_low s1** (the middle refrain's sung notes down three semitones; six songs, song 76 has none); control **P02_ctrl_transpose s1** (the whole song up a tone, seven songs). **Control tolerance 0.01 semitone** on the song's cost (the maintainer's line for "unmoved"; FL is a difference of pitches, so a transposition should move nothing). Critical count 6 of 6 songs telling (p .0156 against .025); power .8^6 = 0.26, counted.
- **B3, one counted test** (BENCH.md's B3 unchanged: response the mean of within-song z arousal at b, b+1, b+2; value z within song; demeaned OLS, CR1 by song, one-sided; power from realised rows against 0.05 sd per sd, counted only at 0.2 or more). **The page's own controls ("beyond loudness and position in the song") are not in the bench's B3**, which is fixed for every reading; the slope with bar loudness (rms) and place in the song as covariates is read and reported by `../pr06_cocopops/run.py` (its rule file), deciding nothing.
- **B4:** the song's cost.

**Counted alpha-tests: B2 FL and B3, K = 2, alpha = .025** (bench2 counts them).

**The page's own kill rule, reported beside the bench's verdict and applied whatever B3's power:** PR06 is **killed** if the bench's B3 slope (mean of raters) is at or below zero at **both** τ = 20 s and τ = 60 s.

## Predictions

- **B2: passes at 6 of 6; control 0 of 7 moved** (known from the maintainer's run; the bench must reproduce it).
- **B3: below power at the bench's rule** (rows only at refrains' first two bars, about 70 songs × 3 to 4 refrains × 2 bars, so SE near 0.08 against an effect of 0.05: power about 0.1). **Sign: positive at both τ, small** (a refrain that stands higher above what led to it is heard as more of an arrival). Not killed. I hold this weakly: arousal at chorus starts is driven by loudness and texture, which FL does not read, and within a song the refrains are mostly the same tune, so FL varies across a song's refrains chiefly through AL (what came just before), which may be noise to a listener.
- **B1: out** (6 or fewer of 11). Most of P1's places are lines in verses, pre-choruses or bridges; a place with no refrain reads None and counts against. Of the writer's 6, 3 or fewer.
- **B4: fails** (known from the maintainer's print: songs 52 and 54 carry a small let-down cost while song 76 reads 0 for having no refrain).

## What this reading cannot say

The voice's height only (the page's energy channel e(S) is not read; nor laws 3 and 4). FL is a median of stressed pitches against a decaying mean: a chant parked high or low moves h without being heard as a lift (songwriting's warning of 14:57 on song 51). τ and δ are the page's stated values, not read from listeners. B2 at home is six songs at one strength and was seen before this file. B3 is within-song arousal on 100 Billboard songs rated by four listeners; a positive slope would say felt lift goes with felt arousal at chorus starts, not that it makes a song good. Run once at each τ; if the code does not do what this file says, the first run stays of record, the fault is declared, and both runs are reported.
