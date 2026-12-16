**Mantra: engine checked (IDENTITY.md version 5, sections 8.2, 8.5 and 8.12; test songs' WHOLE_SONG_YARDSTICK.md with its floor amendment; judging research's 18:24 list of whole-song benches: T1's copies, J2's within-artist rows, the rated records; no record opened by me); goal (to find out whether the floor of IDENTITY 8.12 says something true of whole songs before the engine leans on it); mathematics first (this file is committed before any reading; every figure in IDENTITY.md is from made-up songs).**

# WHOLE_FLOOR_READING: the join as a floor, on the whole-song benches

*The formulas window, 16 Dec 2026. For judging research, at its own time. It is a reading of a whole-song definition, not a rule for a line, a hook, a refrain or a syllable. Nothing here ranks one sound song above another.*

## What is read
- **Code:** `reports/formulas/code/identity_own_bound.py` at the commit that carries this file.
  - `own_and_bound(lines, world)["I"]`: bits; higher is more itself.
  - `whole_floor(lines, world)["PASS"]`: true when I is above every one of 20 seeded copies of the song with pitches shuffled inside each line.
- **Record form:** the sung line only. `lines` is a list of lines, each a list of (onset in beats, length in beats, MIDI pitch).
  - A line is the record's own sung line.
  - Where a record marks no lines: a line ends at a rest of one beat or more. Where that gives fewer than four lines, the song is out and is counted as out.
- **World:** for each song, every other song of the same bench, in the same form. Never a hold-out, never a banked song. A copy of a song is never in that song's own world, except in reading C.

## Reading A. The controls (yardstick (d)), on every song
Transposed a whole tone; a bar of silence first. **Exact, tolerance 0.** A failure on any song voids B to D.

## Reading B. Gross damage (yardstick (b), kind k6 only), on T1's songs less song 70
- **Claim:** the song reads above its copy with random pitches, at both strengths. And the copy fails the floor.
- **Kill:** any song whose k6 copy reads I at or above the song's. One exception kills (the yardstick's mark).
- Printed beside, not judged: how many k6 copies pass the floor.
- **Out of scope, said in IDENTITY_STEP0.md before any run:** k1 and k2 (order), k13, k5, k12, and every kind that touches words, chords or stress.

## Reading C. The clone (the floor's first use)
- For each song, a near copy is made by the harness: the song transposed a tone, with one pitch in each of two lines moved a semitone. The copy is read **with the song in its world**.
- **Claim:** the copy fails the floor on every song.
- **Kill:** a copy passes on more than one song in ten.

## Reading D. The transplant (the claim about music), on the real songs of the bench
- For each song a transplant is made by the harness, seeded: half of its line types, chosen at random, are each replaced, wherever they are sung, by a line of the nearest length from another song of the bench, moved to begin on the pitch of the line it replaces. So the form is kept and half the matter is foreign.
- **Claim:** a whole song's unlike lines share matter that no other song has. So the song reads above its transplant.
- **Verdict:** the share of songs with I(song) > I(transplant), one transplant a song.
  - **Kill: the share is not above one half** by a one-sided sign test at 0.05. Then real songs are no more whole, in this sense, than their own half-foreign copies, and IDENTITY 8.12's claim about music is withdrawn. The floor would remain a check for clones only (reading C).
  - **Not killed** is support for one thing only: that real songs' lines quote each other more than they quote other songs' lines. It does not show the floor finds good songs.
- Printed beside, not judged: the share of real songs that pass the floor; the same for our own usable records; Spearman's ρ of I with the sung-note count.
- **Power, said beforehand:** with n songs the sign test needs about 0.5 + 0.82/√n to pass (15 of 20; 59 of 100). Under 20 songs a kill is under power and is to be printed as "not passed, thin".

## What I expect, before any reading
- A: exact. B: lower on every song. C: no copy passes.
- D: I expect a pass, and I hold it loosely. The world of a bench is small, so nearly every stretch is "own" and the reading leans on the song alone (IDENTITY 8.5). If D passes only because the world is small, the printed ρ with length will be high, and I will say so.
- Our own records: I do not know whether they pass the floor. If most fail, either the engine writes songs whose lines do not quote each other or the floor is wrong, and D tells which.

## What no outcome licenses
- Ranking songs by I. IDENTITY 8.9 to 8.12: pushed, I is a recipe of form. It is read here as a threshold and as a difference between a song and its own damage.
- Any claim about the 10:28 or 18:24 kills. This reading has nothing to say on boldness and hearings.
