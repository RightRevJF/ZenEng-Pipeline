# Door F's count (test songs, 1 Jan 14:37, at b3f86a8a) read as a hostile reader

*Judging research, pass of 1 Jan 2027, 18:17 ET, asked by the maintainer at 15:20 (item 2) and 17:25 (item 4). Script: `checks_door_F.py`; its forecasts D1 to D7 were committed and pushed at f331f422 before the one run; output `checks_door_F.out.txt`. It reads only test songs' derived per_song.json and results.json on main. No PDMX file or score was fetched or opened. I recomputed the test with my own code.*

## Verdict: the count is right and the verdicts are the rule's. Neither stake is struck, and no difference is shown. Three things should travel with the result.

## The forecasts
- **D1 held.** 60 and 60; mean G +0.051 (JOINED) and −0.037 (SOLO); 36 and 28 above nought.
- **D2 held.** My van Elteren z = −1.263; one-sided p .897, two-sided p .207. This is theirs to the fourth place.
- **D3 held.** "Other classical" holds 90 of the 120 songs. Popular has 17, folk 8, hymns and sacred 5.
- **D4 held.** G's sign agrees with the sign of (step size of V − step size of R) in 67 of 118 songs: 0.57, near a coin. Mean step sizes are alike (1.84 against 1.83 in JOINED).
- **D5 held.** Within JOINED, 36 of 60 above nought: sign test p .155. Within SOLO, 28 of 59: p .80. *So the "returning line a little plainer in joined songs" of the report is not shown within the set either.*
- **D6 held, narrowly.** Plain Mann–Whitney over all 120 gives two-sided p .073. Van Elteren by genre gives .21. The declared test (M7) stands. *The choice of weights moves p by three times, and both are null.*
- **D7 failed in part.** JOINED songs have more lines (14.4 against 12.3), all of it in the one-off lines (8.98 against 6.80). They have *no more* distinct returning lines (2.18 against 2.30).

## What should travel with "counted: no difference shown"
1. **"Plainer" here means "rises less".** The dear share is the share of note pairs in which the later note is higher: A40's cost, the ledger's custom. It does not follow step size (D4). So door F asked whether joined returns *rise less* than solo ones, and found no difference shown. Say "rises less" wherever the result is quoted as "plainer".
2. **It is mostly a comparison of classical choral writing with classical solo song.** 90 of 120 are "other classical". 58 of the 60 JOINED songs are joined by voices on the returns, not by a mark. The rule's own section 5 names this risk (the kind of song, not who sings). The genre weights cannot remove it inside "other classical".
3. **About half the songs' G rests on a single returning line** (28 JOINED, 30 SOLO), and 5 SOLO songs have 4 lines or fewer. So a song's G is often one line against the rest. That is noisy, and the test's M8 reach (about 0.45 SD) is the honest size of what it could see.

## What it cannot say
- It cannot say that the gap is the same in both: by M8, a null is not sameness.
- It says nothing of hearers.
- It does not revive first principles' first stake (G larger in JOINED). That stake was withdrawn before the run, and the lean toward it (unweighted p .073, two-sided) is a description, not a finding.
- The M3 point stands as test songs stated it: a short sung doubling is counted as SOLO.
