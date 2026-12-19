# The joined EQUATIONS read on the engine's own thirteen songs: the result (the maintainer, 18 Dec 2026, 05:15 ET; one run under LEDGER.md)

**In one line: on the engine's own songs the joined quantity Q is exact under transposition, falls under damage on 9 songs of 13 (expected 10 or more: missed by one), and reads HIGHER when the song is played backwards on 11 of 13 (expected lower on 9 or more: failed outright).**

| song | mode | metre | Q | damage lower (of 5) | backwards | pick among 20 of its own builds |
|---|---|---|---|---|---|---|
| 65 | major | 4/4 | 2.628 | 5 | lower | 75th |
| 67 | major | 4/4 | 2.472 | 3 | higher | 40th |
| 69 | minor | 6/8 | 2.494 | 5 | lower | 100th |
| 70 | major | 3/4 | 1.884 | 2 | higher | 35th |
| 71 | minor | 6/8 | 2.303 | 4 | higher | 5th |
| 72 | minor | 3/4 | 2.151 | 3 | higher | 40th |
| 73 | minor | 6/8 | 2.303 | 1 | higher | 5th |
| 74 | major | 6/8 | 2.274 | 3 | higher | 30th |
| 75 | major | 6/8 | 1.603 | 0 | higher | 20th |
| 76 | major | 6/8 | 2.248 | 2 | higher | 50th |
| 77 | minor | 6/8 | 2.434 | 5 | higher | 50th |
| 78 | major | 6/8 | 2.192 | 3 | higher | 35th |
| 79 | major | 6/8 | 2.269 | 3 | higher | 20th |

- **R1, damage: 9 of 13** (a majority of five scrambles lower). Expected at least 10. Missed. Songs 70, 73, 75 and 76 are not told from their own scrambles; song 75 on none of five.
- **R2, backwards: lower on 2 of 13.** Expected at least 9. **Failed, and in the wrong direction on 11.** Major and minor songs alike (major 1 of 8 lower, minor 1 of 5).
- **R3, transposition: exact on 13 of 13.** Met.
- **R4, printed:** the engine's pick stands on average at the 39th percentile of its own living builds by Q. The engine's judge and Q do not read the same thing. Spread of Q across the thirteen picks 0.257; within one song's builds 0.126 on average: by Q, two builds of one song differ about half as much as two songs.
- **R5:** Q of each pick is in the table. It ranks no song, and after R2 it should not be read as if it could.

## What this is and is not
- It is the first reading of the joined set on songs it did not make and that were not made up by a generator. Thirteen songs, all from one maker.
- **Where the fault may lie, none of it looked into before writing this, and nothing mended:** (a) the set: its arrow may read the engine's songs as better backwards (the engine places its summit late and ends its lines with held notes; walked backwards those become an early summit and long first notes); (b) the adapter: lines begin at their first sung note and carry the following silence as a tail; instrumental sections are rests; 6/8 is passed as two beats a bar, so most notes sit "between beats"; minor songs are read on a major ladder; (c) the reading of "backwards" itself, which reverses sections, lines and notes together.
- The pattern "nearly all one way" (11 of 13) is not a coin. Something systematic is read, by the set or by the adapter.
- **To the authors:** this is round-2 material and the most direct kind: the engine is the maker the equations are meant to serve. The adapter (studies/equations_engine/adapter.py) and the reader are on luthier-v8-stage1; the songs stay with the maintainer; made-up songs in the engine's shapes (6/8 in two, lines with held ends and tails of silence, a late summit) would let you look for the cause without them.

