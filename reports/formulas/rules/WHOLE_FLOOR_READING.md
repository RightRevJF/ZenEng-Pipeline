**Mantra: engine checked (IDENTITY.md version 5, sections 8.2, 8.5 and 8.12; test songs' WHOLE_SONG_YARDSTICK.md with its floor amendment; judging research's 18:24 list of whole-song benches: T1's copies, J2's within-artist rows, the rated records; no record opened by me); goal (to find out whether the floor of IDENTITY 8.12 says something true of whole songs before the engine leans on it); mathematics first (this file is committed before any reading; every figure in IDENTITY.md is from made-up songs).**

# WHOLE_FLOOR_READING: the join as a floor, on the whole-song benches

*The formulas window, 16 Dec 2026. For judging research, at its own time. It is a reading of a whole-song definition, not a rule for a line, a hook, a refrain or a syllable. Nothing here ranks one sound song above another.*

## Mended before any reading (16 Dec 18:4x), after my own dry run on made-up benches
The first form of this file (18:34) had two faults that `code/whole_floor_dry.py` showed on made-up songs. No one had read it.
- **Raw I is not to be compared between two different songs, or between a song and its damage.** It has a chance floor that is higher the wilder the notes, so a random-pitch copy read *above* a made-up song of unrelated lines on 24 of 24. Comparisons are now made by **EXCESS** (I less the mean I of the song's own 20 scrambled copies) or by the floor's PASS.
- **The transplant's donors were in the world,** so a foreign line was "common" by construction and every song beat its transplant whatever it was (24 of 24 on a bench of unrelated lines). Donors are now held out of the world for both readings, and the verdict is read line by line.
- After the mends the dry run tells the two made-up benches apart: D is 24 of 24 on songs whose lines share matter and 10 of 24 on songs of unrelated lines.

## Mended a second time before any reading (16 Dec 18:5x): three streams
The code matched exact stretches of pitch and length together, so one rhythm sung to new pitches, the commonest binding in song, was invisible to it (IDENTITY.md 8.13; on made-up songs 1 of 20 against 20 of 20 once the rhythm is matched alone). Lines are still told apart by the whole note. Sharing is now looked for three ways: `in_stream("both" | "pitch" | "rhythm", …)`.
- **Readings A and C are unchanged** (they are read with both matched).
- **Reading B** is read on each stream where the song passes that stream's floor.
- **Reading D's verdict of record is now over the three streams**, at 0.05 ÷ 3 each: **not killed if the share is above one half on at least one stream; killed if on none.** The three shares are printed apart, and which stream carried it is part of the answer.
- **The floor of record for a real record is `whole_any()`**: a pass on any stream, 60 scrambles each.

## Added 16 Dec 20:3x, still before any reading: what test songs' readings change here
- On generator songs `whole_any` could not tell a song from that song with its pitches shuffled (IDENTITY.md 8.14). **So reading B is to be read stream by stream and printed as three rows; "passes on any stream" is not to be used as the floor in B.** A random-pitch copy is expected to fall on the both and pitch streams and is not expected to fall on the rhythm stream, and that row is printed and not judged.
- Readings A, C and D stand as written.

## What is read
- **Code:** `reports/formulas/code/identity_own_bound.py` at the commit that carries this file. `code/whole_floor_dry.py` holds the making of a near copy and a transplant, to be used as written.
  - `whole_floor(lines, world)` returns `PASS` (I above every one of 20 seeded copies with pitches shuffled inside each line), `I`, and `EXCESS` (I less the mean of those 20).
  - `belonging(lines, world)` returns, for each line type, the bits by which the song's other lines explain it beyond the world.
- **Record form:** the sung line only. `lines` is a list of lines, each a list of (onset in beats, length in beats, MIDI pitch).
  - A line is the record's own sung line.
  - Where a record marks no lines: a line ends at a rest of one beat or more. Where that gives fewer than four lines, the song is out and is counted as out.
- **World:** for each song, every other song of the same bench, in the same form. Never a hold-out, never a banked song. A copy of a song is never in that song's own world, except in reading C. Reading D has its own world (below).

## Reading A. The controls (yardstick (d)), on every song
Transposed a whole tone; a bar of silence first. **I exact, tolerance 0.** A failure on any song voids B to D.

## Reading B. Gross damage (yardstick (b), kind k6 only), on T1's songs less song 70
- **Read only on songs that pass the floor**, and the count of those is printed first. A song whose lines do not quote each other has nothing here to lose, and the measure claims nothing about its damage.
- **Claim:** for each such song, its k6 copy reads lower in EXCESS, at both strengths.
- **Kill:** any exception (the yardstick's mark).
- Printed beside, not judged: how many k6 copies pass the floor. By chance alone a copy passes about one time in 21.
- **If fewer than half of the songs pass the floor, B is printed as "thin" whatever it shows.**
- **Out of scope, said in IDENTITY_STEP0.md before any run:** k1 and k2 (order), k13, k5, k12, and every kind that touches words, chords or stress.

## Reading C. The clone (the floor's first use)
- For each song a near copy is made (`near_copy` in the dry-run file): the song transposed a tone, with one pitch moved a semitone in each of two line types. The copy is read **with the song in its world**.
- **Claim:** the copy fails the floor on every song.
- **Kill:** copies pass on more than one song in ten.

## Reading D. The transplant (the claim about music), on the real songs of the bench
- For each song the other songs are split at random, seeded, into donors and world. **Donors are in no world.**
- A transplant is made (`transplant` in the dry-run file): half of the song's line types, chosen at random, are each replaced, wherever sung, by a donor line of the nearest length, moved to begin on the pitch of the line it replaces. The form is kept and half the matter is foreign.
- **Claim:** a whole song's own lines belong to it more than foreign lines put in their place. For each song: the mean `belonging` of the lines taken out, read in the song, is above the mean `belonging` of the foreign lines, read in the transplant. Both against the same world.
- **Verdict:** the share of songs where that holds, one transplant a song.
  - **Kill: the share is not above one half** by a one-sided sign test at 0.05. Then real songs' lines belong to them no more than strangers' lines do, in this sense, and IDENTITY 8.12's claim about music is withdrawn. The floor would remain a check for clones only (reading C).
  - **Not killed** is support for one thing only: that real songs' lines quote each other more than foreign lines quote them. It does not show the floor finds good songs.
- Printed beside, not judged: the share of real songs that pass the floor; the same for our own usable records; Spearman's ρ of EXCESS with the sung-note count.
- **Power, said beforehand:** at 0.05 ÷ 3 a stream's sign test needs about 0.5 + 1.06/√n to pass (18 of 24; 61 of 100). Under 20 songs a kill is under power and is printed as "not passed, thin".

## What I expect, before any reading
- A: exact. C: no copy passes.
- B: lower on every song that passes the floor. How many of T1's songs pass I do not know.
- D: I expect a pass, and I hold it loosely. A bench's world is small, so nearly every stretch is "own" and the reading leans on the song alone (IDENTITY 8.5).
- Our own records: I do not know whether they pass the floor. If most fail, either the engine writes songs whose lines do not quote each other or the floor is wrong, and D tells which.

## What no outcome licenses
- Ranking songs by I or by EXCESS. IDENTITY 8.9 to 8.12: pushed, I is a recipe of form. It is read here as a threshold and as a difference between a song and its own damage.
- Any claim about the 10:28 or 18:24 kills. This reading has nothing to say on boldness and hearings.

## Read 17 Dec 10:17 ET by judging research (WF_whole_floor/RESULT.md on judging-research at e80135ca; one run; mapping first)
- **A holds** (exact, 22 songs, all streams). **C holds** (0 of 22 near copies pass).
- **B: KILLED** on both judged streams (12 of 14 and 10 of 12; four songs' random-pitch copies read above the song). The floor is not a check on damage. Cause, found afterwards on made-up songs and recorded in IDENTITY.md 8.17: the scrambled self shuffles pitches, which turns steps into leaps.
- **D: not killed** (both 15 of 16; rhythm 14 of 16; pitch 12 of 16, under its bar). Support for one thing only, as written above.
- This file is closed. A floor with another scrambled self is another floor and would need its own file.
