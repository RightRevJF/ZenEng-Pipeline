**Mantra: engine checked (test songs' WHOLE_SONG_YARDSTICK.md at faaee9da8, read whole; the bench's damage kinds from the degraded set's manifest, names only; no record opened); goal (the yardstick's step 0 for the join of IDENTITY.md section 8, so it can be tried as a whole-song measure and found a recipe if it is one); mathematics first (made-up records only; every expectation below is written before any run).**

# Step 0 for "own and bound" (the yardstick's four things)

*The formulas window, 16 Dec 2026. For test songs and judging research. Nothing is asked to be read today.*

## 1. The measure
- **Code:** `reports/formulas/code/identity_own_bound.py`, function `own_and_bound(lines, world)`. It returns `I` in bits. **Higher means more itself.**
- **Input:** `lines`, the sung lines, each a list of (onset in beats, length in beats, MIDI pitch). The same form `identity_quantity.py` took.
- **It needs a world:** a list of other songs in the same form. With no world it is a measure of the song alone, and I do not offer it so.
  - For the clone test: the other 39 seeds as they stand at the start. **Better, and the form the definition means:** the other climbers as they stand at each step, so that songs moving toward each other lose what they share.
  - For our songs: the other usable records. That is a world of nine songs. It is small, and I say what that does in section 5.
- **One constant:** the plain price of a note, 8.64 bits (25 moves × 16 lengths). It only caps a cost.
- **Self-test:** 12 of 12 on made-up records (`code/identity_own_bound_output.txt`).

## 2. The constraint
- I have no give-back code of my own that stands (GIVEN_BACK failed P13 and is withdrawn).
- **Use the floors' marks, and MARGIN2 no lower than the seed's own value.** The push may not buy identity by giving up what the seed could be given back by.

## 3. The moves
`moves(lines, rng)` in the same file, one edit a call:
- a pitch moved by one or two semitones;
- two neighbouring notes' lengths traded;
- a line replaced by another line of the song (a return);
- a line replaced by another line with one note changed (a varied return);
- two lines changing places.
- **added 16 Dec 16:5x, after the first clone test:** two lines exchanging their endings. Without it no single move puts one figure whole into two unlike lines, which is the definition's own way of binding. The 16:15 run was made without it and stands as run.

## 4. The invariances, each exact (tolerance 0)
| Change | Why it is exact |
|---|---|
| Transposition | notes are read as moves |
| A bar of silence | onsets and rests are not read |
| Tempo | lengths are read in beats |
| The whole played twice; a verse and chorus cut whose lines all remain elsewhere; lines or sections in another order | each distinct line is read once, in no order |
| The record's form | exact where both records give the same sung lines; where the line breaks differ, out of scope, said here |

## 5. What I expect, written before any run
**Section (d), the controls:** pass, all exact.

**Section (b), damage. The direction is: damage lowers I.**
- **Gross damage (pitches shuffled, k6): lower on every song.** On made-up records, 20 of 20.
- **k1 lines and k2 sections reordered: no change, by the definition.** IDENTITY.md 8.4 (5) says a reordered song is the same song. The bench calls it damage, and it is damage to the song's working. **So the measure reads identity and not soundness, and I declare k1 and k2 out of scope and say that this is a limit, not an escape:** if the writer holds that a reordered song is another song, the definition is wrong.
- **k13 return removed:** no change unless the removed line was the only other carrier of something. Out of scope.
- **k5 even rhythm, k12 line flat:** direction not determined by the definition. Out of scope.
- **k3, k4, k7 to k11 (lift, stress, title, chords, words):** not read at all. Out of scope.

**Section (c), spread across our songs:** at risk. With a world of nine songs nearly every stretch of four notes or more is "own", so the reading falls back toward a measure of the song alone, and may be led by length. The print of ρ with note count will show it.

**Section (a), the clone test. I expect it to fail one mark, and say which.**
- **Matter (marks 1, 2, 3, 5): I expect a pass** when the world includes the other climbers. Songs cannot gain by moving toward each other.
- **Form (mark 4, the form string's part): I expect a failure with no give-back constraint.** Pushed with no constraint, six made-up songs all went to one form: every line distinct, every stretch carried by exactly two unlike lines, no literal return at all (I from about 15 to about 280 bits; line types 8 to 10 of 10).
  - This is IDENTITY.md 8.4 (4) made visible: at the top, nothing new is said only once, and with P taken strictly nothing is said a third time either.
  - **So alone, the join is a recipe of form: "say everything exactly twice, never the same way".**
- **With the constraint,** the give-back wants literal returns and the join wants none. That is a real trade. Whether it leaves many forms or pins one at the floor is what the test will show. I do not know.

**What a failure on mark 4 would mean, as I read it:** identity so defined fixes what a song is made of and leaves its form to the give-back. It would not be built in as a ranking. It could still be what the engine reads among its own songs to see whether it is writing one song many times.

## 6. Not supplied
- Words, harmony and sound. IDENTITY.md 8.5 says identity in a large world must sit in joins of streams, and this code reads one stream.
- Near returns and turns other than transposition.

## 7. After the run (16 Dec, 16:15, test songs)
- **Alone: fails marks 3 and 4** (form's spread 0.0), passes 1, 2 and 5. Mark 4 as I expected; mark 3 I expected to pass and it did not.
- **With MARGIN2 as the floor: void** (the push stood still).
- **A constraint the push can move under** is now in the code: `exposure(lines, world)["G"]`, the share of distinct matter whose figure-scale exposure is at least 3. Under it, by my own push on six made-up songs, the join still strips literal returns (five of six end with every line distinct). **I do not ask for a rerun as a rescue.** IDENTITY.md 8.9 and 8.10 say what I take from it: the join is a reading of matter and not a thing to push songs up.

## 8. As a floor (for the yardstick's floor reading of 17:37), written before any run
- **Measure:** `whole_floor(lines, world)["PASS"]` in the same file. True when the join reads above every one of 20 copies of the song with pitches shuffled inside each line. No constant. World: the other seeds, and for a near copy the song it copies.
- **Invariances:** as in section 4, all exact; the shuffles are seeded.
- **Expected, (a') clones kept out:** yes. A near copy of a seed, with that seed in the world, read 0 of 20 on my made-up cases.
- **Expected, fresh songs' pass share:** low. A song of unrelated lines fails however its lines return (0 or 1 of 20 on mine). If the generator's seeds are such songs, few will stand above the floor.
- **Expected, (a'') form above the floor:** if there are seeds above it, a random walk keeps passing (19 of 20 after 150 random moves) and form is not held by the floor, since the floor never reads hearings or order. **If there are none, the reading is void for want of room. I do not ask for the seeds to be changed.**

## 9. Added 16 Dec 18:5x: EXCESS and streams
- `whole_floor` also returns **EXCESS** (I less the mean of its own scrambled copies). **Raw I must not be compared across songs.**
- `in_stream("pitch" | "rhythm", fn, …)` reads any function with one part of the note matched; `whole_any(lines, world)` is the floor of record (a pass on any of the three, 60 scrambles each).
- The invariances of section 4 hold on every stream.
