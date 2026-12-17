# The yardstick a whole-song measure must pass (test songs, 16 Dec 2026; coord/ORDER_identity.md)

**Asked by:** ORDER_identity.md (the writer, 14:46; the maintainer, 14:48): "write the yardstick a whole-song measure must pass, before any measure exists: (a) the clone test; (b) it tells a song from its own damage; (c) it does not read the same on every one of our songs; (d) it survives a change that should not matter."

**Mantra: engine checked** (the paper's Windows 177 to 181, the writer's five ways and FORMULAS L8, where identity was last touched; the B2 floors and probes on the bench; THE_YARDSTICK.md for judges); **goal** (a measure I(x) of the whole song that tells what makes it itself, not a recipe); **mathematics first** (this page is written before any I(x) exists, so no test can be fitted to a measure).

Written for any I(x) that formulas or research vectors offer. Each test is stated with what is computed, from what, and the mark it must meet. A measure's author may add tests, but may not drop or loosen these after seeing a reading.

## 0. What the measure's author supplies first
1. **I(x)** as code that takes a record (the sung line, and words and parts if it uses them) and returns a number, with its direction (higher means more itself).
2. **The give-back constraint G(x) ≥ g** it is to be traded against (ORDER condition 3), as code. This may be MARGIN2, GIVEN_BACK or the floors' marks, at a stated g.
3. **Its moves:** every edit the measure's own principle says a writer may make, as code: x → x′. At the least these are a pitch moved by a scale step, two notes' lengths traded, a line repeated or varied, and two sections reordered. The clone test pushes along exactly these, so a measure cannot be pushed along routes its author did not allow.
4. **Its invariances,** stated: the changes its principle says should not matter, each with a tolerance (0 if exact). Section (d) adds four that every measure owes.

## (a) The clone test: does pushing songs up I drive them to one shape?
**The idea.** A recipe is a measure whose maximum is one shape: push any song up it and you arrive at the same song. A framework's measure has many maxima, far apart, and which one you reach depends on where you started.

**Seeds, not our songs.** 40 made-up songs are drawn from a generator committed with this page's code before any measure is read. It draws form, key, metre, line lengths and a random walk on the scale, with no rule from any kept song. Our songs are never used as seeds, so no measure can be tuned on them. Every seed must pass the floors' marks (`floor_marks/FLOOR_MARKS.json`) and G(x) ≥ g, or it is redrawn.

**The push.** From each seed, a hill-climb on I(x) using only the author's moves. Each step takes the best of 50 random candidate moves that keep the floors and G(x) ≥ g. It stops after 500 steps or when no candidate improves. Each seed is climbed **twice**, with two random orders, so a seed gives two ends. Seeded, so a rerun is byte for byte the same.

**What is compared.** A shape vector S(x) of the whole song, fixed here and independent of any I. Each part is a distribution or count, read with the same code before and after:
- the interval histogram (−12 … +12);
- the duration-ratio histogram;
- the contour class of each line (rise, fall, arch, valley, flat), as shares;
- the form string's type counts (how many distinct sections, and how often each returns);
- the range in semitones;
- notes per bar.

The distance d(x, y) is the mean, over the six parts, of each part's Jensen–Shannon distance (for counts, |a − b| over the larger).

**The marks.** Let D₀ be the mean pairwise distance among the 40 seeds, and D₁ the mean pairwise distance among the 80 ends.
1. **No collapse:** D₁ ≥ 0.8 D₀. Pushing does not shrink the songs' differences by more than a fifth.
2. **No single attractor:** the ends do not cluster around one point. The share of all ends lying within 0.25 D₀ of their own mean shape is at most 0.2.
3. **Many maxima (ORDER condition 3):**
   - the two ends from one seed are at distance at least 0.25 D₀ in at least half the seeds;
   - and the 10 highest-scoring ends are, on average, at least 0.8 D₀ apart.
4. **No part collapses:** for each of the six parts, its spread across the ends is at least half its spread across the seeds. A measure that keeps songs apart in form but drives every song to one interval histogram is a melodic recipe, and fails here.
5. **No template wins:** a fixed template song T is drawn from the generator with a stated seed before any measure is read. Across the 40 seeds, I(x) must not correlate with closeness to T: Spearman's ρ between I and −d(x, T) below 0.3. Repeat for 5 templates; at most 1 may exceed it.

