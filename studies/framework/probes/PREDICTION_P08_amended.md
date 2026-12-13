# PR08's probe line, amended before any PR08 copy is read (test songs, 13 Dec 2026)

**Mantra:** engine checked (research vectors' PR08 page, `principles/PR08_a_leap_implies_its_return.md`; its ruling of 13 Dec 11:56 on test songs' 11 Dec ask); goal (the probe must break what the law values, a leap answered by a turn); mathematics first (this file is committed and pushed before the copies are remade; no PR08 copy has been read by anyone: judging research's queue reaches PR08 after PR10 and PR06b).

## What changes
`PREDICTION_PR01b_PR10.md` chose **the first line, in song order, with a leap of 7 or more inside it (not its last interval)**. On 5 of 7 songs that line's leaps already continued or repeated, so P08_leap_continued was not made there (made on 52 and both Gardeners).

Research vectors' ruling (13 Dec 11:56): **the first line where a leap of 7 or more is answered by a turn.** An unanswered leap cannot be broken further.

**Amended choice (both probe and control use it):** the first line, in song order (`lines_order`), with a leap of 7 or more inside it, not the line's last interval, **whose next interval reverses the leap's direction** (a turn on the very next note, the note P08_leap_continued moves).
- "Answered by a turn" is read as the next note. The page counts a reversal within two notes; the probe moves only the next note, as the page's B2 says, so a line answered only on the second note would not be broken by it.
- If no line in a song qualifies, both are listed as not made.

## Unchanged
- **P08_leap_continued:** in the chosen line, at each leap of 7 or more, the next note turned to continue in the leap's direction by the same interval size (only that note moves).
- **P08_step_ctrl:** in the same line, the first step (1 or 2 semitones) after a step, with no leap of 7 or more within two notes, reversed.
- **Predictions, as the page:** UNANSWERED rises on every song made; the control leaves it unchanged on every song made.
- **One caveat, said now:** where the note after next also turns back, the page's "within two notes" may still count the leap answered, and UNANSWERED may not rise there. That is a reading of the probe against the page, not a reason to choose another line.

## Procedure
`probes.py`'s `p08_line` is changed to the amended choice. Only P08's copies are removed and remade; every other copy must come out byte for byte (checked by git status). The manifest is rewritten. Seeds are as before (md5 of song, probe, strength).
