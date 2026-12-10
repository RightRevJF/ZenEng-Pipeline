# J6c: RAMP_SECONDS as research vector 69 writes it, on CoCoPops (rule file, judging research, 10 Dec 2026)

Written and pushed before any ramp is computed against a rating. The maintainer's 08:48 post (10 Dec), item 2: "RAMP_SECONDS as vector 69
writes it". The event, groups, outcome, controls, prediction and kill are research vector 69's section B (`reports/research_vectors/
69_nines_parts_ramp_and_a_second_sample.md` on the research-vectors branch), taken word for word where it is exact; the choices it leaves open
are fixed here. **What this window has looked at before this file:** the section label counts; no ramp, composite or rating.

## Data and readings

J6's CoCoPops songs, parser, analysable bars and rating series, imported from `../J6_moments/run.py` unchanged (CC BY-NC 4.0; clone commit
0958afa6, outside the repository).

- **Families (declared separately):** (i) **CHORUS_START**, the first bar of every section instance labelled exactly "chorus"; (ii) **PEAK**,
  every T bar (J6's: the bar holding the first onset of a sung section instance's highest lead pitch). A bar must be analysable.
- **Composite** for every bar k of the song: the within-song z-scores of the bar's highest lead pitch, its number of lead onsets and its mean
  rms (J6's bar rms); each z over the song's bars that have that value. c(k) = the mean of the terms the bar has (a bar with no lead note has
  no pitch term; its onsets term is the z of 0). A bar with no term has no c.
- **The ramp** (vector 69): going back from b, r_min is the earliest bar such that for every k from r_min + 1 to b, c(k) ≥ c(k − 1) − 0.25 (the
  walk stops at a bar without c). r is the earliest bar in r_min to b − 1 with c(b) − c(r) ≥ 0.5. If c(b) − c(b − 1) < 0, or no such r, the
  ramp is 0. **RAMP_SECONDS** = time(b) − time(r), with J6's bar times (the first time stamp, interpolated).
- **Groups:** NONE (0 s), SHORT (over 0, under 4 s), MEDIUM (4 to 10 s), LONG (over 10 s).
- **Outcome:** the mean of the within-song z of arousal (J6's z over analysable bars) at b and b + 1 (those analysable); for the mean of raters
  and for each rater.
- **Controls:** the event bar's own peak pitch (the pitch term's z; 0 where the bar has no lead note); the tenth of the song (0 to 9, from the
  bar's time between the song's first and last bar times, as a number); in PEAK, the section kind (dummies: chorus, verse; other the base).

## The counted tests (K = 4, alpha = .05/4 = .0125)

One model a family: outcome on dummies SHORT, MEDIUM and LONG (NONE the base) and the controls, demeaned within song over the family's bars;
OLS; errors clustered by song (CR1); t on G − 1 degrees of freedom, one-sided.

| # | Test | Predicted |
|---|---|---|
| 1 | CHORUS_START, MEDIUM above NONE | higher |
| 2 | CHORUS_START, LONG above NONE | higher |
| 3 | PEAK, MEDIUM above NONE | higher |
| 4 | PEAK, LONG above NONE | higher |

**Power from realised N, before outcomes:** SE ≈ sqrt(3 (1/n_group + 1/n_none)) over songs holding both the group and NONE in the family,
against 0.25 sd (J6's design effect 3). Counted at power 0.2 or more; below, a reading.

**Verdicts.** Each test: **holds (a lead)**, p below alpha on the mean of raters and the same sign in 3 or more raters; **killed**, the estimate
at or below zero; **unsettled**, neither. A family is **killed** (vector 69's kill) when both its MEDIUM and LONG estimates are at or below zero.

**Also reported, not verdicts:** SHORT against NONE; LONG against MEDIUM (vector 69: "long not below medium"); RAMP_SECONDS as a number
(seconds, within song) on all ramped bars; the group counts.

## Predictions (before data)

Vector 69's: medium and long above none. Ours in size: CHORUS_START MEDIUM +0.15, LONG +0.20; PEAK MEDIUM +0.10, LONG +0.15; most likely
unsettled or below power, since J6 found the climb (P2) at −0.04 and the emptying before a peak killed, and only 298 chorus instances exist.

## What it can and cannot say

Within song, 100 Billboard hits, four raters, all seen songs. The composite carries loudness, which carries the recording and performance as well
as the writing. A pass is a lead about how long a build should run before a chorus or peak, to be read on a second sample; it is not a measure of
a song. Run once; if the code does not do what this file says, the first run stays of record, the fault is declared, and both runs are reported.