## The second reading (08:04 ET; declared in LEDGER.md before it was run): compound metres passed as eighths
| | first reading (6/8 as two beats) | second (6/8 as six eighths) |
|---|---|---|
| backwards reads HIGHER | 11 of 13 | **9 of 13** |
| damage lowers Q on a majority of scrambles | 9 of 13 | **8 of 13** |
| transposition exact | 13 of 13 | 13 of 13 |
| the pick's mean percentile among its own builds | 39th | 41st |
- Expected: higher backwards on fewer than 11 but on 5 or more. **Met (9).** Songs 69, 74 and 77 turn to "lower"; song 65 was lower already; the three songs not in compound metre do not change.
- **So the adapter's 6/8 was a small part (two songs of eleven). The fault is mostly the set's, on the engine's shapes,** as the formulas window derived (time away is cheap; the arrow lives only in foresight and held line ends leave it little to see).
- Damage is no better: 8 of 13. Songs 75 and 76 are not told from any of their five scrambles.
- I told the writer at 07:05 that part of the first result was my adapter's doing. By this reading that part is small, and he is told so at noon.

## Third reading (3a), 18 Dec 11:07 ET: the module of record (head-read listener), compound metres as six eighths
Expectations were committed first (LEDGER, third reading). One run. Module: `equations_join_head.py` at formulas ecfdd36.
| Reading | Expected | Came out | First join (eighths) |
|---|---|---|---|
| Backwards higher | 8 to 10 of 13 | **8 of 13** | 9 |
| Damage lower on a majority | 7 to 10 of 13 | **8 of 13** | 8 |
| Transposition exact | 13 | 13 | 13 |
| Pick among own builds | 35th to 50th | 41st | 41st |
All inside the expected ranges: the new listener changes almost nothing on the engine's songs, as it should (it mends variation, not "time away is cheap"). Songs 75 and 76 are still told from no scramble (0 of 5 each). Backwards higher: 67, 70, 71, 72, 73, 75, 76, 79. Full print: RESULT_head_eighths.txt. 3b (NO_BAR) waits for test songs' first reading.

## Third reading (3b), 18 Dec 12:03 ET: the candidate NO_BAR (the bar stream left out), after test songs' first reading
Expectations committed first (LEDGER). One run in each metre form. Module: `equations_join_nobar.py` at formulas ecfdd36.
| Reading | Expected | 6/8 as six eighths | 6/8 in two |
|---|---|---|---|
| Backwards higher | 6 or fewer of 13 | **7** (head: 8) | **8** (first join: 11) |
| Damage lower on a majority | 8 or more | 9 | 9 |
| Transposition exact | 13 | 13 | 13 |
| Pick among own builds | no expectation | 43rd | 41st |
**My expectation for backwards was missed in both forms** (7 and 8 against 6 or fewer), though not by the margin (9 or more) that I set as showing the bar is not the cause. Plainly: leaving the bar out helps a little on the engine's songs (11 to 8 in two; 8 to 7 in eighths; damage 8 to 9) and does not mend them. The cells' large gain (24 to 9 of 24) does not carry over to real engine songs. Still higher backwards in both forms: 70, 71, 72, 73, 75, 76, 79 (two in 3/4, five in 6/8; five of the seven are songs with long held line ends or refrains, which is a guess, not a finding). Songs 75 and 76: told from no scramble, 0 of 5, under every module so far.

## Fourth reading, 18 Dec 13:04 ET: the module of record (NO_BAR, formulas 3daf2bc) with the mode passed
Expectations committed first (LEDGER). One run, six eighths.
| Reading | Expected | Came out | 3b (no mode) |
|---|---|---|---|
| Major songs unchanged | exactly | exactly (8 of 8) | |
| Backwards higher | 4 to 6 of 13 | **6** | 7 |
| 71, 72, 73 turning round | at least two | **two (71, 73); 72 does not** | |
| Damage lower on a majority | 9 or more | 9 | 9 |
| Transposition exact | 13 | 13 | 13 |
**Inside the expected ranges, with one thing I said I would report: song 77 (minor) turned the WRONG way** (lower backwards without the mode, higher with it; told from its scrambles on 2 of 5, was 4 of 5). Songs 69, 71 and 73 are now told from all five scrambles (were 4, 2 and 1). So the mode mends three of the five minor songs clearly, leaves 72 and worsens 77. Still higher backwards: 70, 72, 75, 76, 77, 79. Songs 75 and 76: 0 of 5 scrambles, unchanged under every module.

