# PR03 through the bench: the tune is heightened speech (result; judging research, 11 Dec 2026)

**Mantra: engine checked** (Windows 25, 69, 124, 182; 27.22 fix 109; fixes 844 and 899; 27.28 fix 161, as in the rule file); **goal** (know from the notes alone that the music works: does a text-setting law derived from speech see its own law, and does it agree with the choices and ratings an ear made?); **mathematics first** (rule `PREDICTION.md` and BENCH.md's amendment at 78eccfa1; code `bench2.py` and `pr03.py` at 4605761f, both pushed before anything was joined; one run, `result.json`).

## What was predicted and what came out

| check | predicted | came out | verdict by the rule |
|---|---|---|---|
| **B2 FIT** (T1's k5 even rhythm s1, s2; control P03_ctrl, unchanged) | passes | **14 of 14 right, all 7 songs tell** (p .0078 against .025, power 0.21); the fit falls by 0.05 to 0.40; **control: 0 of 7 moved** | **passes** |
| **B1** P1's places, fit | 6 to 8 of 11 | **8 of 11** (all 11 readable); the writer's 6: **4** (right on 2, 8, 16, 19; wrong on 1 and 17); the session's 3: **3 of 3** | **unsettled** (9 passes); the writer's 6 unsettled |
| B1, the page's own claim (lower fit or more forbids) | 8 or more of the readable | 9 of 11 (the writer's 6: 5) | reported only (a looser rule than the bench's) |
| B1, FORBIDS alone | (reported) | 4 of 11, 2 ties | out (reported, not of record) |
| **B3** NUCLEUS_PEAK on CoCoPops arousal | unsettled, sign + | **+0.006 sd per sd** (SE 0.022, p .38 one-sided), 2 of 4 raters positive; 2,572 rows, 90 songs, power 0.31 | **unsettled** |
| **B4** the rated seven (fit) | not ruled out (a guess) | fit: original 0.54, 70 0.50, V3 0.35, **52 0.30, 55 0.26, 54 0.12**, 76 0.08; 5 of 12 relations | **fails** (every nine reads a worse fit than V3) |

## In plain words

**PR03 is the first principle through the bench that sees its own damage and ignores its control.** Make each line's rhythm even and the match between where speech would put weight and where the music puts it falls, on every song at both strengths; transpose a line and it does not move at all. That is the floor every check must meet, and it meets it.

**On the writer's choices it comes close but does not pass.** It is right on 8 of 11 places (9 would pass). It reads song 60's talky one-note verses, both of song 49's chant pairs, song 25's rushed line, song 45's two hand edits and song 29's seed rightly; on the seed it is right by fit while its own forbid 4 (a statement line climbing to its end) marks the kept side, as songwriting foresaw. It misses pair 1 (song 29: verse 4's top against the refrains, a matter of one section against another that no line reading can see) and pair 17 (song 51's chorus chant, where the set-aside side fits a little better by this measure). It also gets pair 21 wrong, which has no reason given and is read apart.

**On the rated seven it fails as a judge.** Song 76 (6.4) does read the worst fit of all, and the line ends there are short (its median last stressed syllable is half the length of the others). But the three nines read worse fits than V3 (5.5) and the Gardener original reads best. The nines were set line by line by hand on production records; this measure, on their notes, does not see what lifted them.

**On moment ratings it says nothing yet:** whether the nucleus carries the line's peak makes no difference to arousal that this sample can see.

## How firm, and what it cannot say

B2 is seven songs, two strengths: as clean as that size allows, and only one kind of damage (even rhythm). B1 is 11 places, one short of the pass mark, and several pairs differ in more than setting, so a right answer is not credit to prosody alone. The `stress` marks are the engine's and the sessions' scansion, not a listener's, and the nucleus is the default rule (no focus word is recorded). B4 is seven songs whose production differs with their notes.

**Standing:** **passes B2** (a check that sees broken settings), **unsettled on B1** (8 of 11, the closest a principle has come under the bench's own rule, beside PR05's 8 of 11 which failed its probe), unsettled on B3, **fails B4**. Like LINE_END_HOLD and STRESS_BEAT, it is a check against broken settings, not yet a judge of songs. What would move it: a second kind of setting damage (k4, the top note on an unstressed syllable, is made) and the McGill or Hooktheory floor away from home, each under its own rule file.
