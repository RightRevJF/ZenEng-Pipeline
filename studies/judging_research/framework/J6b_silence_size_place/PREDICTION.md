# J6b: the silence before a word (D2) by the silence's length and by where in the song it falls, on CoCoPops (rule file, judging research, 10 Dec 2026)

Written and pushed before any length or place split below is computed against a rating. The maintainer's 02:40 and 08:48 posts (10 Dec) set
the task: "does a longer silence (one beat, two, a bar) read higher, and does it matter where in the song it falls (first verse, chorus, last
third)?" **What is already known:** J6 (`../J6_moments/`, result 30aa24e2) read D2 on these songs as a whole: +0.098 sd of within-song arousal,
se .038, p .005, all four raters, unsettled. So these splits are of an effect already seen in aggregate on the same rows; whatever they show is a
lead about **how long and where**, to be read again on a second sample (PMEmo, the maintainer's 08:48 item 4), not a finding. **What this window
has looked at before this file:** the section label counts (298 "chorus", 279 "verse", others); no silence length, place or rating split.

## Data and readings

Exactly J6's: CoCoPops' 100 `.varms.hum` songs (CC BY-NC 4.0; shallow clone of 10 Dec 2026, commit 0958afa6, outside the repository); J6's
parser, words, stress, beat, rest, analysable bars, covariates FH and SAL, response (mean within-song z of arousal over b, b+1, b+2) and the
D2 event and control sets, imported from `../J6_moments/run.py` unchanged.

- **Silence length** of a D2 note: its gap (end of the previous lead note to its onset) in beats, L = gap / beat. **Bar length in beats:** the
  metre's upper number for x/4 (and x/2, counted in quarters: 2 × upper); upper / 3 for x/8. An event bar takes the **longest** D2 silence in it.
- **Length groups:** ONE, 1 ≤ L < 2; TWO, 2 ≤ L < bar length; BAR, L ≥ bar length. (Where the bar length is 2 or less, TWO is empty.)
- **Places** (of the bar b): **CHORUS**, b's section instance is labelled exactly "chorus"; **FIRST**, b lies in the song's first sung section
  instance; **LAST_THIRD**, b's time is at or after two thirds of the way from the song's first bar time to its last bar time.

## The counted tests (K = 7, alpha = .05/7 = .00714)

| # | Test | Rows | x | Predicted |
|---|---|---|---|---|
| 1 | ONE | J6's control bars and the D2 event bars whose longest silence is ONE | 1 event, 0 control | higher |
| 2 | TWO | control and TWO event bars | 1 / 0 | higher |
| 3 | BAR | control and BAR event bars | 1 / 0 | higher |
| 4 | DOSE | D2 event bars only | log2(L) | rising |
| 5 | CHORUS | all D2 event and control bars | the event × place term, with the place term in the model | differs (two-sided) |
| 6 | FIRST | as 5 | as 5 | differs (two-sided) |
| 7 | LAST_THIRD | as 5 | as 5 | differs (two-sided) |

**Model:** J6's: response, x (and for 5 to 7 the place dummy and x × place) and the covariates FH and SAL, demeaned within song over the test's
rows; OLS; standard errors clustered by song (CR1); t on G − 1 degrees of freedom. Tests 1 to 4 one-sided in the predicted direction; 5 to 7
two-sided on the x × place coefficient. Each fit is also run on each rater's own series.

**Power from realised N, before outcomes** (J6's declared design effect 3): tests 1 to 3, SE ≈ sqrt(3 (1/n_event + 1/n_control)) over songs
holding both, against 0.25 sd; test 4, SE ≈ sqrt(3 / (n var(x))) against 0.10 sd per doubling of the silence; tests 5 to 7, SE ≈ sqrt(3
(1/n_e,in + 1/n_c,in + 1/n_e,out + 1/n_c,out)) against a difference of 0.25 sd (two-sided z). A test is counted at power 0.2 or more; below,
it is a reading.

**Verdicts.** Tests 1 to 4: **holds (a lead)**, one-sided p below alpha on the mean of raters and the same sign in 3 or more of the 4 raters;
**killed**, the estimate on the wrong side of zero; **unsettled**, neither. Tests 5 to 7: **differs**, two-sided p below alpha and the same
sign in 3 or more raters (the direction is then reported as the finding); **no difference shown**, otherwise.

**Also reported, not verdicts:** D2's estimate within each place and outside it; the BAR group split into one bar and two bars or more; the BAR
group without bars that open a section instance (a word after an instrumental break is also a section start).

## Predictions (signs and rough sizes, before data)

ONE +0.07 and TWO +0.10, both unsettled; BAR +0.12, unsettled, much of it section starts; DOSE small and positive (+0.03 per doubling),
unsettled. CHORUS: no difference shown (sign +). FIRST: no difference shown (sign −: the first entries come while ratings are still settling).
LAST_THIRD: no difference shown.

## What it can and cannot say

How long and where, within song, on 100 Billboard hits and four raters, all seen songs, splitting an effect already read on these rows. A length
or place that reads larger is a lead for the design's choice of silence, to be read again on PMEmo; it does not make D2 found. Ratings lag the
music by seconds. Run once; if the code does not do what this file says, the first run stays of record, the fault is declared, and both runs are
reported.
