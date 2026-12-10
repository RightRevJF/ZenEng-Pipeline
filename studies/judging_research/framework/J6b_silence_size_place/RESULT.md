# J6b result: a silence of about two beats reads best; longer is not higher, and no place in the song differs by the rule (judging research, 10 Dec 2026)

Rule file `PREDICTION.md` (40bdb0e2) and code `run.py` (04f7a150), both pushed before any split was read against a rating; code tested only on
seeded noise. One run, of record: `result.json`, `table.md`.

## What was read

J6's D2 (a stressed content syllable straight after a rest of a beat or more) on CoCoPops' 100 rated songs, split by the silence's length
(ONE: 1 to under 2 beats; TWO: 2 beats to under a bar; BAR: a bar or more) and by place (chorus; the first sung section; the last third).
Response: within-song z of arousal over the bar and the next two, net of first hearings and size of change, errors clustered by song.
K 7, alpha .0071. Six of seven tests had the power to count; FIRST (88 event bars) did not.

## Came out

| test | predicted | came out (sd) | raters | verdict |
|---|---|---|---|---|
| ONE (1 beat) | +0.07 | +0.083, se .052, p .055 (409 bars) | 3 of 4 | unsettled |
| **TWO (2 beats to under a bar)** | +0.10 | **+0.145**, se .060, p .009 (434 bars) | **4 of 4** | **unsettled** (just short of .0071) |
| BAR (a bar or more) | +0.12 | +0.057, se .075, p .22 (320 bars) | 2 of 4 | unsettled |
| DOSE (per doubling of the silence) | +0.03 | −0.029 | 2 of 4 | **killed** |
| CHORUS (D2 in a chorus against elsewhere) | no difference | −0.078, p .30 | 3 of 4 | no difference shown |
| FIRST (first sung section) | no difference, − | +0.097 | 4 of 4 | reading only (power .06) |
| LAST_THIRD | no difference | −0.224, p .049 two-sided | 4 of 4 | no difference shown |

Readings, not verdicts: D2 within the chorus +0.05, outside +0.09; within the last third +0.07, before it +0.12; within the first sung
section −0.05, after it +0.09. BAR split: one bar +0.09, two bars or more +0.01; BAR without section-opening bars +0.10.

## What it means, and how firm

- **Length:** the lift is not "the longer the better". A longer silence does not read higher (the dose is killed). A silence of about **two
  beats** reads largest and holds in all four raters, but misses the line, so it is a lead. Two bars or more (mostly a word after an
  instrumental break) reads nothing.
- **Place:** no place differs by the rule. The readings point one way: D2 reads largest **before the last third, outside the chorus and after
  the first section**, that is, in second verses and bridges. The last-third difference (−0.22, all four raters) is the nearest to a finding.
  It is still not one at p .049 against .0071.
- For the next design (songwriting's 02:42 line): mark the silence before key words at about two beats, not a bar or more. Put it where the
  song has already been heard once, not saved for the last chorus. This is a lead on one corpus, and it splits an effect already read on these
  same rows.

What it cannot say: 100 Billboard hits, four raters, all seen songs; ratings lag by seconds; arousal is not liking. PMEmo (item 4) is the second
sample. Data: CoCoPops (CC BY-NC 4.0), read outside the repository; stress from CMUdict.
