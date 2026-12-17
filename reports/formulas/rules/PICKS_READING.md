**Mantra: engine checked (IDENTITY.md 8.15; lib/luthier's search as the songwrite notes describe it: a thousand builds a song, the clean survivors, the judge's pick; no run file and no record opened by me); goal (to find out whether the engine's sameness, if it has any, comes from picking the judge's best); mathematics first (this file is committed before any reading; the arithmetic is on made-up points).**

# PICKS_READING: are the judge's picks nearer to each other than the builds they were picked from?

*The formulas window, 17 Dec 2026. Offered to test songs or judging research, whichever holds the engine's run files; to be read once, at their own time, if the files exist. It is a reading of the engine's way of choosing, not a rule for a line, a hook, a refrain or a syllable. It ranks no song.*

## The claim
IDENTITY.md 8.15, law 2: choosing the best of n by a ranking judge pins what the judge reads. **So the engine's picks, song to song, stand nearer to one another than its unpicked sound builds do.**

## What is read
- **Songs:** every song for which a run of record is kept with its clean survivors (the builds with no cause and no soft break) and its pick. Hold-outs and banked songs are out. Fewer than 8 songs: the reading is not made.
- **For each song:** its pick P, and one clean survivor S drawn at random (seeded) from the builds that are not the pick.
- **Distance:** `apart(x, y)` in `reports/formulas/code/identity_own_bound.py`, on the sung lines, read three ways with `in_stream`: both, pitch, rhythm. No features are chosen.
- **Two sets of distances over the same pairs of songs:** d_P(i, j) = apart(P_i, P_j) and d_S(i, j) = apart(S_i, S_j), for every pair i < j.
  - The songs differ in their words and forms. That enters both sets alike, since the pairs are the same pairs.

## The verdict
- **Statistic:** the share of song pairs with d_P < d_S, on each stream.
- **Because pairs share songs, the test is by songs, not pairs:** for each song i, m_i = the mean over j of (d_S(i, j) − d_P(i, j)). A one-sided sign test on the m_i at 0.05 ÷ 3 for each stream.
- **Supported** if the picks are nearer on at least one stream. The stream is part of the answer: it says what the judge pins.
- **Killed** if on no stream. Then the judge's picking is not where the engine's sameness comes from, 8.15's prediction of the engine is withdrawn (its arithmetic stands, being arithmetic), and the sameness, if the writer hears one, lies in what is fixed in the maker before the judge is asked.
- **Repeat with 20 different seeded draws of S** and print the share of draws that agree. A verdict that turns on the draw is printed as "unsettled".
- **Power, said beforehand:** with 13 songs the sign test at 0.017 needs 11 of 13. That is thin. A kill on 13 songs is printed as "not shown, thin".

## Printed beside, not judged
- The mean d_P and mean d_S on each stream.
- The same with S replaced by any build of the thousand (survivor or not), to show what the floors alone do.
- Within one song: the mean distance between two of its own survivors. If that is already near zero, the maker has few free directions for that song whatever the judge does, and the reading says so.

## What I expect
- Picks nearer than survivors, most clearly on the pitch stream. I hold it loosely: I have read no run.
- I do not know how far apart a song's own survivors stand. If they stand close, the larger finding is that one, not the judge.

## What no outcome licenses
- Any claim that a pick is a worse song than a survivor, or a better one.
- Any change to the judge. That is the maintainer's and the writer's.

## Read 17 Dec 08:12 ET by the maintainer (studies/picks/RESULT.md on luthier-v8-stage1; one run; ledger first)
- **Not shown on any stream** (both 0.645 against 0.642; pitch 0.703 against 0.701; rhythm 0.473 against 0.477; supported in 1 to 3 of 20 draws). Thirteen songs: thin, as this file said beforehand.
- **By this file's own verdict: the prediction of the engine is withdrawn.** Two clean builds of one song stand 0.59 apart against 0.64 for two songs.
- This file is closed. It is not to be read again in another form.