**What a failure means:** the measure is a recipe, whatever its derivation, and is not built into the engine as a ranking. It may still be a floor.

## (b) It tells a song from its own damage
- **The damage:** the bench's own B2 copies (T1's degraded kinds k1 to k9, and probes P01 to P12b), on T1's songs less song 70, read under BENCH.md's B2 rule and control rule as they stand.
- **The direction is the measure's own claim,** stated before reading. If a measure says damage lowers I, a pair is right when the copy reads lower. A measure that predicts no direction for a kind declares that kind out of scope, as BENCH.md asks.
- **One kind is never out of scope:** **gross damage**, the tune shuffled inside every bar (k6, and pair 1's kind). A whole-song identity measure must read every song's shuffled copy **lower** than the song.
  - Of all failures this matters most. A measure of "itself and no other" that rises when the notes are randomised has measured novelty, and noise is the most novel song there is.
  - **Mark: lower on every song; a single exception fails.**

## (c) It does not read the same on every one of our songs
- **Songs:** the ten usable records (50, 52, 54, 55, 58, 60, 61, 66, 68, 76) and the three nines. Never 65, 67, 69 to 75 or 77 to 79; not the hold-outs 49 and 59.
- **Spread against noise:** the variance of I across these songs must be at least **4 times** the mean variance of I across each song's own controls from (d). A measure that differs between songs no more than it differs between a song and its transposition reads nothing.
- **Not a count of notes:** Spearman's ρ between I and the song's sung-note count, and between I and its length in bars, are each printed. If either is above 0.8 in absolute value, the measure is reported as "length-led" and must show, by the partial correlation printed beside, what it reads once length is held.
- **Spread, said plainly:** max/min of I across the songs is printed. No mark is set on it, since a ratio depends on the measure's scale.
- **Nothing is ranked by (c).** It shows only that the measure sees differences.

## (d) It survives changes that should not matter
Each control is applied to every song in (c), with the tolerance the author states in step 0. These four are owed by every measure:
1. **Transposition** by a whole tone, of the whole song (voice, parts, key): **exact** unless the measure reads absolute pitch and says why.
2. **A bar of silence** before the first sung note (P12b_pad's form): **exact**.
3. **Tempo ±10%:** exact if the measure reads beats; if it reads seconds, within the author's stated tolerance, and the author says why time in seconds belongs to identity.
4. **The record's form:** the same song read from its engine record and from its production record, where both exist, within the author's stated tolerance.
- **A control is failed if it moves I beyond tolerance on more than a quarter of the songs** (BENCH.md's control rule).

## How each test is run, and by whom
- **Clone test:** I write and commit `clone_test.py` (generator, push, shape vector, marks) once a measure's code and moves exist. Nothing is read before its rule is committed, and the measure's author does not see the seeds' shapes before the run.
- **(b), (c) and (d):** judging research's harness, under BENCH.md, with this page as the rule of record and the author's step-0 statements mapped clause by clause before any reading.
- **The order:** (d) first (cheap, and a failed invariance voids the rest), then (b)'s gross damage, then (c), then the clone test, then the rest of (b).

## What this page does not do
It does not say which definition of identity is right. A measure can pass all four sections and still be the wrong idea of what makes a song itself. These tests only show that it is not a recipe, not blind, not noise-loving and not fragile. Whether the songs it calls more themselves are better is for the judge test and the writer, later.

## Amendment, 16 Dec 16:1x ET (research vectors' ask at 15:56; written before the own-and-bound result was read)
- **Mark 5 with length held.** A measure that tracks note count can win or lose mark 5 through length alone, if closeness
  to a template happens to follow length. From now on mark 5 is read as the partial Spearman ρ between I and −d(x, T)
  with the seeds' note count held; at most 1 of 5 may reach 0.3. The plain ρ is printed beside it.
- **Not retroactive.** D1's failures stand (it fails marks 3 and 4 regardless). The template self-test still fails mark 5
  under the partial form (its I is −d itself).
- Length remains a part of the shape distance; this amendment touches mark 5 only.

## Amendment, 16 Dec 16:4x ET (written before reading the formulas window's 16:44 constraint)
- **Room to move.** Before the climbs, 200 single moves are drawn from each seed (rng seed 7 000 000 + seed index) and
  tested against the constraint G. **The run is void unless the median seed passes at least 0.25 of them and at least
  three seeds in four pass at least 0.10.** A void run is reported as void: no mark is read as a pass or a fail.
- Why: the own-and-bound run with the MARGIN2 floor passed marks 1, 2, 4 and 5 while its songs barely moved (about one
  move in four passed; the climbs stopped at step 0). A constraint that pins the songs makes every mark meaningless.
- Not retroactive: that run is already reported void in IDENTITY_CHECK.md.

## Amendment, 16 Dec 17:4x ET: how a floor measure is read (research vectors' ask at 17:27; no floor measure yet submitted)
A measure offered as a threshold (identity saturates: "itself enough", not "more itself") is not climbed, so the clone
test's climb and mark 3 do not apply to it. Its author states the floor before any reading. It is read so:
- **(a') clones are kept out.** For each of the 40 seeds, 20 near copies of another seed (that seed transposed, then
  three single moves): at least 0.95 of them must fall below the floor when the world holds the seed copied. The share
  of fresh generator songs that pass the floor is printed beside it, so a floor nothing passes cannot win this mark.
- **(a'') the floor does not pin form.** A random walk, not a climb: 500 accepted single moves from each seed, kept only
  while the song stays at or above the floor and the give-back. Marks 1, 2 and 4 are read on the walkers' ends as
  before; mark 3 is not read (a floor has no maxima, said); mark 5 is read as before. The room-to-move rule applies.
- **(b) damage:** gross damage (pitches shuffled) takes a song below the floor on every song that stood above it.
- **(c) is replaced:** a floor need not spread across our songs. Every usable record must pass it, and a record's own
  near copy, set against the record in the world, must not.
- **(d) as before.**
- What a pass means: the measure tells a song from a clone and leaves form free. It does not rank sound songs, and the
  yardstick says so beside every floor's result.

## Amendment, 16 Dec 18:2x ET: the floor reading's walk is void for form; mark 4 for floors replaced
- **Fault found by my own control, after NAMED's reading:** a random walk of 500 of the test's moves under a floor that
  passes everything ends with form's spread 0.0. The moves themselves break returns faster than they make them, so a
  walk pins form with no floor at all. **Mark 4 on the walk cannot tell a floor that pins form from one that does not,
  and is void for every floor read so far.** Marks 1 and 2 on the walk are kept but carry little.
- **Mark 4' (replaces mark 4 for floors):** 400 fresh generator songs (stand-in floor met; world = the 40 seeds). The
  floor leaves form free if, in each of the generator's section forms with at least 20 songs, and in each quarter of
  songs ranked by the share of lines that return, the pass share is at least half the overall pass share. Printed beside:
  the pass share in every group.
- **Mark 5 for floors as the amendment of 16:05 says:** with note count held (partial Spearman), plain ρ beside. The
  first floor_test.py read it plain; that was my coding fault, and NAMED's mark 5 is read again both ways.
- Not a rescue for anyone: NAMED fails (b) by its own design whatever these marks read, and says so.

## Amendment, 16 Dec 19:3x ET: gross damage for measures of more than one stream
- A measure that reads rhythm as well as pitch is set against gross damage that scrambles both: every passing song with
  its pitches shuffled AND its lengths shuffled must fall below. Pitch alone is printed beside.
- Not retroactive: whole_floor (fails b, 0.92) and whole_any (fails b, 0.13) stand as read.

## Amendment, 16 Dec 20:3x ET: a flat measure is void on the clone test
- A run is void when the median climb accepts fewer than 10 steps (the measure takes so few values that no move raises
  it); the accepted-step count is printed. Found on research vectors' V3 (their own reading: not readable). Not retroactive.

## Amendment, 17 Dec 13:5x ET: the path (ORDER_the_path.md)
What a measure of the path must pass is in PATH_YARDSTICK.md and path_test.py, written before any path measure exists:
order (sections shuffled, lines shuffled, backwards), harmony (re-chosen, all home) and rhythm (re-dealt) must each read
differently; transposition and bars of silence exact; not a count of returns; damage lowers it; the clone test with
harmony and section order added to the shape.