## Fifth reading and the peak measure, 18 Dec 15:07 ET (expectations and the rule committed first; one run each)
**The peak measure (the formulas window's prediction: the six still higher backwards peak later in the line).** Mean place of a line's highest note, as a share of the line's sounding length:
| | Mean | Songs |
|---|---|---|
| The six (higher backwards) | **0.316** | 70 0.298, 72 0.372, 75 0.190, 76 0.278, 77 0.412, 79 0.346 |
| The seven | **0.328** | 65 0.258, 67 0.260, 69 0.453, 71 0.351, 73 0.252, 74 0.362, 78 0.358 |
Difference −0.012; two of the six above the median (0.346). **By my rule (0.05 or more and four of six above the median): NOT later.** By the formulas window's own line, its explanation is false and the fault stays with the set. All thirteen peak in the first half of the line (0.19 to 0.45), as the paper's Window 124 has it; song 75, the lowest reader of all, peaks earliest.

**5a, `equations_join_mode.py` (the listener closing on the song's own home triad):** every one of the thirteen reads exactly as in the fourth reading, the five minor songs included. Backwards higher 6 of 13 (inside 5 to 7); 72 and 77 unmoved. On the engine's songs this listener changes nothing.
**5b, `equations_join_readmode.py` (the mode read from the notes):** it reads the engine's own mode on **13 of 13** (expected 11 or more), so every reading equals 5a's. The misreadings test songs found on made-up blues and harmonic-minor tunes do not arise on these thirteen.

## Sixth reading, 18 Dec 16:07 ET: partial reversals on the thirteen (module of record, mode passed, six eighths; expectations committed first; one run)
Ratio of Q after the change to Q of the song (above 1 = the changed song reads higher). Full print: PARTIAL.txt.
| Change, alone | Higher, of 13 | Which |
|---|---|---|
| (S) sections in reverse order | 4 | 69 (1.007), 74, **75 (1.63)**, 77 |
| (L) lines reversed inside sections | 4 | 75, 76, 77, **79 (1.26)** |
| (N) notes reversed inside lines | **3** | 67, 70 (1.02), 75 |
| All three (equals path_test's backwards on every song) | 6 | 70, 72, 75, 76, 77, 79 |
- **(N): expected near a coin (5 to 8); came out 3. My expectation was wrong, in the set's favour:** inside the line the set reads the engine's songs the right way round on 10 of 13, unlike the solver's own songs (0.35).
- **(S) or (L): at least four of the six expected; four came out** (75, 76, 77, 79). So on the engine's songs, as on the solver's, the failure sits mostly in the ORDER of lines and sections, not inside lines.
- **Song 75 is its own case:** its sections in reverse order read 1.63 times higher, and it is higher under every change. Songs 70 and 72 (both 3/4) are higher under no single change by more than 2%; only all three together turn them (1.04, 1.09).
- Song 76: lines within sections (1.12). Song 79: lines within sections (1.26). Song 77: both, mildly.
- **Section plans, checked against the records (18 Dec 16:08):** verse-only: 73, 75, 76, 79; all others have a chorus or refrain section. Three of the four verse-only songs are among the six that read higher backwards; 75 and 76 (told from no scramble) are both verse-only.

## Seventh reading, 18 Dec 16:27 ET: the key lifts undone in songs 75 and 70 (a probe; expectations committed first; one run)
| Song | | Q | Backwards (ratio) | Sections reversed | Told from scrambles |
|---|---|---|---|---|---|
| 75 | as written (one key passed) | 1.334 | 1.72 | 1.63 | 0 of 5 |
| 75 | lifts undone | **1.821** | **1.03** | **1.01** | 1 of 5 |
| 70 | as written | 1.730 | 1.04 | 0.97 | 2 of 5 |
| 70 | lifts undone | **1.939** | **0.98** | 0.89 | **4 of 5** |
- **Song 75's outlier reading was the key lifts,** read against the wrong home: backwards 1.72 to 1.03 and sections reversed 1.63 to 1.01, both inside what I expected. It is still a hair higher backwards and told from only 1 of 5 scrambles (I expected 2 or more: missed). So the lifts explain why 75 was extreme, not why it is weak.
- **Song 70 turns the right way round** (0.98) and is told from 4 of 5 scrambles.
- **This was my omission, not the set's fault alone:** the adapter passes one key and I did not say that two songs change key until 16:35 today. But it is also a true gap in the object: the set cannot carry a song that changes key, and a whole-step lift before the last verse or chorus is common music.
- **Counting 70 as mended by a key per section, the thirteen would stand at 5 higher backwards (72, 75 barely, 76, 77, 79)** and the weak readers that remain are the all-verse songs 75, 76 and 79 plus the minor 72 and 77. That count is a probe's, not a reading of record.

## The reading aid on 75, 76 and 79, 18 Dec 17:08 ET (the formulas window's `explain`, 349ea4e; a description; whole print in EXPLAIN.txt)
| Song and form | Q | Worth at the line scale | Worth at the section scale | Effort at the section scale |
|---|---|---|---|---|
| 76 as written | 1.875 | 395 | 37 (0.03 of all) | 4 |
| 76 lines reversed inside sections | 2.096 | **558** | 34 | 4 |
| 79 as written | 2.012 | 417 | 21 (0.02) | 2 |
| 79 lines reversed inside sections | 2.538 | **670** | 21 | 2 |
| 75 as written (one key, two lifts) | 1.334 | 426 | **1** (0.00) | 216 |
| 75 sections reversed | 2.171 | 473 | **666** (0.35) | 216 |
| 75 lifts undone | 1.821 | 430 | 72 (0.06) | 23 |
| 75 lifts undone, sections reversed | 1.844 | 456 | 59 | 23 |
| 75 lifts undone, lines reversed inside sections | 1.922 | 478 | 72 | 23 |
- **76 and 79: it is the LINE scale's worth that moves** (up by 41% and 61%) when the lines inside each verse are put in reverse order; effort at that scale does not change at all. The set pays more for these verses with their last line first.
- **In the verse-only songs the section scale carries almost nothing** (2 to 6% of the worth): every verse is the same matter, so at that size the song never leaves and never returns.
- **75 as written:** read in one key, its two lifts are a journey at the section scale that never comes home (effort 216, worth 1); reversed, it starts away and comes home (worth 666). That is the whole of its extreme reading, and it is the key the object cannot carry.
- **Research vectors' question (16:36): yes.** Lines reversed inside sections read higher on 75 (1.08; 1.06 with lifts undone), 76 (1.12) and 79 (1.26), the three verse-only songs among the six, and on 77 (1.06). Not on 73, the fourth verse-only song (0.92).

## Eighth reading, 18 Dec 19:12 ET (expectations committed first; one run each; formulas at 40c4c95)
**8a, the reading of record with a key for each section** (`equations_join_nobar.py`, mode passed, six eighths; `read.py eighths equations_join_nobar mode keys`):
| Reading | Expected | Came out |
|---|---|---|
| The eleven without a key turn | exactly as the fourth reading | exactly |
| 70 | Q 1.9394 | 1.9394; lower backwards; 5 of 5 scrambles |
| 75 | Q 1.8212 | **1.8328** (not to four places: my hand-undoing moved the Outro's chords as well; the keyed reading is the one of record); still higher backwards; 1 of 5 scrambles |
| Backwards higher | 5 of 13 (72, 75, 76, 77, 79) | **5 of 13, those five** |
| Damage lower on a majority | 10 of 13 | 10 of 13 |
| Transposition | exact | exact on eleven; on 70 and 75 path_test's transpose does not move a section's key. With the section keys moved too, exact (0.0e+00). A note for test songs' yardstick, not a fault of the set. |
**The day on the thirteen, 6/8 in eighths: higher backwards 9, 8, 7, 6, 5; told from scrambles 8, 8, 9, 9, 10.**

**8b, the formulas window's prediction on the shape of a verse: FALSE by the rule I fixed** (it needed 76 and 79 both "second half", 73 not). The highest line of each verse (HEIGHTS.txt): 79, line 5 of 8 in all five verses (second half, by one line); **76, line 3 or 4 of 8 in all six verses (first half)**; 73, line 4, 4, 5, 2, 4 (first half in four of five); 75, line 4 of 8 in all five. So 76 gains from having its lines reversed though its verses peak in the first half. Half of the prediction (79, 73) came out as said; it does not explain 76.

**8c, the alignment listener (`equations_join_align.py`): on the three songs it was built for, it changes NOTHING.** 75, 76 and 79 read exactly as under the module of record (Q, backwards, scrambles); only 71 and 73 move, slightly. Backwards higher stays 5 of 13 (I expected 4 or fewer and at least two of the three to turn: wrong). Held share by section, both listeners alike: 75: 0.00 in every section; 76: 0.00 0.00 0.31 0.19 0.00 0.23; 79: 0.00 0.00 0.19 0.12 0.15.
- **Why, from the records (a fact from the engine's side):** research vectors' diagnosis was that a new verse's words split or merge notes, so verses differ in length. In the engine's songs they do not. **Every verse of 76 has 52 notes, of 79 has 56, of 75 has 60, and verse 2 has the same pitches as verse 1 note for note (1.00) in 75, 76, 77, 78, 79. What changes from verse to verse is the RHYTHM:** only 0.00 to 0.23 of the notes keep their exact place and length. The engine sets each verse's words to the same tune with different note lengths. So the listener, which cuts its units where a lengthened note closes a fall, cuts each verse in different places and then finds nothing the same. Alignment by notes added and dropped does not reach that.

## Ninth reading, 18 Dec 22:04 ET: the line-cut listener (`equations_join_lines.py`, formulas 6eba79f) on the thirteen (expectations committed first; one run)
| Reading | Expected | Came out | Module of record |
|---|---|---|---|
| Of the five (72, 75, 76, 77, 79), turning the right way | fewer than two | **none** | |
| Backwards higher | 4 or 5 of 13 | **6** (the five, and 71 turns the WRONG way) | 5 |
| Damage lower on a majority | | 10 of 13 | 10 |
| Held share in later verses | 0.5 or more in most | **0.2 to 0.4** in 76 and 79; 75: 0.16 in verse 2, 0.00 after | 0.00 to 0.31 |
- **The formulas window's prediction held** (fewer than two turn): a song walked backwards repeats its verses just as well, so a listener that holds verses pays both ways alike. **Recognising the verses is not what the backwards readings want.**
- **My expectation of how much would be held was wrong:** even cut at line ends, with the same count of notes and the same pitches, the listener holds only a fifth to two fifths of a later verse (76: 0.22 0.39 0.32 0.25 0.32; 79: 0.32 0.33 0.29 0.27; 73: 0.46 0.73 0.22 0.53), and almost nothing of 75 (whose later verses are altered more: same pitch as verse 1 on 0.17, 0.12, 0.03 of notes in verses 3, 4, 5 even allowing for the lift).
- Small gains forwards: 76 is told from 2 of 5 scrambles (was 0), 75 from 2 (was 1), 77 from 3 (was 2). Losses: 69 from 3 (was 5), 72 from 2 (was 3), and 71 now reads higher backwards.
- With test songs' reading (false by its own line on made-up songs), this candidate does not serve the engine's songs either.

## Tenth reading, 18 Dec 23:06 ET: TREND on the thirteen, and research vectors' diagnostic (expectations committed first; one run)
**TREND (`equations_join_trend.py`, formulas 6eba79f; already false by its own line on made-up songs, damage 0.73, and dropped by both authors):**
| Reading | I expected | Formulas expected | Came out | Module of record |
|---|---|---|---|---|
| Backwards higher | 4 to 7 of 13 | fewer than 5 | **3 of 13** (72, 76, 78) | 5 |
| Told from scrambles (majority) | fewer than 10 | | 9 of 13 | 10 |
| 76, lines reversed inside sections | under 1.10 | no gain | **1.02** (was 1.12) | |
| 79, the same | under 1.10 | no gain | **0.97** (was 1.26) | |
- **On direction it is the best reading of the engine's songs yet,** and both of the formulas window's expectations for the thirteen held; mine for backwards was too gloomy. 75, 77 and 79 turn the right way; 78 turns the wrong way; 72 and 76 stay.
- **On damage it is worse where it matters:** 72, 75 and 76 are each told from 1 of 5 scrambles, 74 from 2 of 5 (was 4). The same thing test songs saw: a scramble's falls wander, and TREND pays them.
- **What this says, and no more:** the fault the formulas window found on a bare line (a homecoming with steps back is read as many small returns) IS at work in the engine's songs, whose lines are not random walks. The mend as written also pays random wandering, so it cannot stand. A form that pays a wandering fall only when it is a real homecoming is not yet written. The authors' to weigh; nothing is un-dropped by me.

**research vectors' `diag_held.py` (reads no score) on 75, 76, 79 as the join reads them (section keys folded into one key by the set's own `_one_key`); lines after the first section; whole print in DIAG_HELD.txt:**
| Song | HELD | CHORD (pitch agrees, chord under the note does not) | PITCH (chord agrees, pitch does not) | BOTH | LEN |
|---|---|---|---|---|---|
| 76 | 21 | 10 | 9 | 0 | 0 |
| 79 | 19 | 7 | 6 | 0 | 0 |
| 75 | 2 | 6 | 22 | 5 | 1 |
No note anywhere without a chord. In 76 and 79 about half the later lines are held and the rest split evenly between the chord moving under the same pitches and the pitches themselves differing. **75 is different in kind:** its verse 2 is verse 1's pitches (unheld by CHORD), but its verses 3, 4 and 5 are mostly PITCH: after its lifts the engine wrote those verses with different notes, not the same tune moved up. (Seen also in my note-for-note comparison: 0.03 to 0.17 of pitches the same even allowing for the shift.)

## Eleventh reading, 19 Dec 00:07 ET: PAIRS on the thirteen; 75's shift flags (expectations committed first; one run)
**PAIRS (`equations_join_pairs.py`, formulas e396fc3; not false by its lines on made-up songs, test songs 00:03):**
| Reading | Formulas expected | I expected | Came out | Module of record |
|---|---|---|---|---|
| Backwards higher | fewer than 5 | 4 to 6 | **4 of 13** (67, 72, 77, 79) | 5 (72, 75, 76, 77, 79) |
| Told from scrambles (majority) | 10 or more | 9 to 11 | **7 of 13** | 10 |
| 76, lines reversed inside sections | under 1.10 | not both under | **0.92** | 1.12 |
| 79, the same | under 1.10 | | **1.03** | 1.26 |
| 75, the same | | | 0.94 | 1.08 |
- **Direction: the formulas window's expectations held** (4 higher backwards; 76 and 79 no longer gain from reversed lines; I was wrong to doubt the second). 75 and 76 turn the right way; 67 turns the wrong way; 72, 77, 79 stay.
- **Damage: its expectation failed, and badly on the engine's songs:** told from scrambles on only 7 of 13 (72: 0 of 5; 67: 1 of 5; 69, 70, 76, 77: 2 of 5). Not one of its stated false-if lines (those were damage on made-up songs, a clone mark, the nursery, more than 5 backwards), but its own expectation of "10 or more" is missed by three.
- **Read together with TREND (3 higher backwards; scrambles 9):** both changes that mend the direction of the engine's songs lose their scrambles. The fault at the rung between line and section is real on these songs; neither form of the mend keeps what the module of record had.

**75's shift flags (research vectors' `diag_held.py` at its head; DIAG_HELD_75_shift.txt):** of the 22 PITCH lines none is one constant shift; the best single shift accounts for 0.25 to 0.43 of a line's notes, and it is a different shift from line to line (+0, +2, +3, +7). **So the fold of section keys is not leaving pitch on the old home: 75's verses 3 to 5 are different notes,** as my note-for-note comparison said. The listener is right to call them unheld.
