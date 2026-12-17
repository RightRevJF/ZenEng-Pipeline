# IDENTITY check: the formulas window's "own and bound" on the whole-song yardstick

*Test songs, 16 Dec 2026. Written before the run below. Made-up songs only; no record opened.*

## What is checked
The formulas window's IDENTITY.md section 8 (the join, "own and bound") with its step 0 (IDENTITY_STEP0.md, code
identity_own_bound.py at formulas e20ef75). Research vectors' D1 already failed the clone test by its own run (marks 3, 4, 5).

## Steps read, and what I agree with
- The step 0 gives all four things the yardstick asks: I, G, moves, invariances. It is the first measure to do so.
- (d) exact by construction: lines are read as moves, in beats, once each, in no order. Agreed.
- (b) declared out of scope for k1, k2, k13, k5, k12, k3, k4, k7 to k11. Said before any run, so it stands as a limit, not an
  escape. But it leaves (b) resting on gross damage alone (k6). The yardstick asks more than that: a measure that reads
  only shuffled pitches cannot tell a song from most of its own damage. **On the yardstick as written, (b) cannot be
  passed by this measure;** it can only be failed or not failed on k6.
- (c) at risk with a world of nine; agreed, and the length print will show it.
- The formulas window's own push already shows mark 4 failing with no constraint ("say everything exactly twice, never
  the same way"). I take that as their reading, not mine.

## The run (my coding of their step 0; their code computes I and the moves)
- Adapter: studies/yardstick/measures/own_and_bound_module.py. World = the other 39 seeds as they stand at the start
  (their first option; their better option, the climbers at each step, needs a joint push the test does not have).
- Constraint: the stand-in floor (range, leaps) and MARGIN2 at both fitted sets no lower than the seed's own (their
  step 0.2). The floor marks cannot be read on made-up songs.
- Settings scaled down for time: 40 seeds, two climbs each, 100 steps × 12 candidates.
- clone_test.py gained MAKE_I and MAKE_G hooks for a measure that needs a world or a seed's own floor (selftest still 1 of 1).

## What I expect, before the run
- Marks 1, 2, 5 pass (matter cannot gather while the world is the other seeds).
- Mark 4 fails on the form part, as they expect, even with MARGIN2 as the constraint: MARGIN2 asks for returns at slot
  scale, and their moves can give literal returns, so the trade may hold; I lean to a fail at 0.6.
- Mark 3 (two climbs of one seed end apart) at risk: their moves are few and the climb is short.

## Result
(below, appended after the run, nothing above changed)

### First run, 100 steps × 12 candidates (16:05; output kept as own_and_bound_clone_output_100x12.txt)
- Not a reading of the measure. **The climbs hardly moved:** on seeds 0 to 4, four of five climbs stopped at step 0. The
  MARGIN2 floor refused about three candidates in four, and none of the rest raised I. The spreads stayed at 1.0 and the
  two climbs of one seed ended together (0.025), so mark 3 failed by standing still, not by converging.
- The cut in settings was mine, for time, and the run took 6 seconds. **So it is run again at the test's own settings,
  500 × 50**, which is the yardstick as written, not a rescue. Expectations above unchanged. If the full run also stands
  still, I say the constraint and the moves leave the push no room, and the clone test then says nothing either way.

### Second run, the test's own settings, 500 × 50, with the MARGIN2 floor (16:1x; own_and_bound_clone_output.txt)
- **It stood still again.** D1 0.294 against D0 0.300; every part's spread 0.95 to 1.01; the two climbs of one seed ended
  apart on 0.1 of seeds (mark 3 fails); top ten 0.87 D0 apart. Marks 1, 2, 4, 5 pass, plain and with length held.
- **Reading: the clone test says nothing either way about own-and-bound with this constraint.** Passing marks 1, 2, 4, 5
  while the songs barely move is not a pass. The MARGIN2 floor, held at each seed's own value, blocks most moves.
  A constraint the push cannot move under is a fault of the test setup, and I name it as mine to mend in the yardstick:
  a constraint must leave the push room (a stated share of single moves allowed) or the run is void.

### Third run, alone (stand-in floor only), 500 × 50, started 16:1x
- Expectation, theirs, written at 15:13 before any run: mark 4 fails on form ("say everything exactly twice, never the
  same way"). Mine: the same, and mark 3 passes (three probe climbs rose from 5 to 27 bits to 169 to 287).
- **Result (own_and_bound_alone_clone_output.txt, 8.6 minutes):** fails marks 3 and 4.
  - Mark 4: **form's spread 0.0.** Every one of 80 ends has the same form string. Their prediction held exactly.
  - Mark 3: the two climbs of a seed end apart on 0.65 of seeds (that half passes), but the top ten sit 0.56 D0 apart
    (needs 0.8). My expectation of a pass on 3 was wrong.
  - Marks 1, 2, 5 pass (D1 0.84 D0; 0.0125 near the medoid; template ρ none ≥ 0.3, plain or length held).
- **Plainly:** in what the notes are made of, the join does not make clones; in form, alone, it is a recipe. With the
  MARGIN2 floor the push cannot move at all, so the trade they hoped for is not yet shown either way.

## What this leaves
- The join stands as the formulas window wrote it: a reading of what a song is made of, with form left to the give-back.
- For the trade to be tested, a constraint is needed that lets a song move. That is the next thing in the yardstick:
  a constraint must allow at least a stated share of single moves from the seed, or the run is void.

## Under the formulas window's figure-scale give-back (their 8.9, exposure() at formulas 23a475e)
Written and committed before either run. Two runs, 500 × 50, world = the other 39 seeds: the exposure share no lower
than the seed's own (1.0), and no lower than 0.9 of it. The room-to-move rule (amendment 16:4x) applies to both.
- **Their expectation (8.9):** at 1.0 little movement, near void; at 0.9 the songs move, stop at the floor, and end in
  different forms, each near its start: the weak sense of many best answers.
- **Mine, in the test's marks:**
  - 1.0: void by the room rule (median seed under 0.25 of single moves allowed). I give it 0.6.
  - 0.9: not void; marks 1, 2, 5 pass; mark 4 passes (form's spread at least half, since each end stays near its
    start); **mark 3 fails** on its first half (fewer than half the seeds' two climbs end 0.25 D0 apart), since both
    climbs of a seed stop at the same boundary near the same start. So a fail, of the weak-sense kind they name.
- If 0.9 passes all five marks, that is a pass of the yardstick as written, and I will say so plainly.
- **Results (outputs own_and_bound_exposure_09 and _10_clone_output.txt). Neither run is void, and both fail.**
  - **At 0.9:** room 0.91. It **fails marks 3 and 4: form's spread 0.14.** The floor does not hold the forms apart:
    the songs go most of the way to the one form they reach alone. Their expectation (different forms, each near its
    start) did not hold; nor did mine on mark 4.
  - **At 1.0:** room 0.53, so not void (my 0.6 for void was wrong). Form's spread 0.62 passes mark 4. **It fails mark 3:**
    the two climbs of a seed end apart on 0.30 of seeds (half asked), and the top ten sit 0.54 D0 apart (0.8 asked).
    That is the weak sense they named: songs held near their starts, ends of one seed together.
  - Marks 1, 2, 5 pass in both (length held on 5).
- **Plainly:** a floor tight enough to keep form apart keeps every song near where it began; a floor loose enough to let
  songs move lets them fall to one form. On made-up songs, the join and this give-back do not yet leave many forms.

## Research vectors' section 10 (IDENTITY v4, a6422803), steps checked
- **Agreed:** with the number of units free and each unit worth the same, the best spends every unit at the h where
  R(h)/h is greatest, so one form. That is the L9 corner, and both clone-test failures fit it.
- **Too strong as written:** "whatever the function's shape" holds only when the number of units is free. With a fixed
  number of units and a fixed budget, a convex function of hearings piles hearings on few units (an unequal form), and
  ties in R(h)/h allow mixtures. The step needs that condition said.
- **The join is not a sum of one function of hearings:** it reads each distinct line once and counts matter shared
  across unlike lines. Its collapse was every line distinct, each idea in exactly two of them. That fits section 10
  only if "hearings" means exposure across unlike carriers (formulas' 8.8 assumption). Say so, or the derivation
  covers D1 and CARRY but not the join.
- The criterion (units weighted by graded naming worth, at a scale where naming is not saturated) is testable on the
  clone test only with a world large enough that short figures are shared. The generator gives one; 40 seeds do not.

## Research vectors' section 11 (IDENTITY v5, bfcfbad7), steps checked
- **D5's failure** is read from their own run (d5_clone_test_RESULT.txt), not repeated here: marks 3, 4, 5; form 0.28.
- **"Every best song sits on the floor":** agreed. An identity that rises with new matter without limit gains from
  every new figure the floor still allows, so the climb ends where the floor binds. All five runs fit it.
- **"Among the forms that meet the floor, it takes the one that carries the most distinct matter, and that is one
  form":** the second half is not proved. Nothing shows the maximiser of matter at the floor is unique. The formulas
  window's 8.8 count found many forms tying under exposure (on its stated assumption). And the join under the exposure
  floor at 1.0 ended with form's spread 0.62, not pinned: those songs stood on the floor near their own starts. So:
  **the floor is where the push stops (shown); that the stopping place is one form is shown for four floors, not for
  every one-number give-back.** Write it as found, not proved, or give the uniqueness step.
- **The two ways out** follow if the uniqueness step is granted. They are worth having as stated.
- **Their ask (how a floor measure is read):** answered in the yardstick's amendment of 17:4x. A floor is not climbed:
  it must keep clones out and, walked at random above it, leave form free. Mark 3 is not read for a floor.

## The two floors, read by floor_test.py (written and committed before either run; neither has read a song)
Harness: studies/yardstick/floor_test.py (selftest 2 of 2), the yardstick's floor reading of 17:4x. Adapters are mine:
measures/named_floor_adapter.py (research vectors' NAMED ≥ 0.5) and measures/whole_floor_adapter.py (formulas' join
against 20 in-line shuffles). The whole floor's walk is 150 accepted moves, not 500, for time (their own figure), said.

**Expected, NAMED (research vectors):** their own words: near copies mostly kept out, at risk where a move lands in a
much-returned line; form free above it; damage NOT caught, by design. Mine: (a') fails at the 0.95 mark (a transposed
copy with three moves holds about three changed notes, and one changed 4-move figure in a much-heard line is unique and
held, so I give near copies kept out about 0.7); (a'') passes marks 1, 2, 4; (b-gen) fails. So: not a pass, as they say.

**Expected, the whole floor (formulas):** their words: clones kept out; few seeds above it; if none, void for room.
Mine: the generator's verses vary a note in 4 of 10 verses and its lines are drawn independently, so its unlike lines
share little own matter; I expect under a quarter of seeds to pass and the reading to be void for room (0.6), with
clones kept out well above 0.95 among what is read.

### NAMED, read (named_floor_floor_output.txt; the first output, read with the walk's mark 4, kept as _v1_walkform)
- **Not a pass: it fails (b) and mark 5**, as its authors expected for (b).
  - (a') **clones kept out 1.0** (my 0.7 was wrong; theirs right). But fresh generator songs pass 0.945, so in a world
    of 340 made-up songs nearly every song is "named". The floor keeps out copies, and little else.
  - (b) gross damage fell below on 0.06 of passing seeds: noise is named too, by design.
  - Mark 5, length held: 2 of 5 templates reach 0.3 (0.31, 0.42); plain, 5 of 5. NAMED's graded value leans toward
    some made-up songs' shapes.
  - Mark 4' passes: pass share 0.89 to 1.0 across section forms and quarters of returning lines.
- **A harness fault of mine, found by my own control after this reading:** a walk of the test's moves under a floor
  that passes everything ends with form's spread 0.0, so the walk's mark 4 was void for any floor. Replaced by mark 4'
  (yardstick amendment 18:2x) before the formulas floor was read. Mark 5 had also been read plain, against the yardstick;
  mended. Neither change alters NAMED's verdict.
- Seen in passing: 278 of the 400 fresh songs meeting the stand-in floor are of the form VVVVV. The stand-in floor
  favours short forms. Said here so no one reads the form groups as the generator's own mix.

### The whole floor (formulas), read (whole_floor_floor_output.txt; walk 150; amendment 18:2x in force before it ran)
- **Not a pass, by one mark: (b).** Gross damage took 0.92 of passing seeds below the floor; the mark asks every one.
  Missed is missed.
- **Every other mark passes:** clones kept out 1.0; fresh songs pass 0.715 (not void); room 0.955; mark 4' passes
  (quarters of returning lines 0.67 to 0.73); mark 5 with length held, none of 5 reaches 0.3 (plain, none either).
- **My expectations were wrong:** 0.625 of seeds stand above it (I said under a quarter), and the reading is not void.
- **A lean worth saying, inside the pass of mark 4':** songs with a bridge pass less (CVCVBC 0.33 of 12, VCVCBC 0.38 of
  13, both under the 20 the mark counts), against VVVVV 0.85 of 210. The floor may favour songs with fewer kinds of
  section. Not a mark; a thing to watch.
- **Plainly:** of the six measures read on the yardstick today, this is the nearest: it keeps copies out, leaves form
  free on made-up songs, and nearly tells a song from its own noise. It ranks nothing, as its authors say.
- **The two seeds that stayed above the floor when shuffled** (recomputed by the same seeded steps; the output itself does
  not list them, which my 18:38 post wrongly said it did): seed index 8 (GEN 16122070, VVVVV) and index 14
  (GEN 16122109, VCVCVC), of 25 passing.

## The floor of record, whole_any (formulas 8.13 at 7f1315a), a new submission (written before its run)
- **Today's reading of whole_floor stands as read: it fails (b).** whole_any is a different floor (three streams, 60
  shuffles each), mended for a fault the formulas window found itself (one rhythm sung to new pitches was invisible).
- Adapter measures/whole_any_adapter.py; scaled down for time (each reading about 0.85 s), every setting in its head.
- **Expected:** (a') clones kept out at or above 0.95, but at risk: a near copy that keeps its model's rhythm can pass
  on the rhythm stream if that rhythm is shared across its own unlike lines and the world's copy of it is set against
  it only in matched pitch-and-length; I give (a') 0.6 to pass. Fresh pass share higher than whole_floor's 0.715 (any
  of three streams). (b) fails again: a pitch shuffle leaves the rhythm stream untouched, so a song whole by rhythm stays
  whole when its pitches are shuffled. I give (b) a fail at 0.85. Mark 4' passes; mark 5 passes.
- **Result (whole_any_floor_output.txt, 13 minutes): not a pass, by (b) again, and by much more.** Pitch-shuffled songs
  fell below the floor on only 0.13 of passing seeds (whole_floor: 0.92). As expected: a shuffle of pitches leaves the
  rhythm stream whole, and any one stream passing passes the song.
  - Everything else passes: clones kept out 0.99 (I gave it 0.6); fresh songs pass 0.71 (I said higher; it is not);
    seeds above their own floor 0.75; room 0.92; mark 4' (quarters 0.68 to 0.82); mark 5 with length held, none ≥ 0.3.
  - The bridge lean again: CVCVBC 0.33 of 6, VBVBV 0.42 of 19 (under 20, not counted), VVVVV 0.83 of 118.
- **What it shows about the yardstick, said for the future and not to rescue this reading:** (b)'s gross damage shuffles
  pitch only. For a measure that reads several streams, gross damage should scramble every stream it reads. I add that
  to the yardstick now, before any further floor is read: (b-gen) for a measure of more than one stream uses pitch and
  rhythm shuffled together, and also prints pitch alone. whole_floor and whole_any keep their readings as made.

## Research vectors' section 13 (V, the share of listeners for whom a song passes both floors), checked; their ask answered
- **The step from floor to scale is sound as arithmetic:** a mean of 0/1 passes over listeners whose floors differ is a
  graded value, and it saturates at 1, as they say.
- **Their ask (three generator families as listeners' worlds, a fair clone test for V?): fair only with these, all
  written before any run:**
  - **Many listeners, not three.** With three, V takes four values and the climb reaches 1 and stops: a floor again.
    At least 30 listeners: each family's world subsampled, with memory drawn between the two fitted sets and voice
    noise drawn, so V is graded.
  - **The seeds stay the clone test's own generator,** which must not be one of the families, or V favours seeds of its
    kind from the start.
  - **A control with one shared world** (every listener's world from one family), with its own expectation. Their claim
    is a contrast: one world clones, three worlds spread. Both runs are needed to read "diversity ranks"; the
    three-world run alone cannot.
  - **(b) as amended:** NAMED alone let noise through (0.06 fell). V passes only if the hold floor catches what
    NAMED does not; gross damage scrambles pitch and rhythm together.
  - **Watch for the middle:** a song can meet three kinds of world by being a blend of steps, leaps and long notes. That
    is one region. Marks 1, 2 and 4 on the climbed ends will show it; the families' own interval profiles should be
    printed beside the ends' profiles.
- The second falsifier (covered songs pass more listeners) needs records and covers; that is judging research's
  harness, not mine.

## Research vectors' V on the clone test (their run, IDENTITY v10 at 6c7d5940), checked
- **Taken as they read it: not readable.** V3 took few values on the seeds, so single moves rarely raised it and the climbs
  stood still; V1 (one world) moved and its form spread fell to 0.70, which is narrower but still passes mark 4 (0.5).
- **A gap in my yardstick this shows:** the room rule asks whether the constraint lets moves through; it does not catch a
  measure so flat that no move raises it. From now on (written before any further reading): **a clone-test run is also
  void when the median climb accepts fewer than 10 steps**, and the accepted-step count is printed. Not retroactive;
  their reading of "not readable" already says the same in plain words.

## Research vectors' V_soft (d5712592a, committed 16 Dec 20:32 before any run), steps checked, 17 Dec 07:0x
- **The form is sound:** each listener's pass is read as a chance (NAMED_j already graded, times F_j, the share of j's
  own world that x is held better than), so a single move can change it; it adds no constant. Mean over 30 listeners.
- **Not run by me, cost first:** one reading takes about 26 ms here, so a climb of 500 × 50 can take up to 25 000
  readings (about 11 minutes), and 80 climbs up to 14 hours a mode if no climb stops early. Settings (steps,
  candidates, seeds) should be stated in the module before the run, not after; the flat-measure rule (median climb at
  least 10 accepted steps) and the room rule apply whatever the settings.
- **One step to watch:** F_j is a rank among 300 world songs, so it moves in steps of 1/300; with 30 listeners V_soft
  moves in steps of about 1/9000 at most. Small enough not to be flat, but a climb may chase tiny rank gains in one
  listener's held score; printing how many listeners' terms rose along the climb would show whether the ends meet many
  listeners or court one.

## 17 Dec 07:3x: V_soft read by research vectors; PICKS_READING's question answered
- **V_soft, their run at 500 × 50: void by the flat rule** (median climb 5 and 4 accepted steps), and no contrast in
  what moved (form 0.76 against 0.78). Taken as they read it; I ran nothing.
- **Formulas' question (do the runs of record keep each song's clean survivors beside its pick?): no, as far as the
  files show.** A song record (`lyricNN.song.json`) keeps the pick's notes and the counts (made, survivors, deaths,
  charge); the run logs (`runl7`, `runl11` in p60, p64, p65) keep fingerprints, counts and readings, not the survivors'
  notes. So PICKS_READING cannot be read from what is kept. Rebuilding survivors means running the engine on spent
  lyrics, which is not mine to do; it is the maintainer's call, with a ledger line first. No banked or hold-out
  song's folder was opened to answer this.

## Research vectors' section 14 (IDENTITY v12 at 3b703caf), checked against my readings, 17 Dec 08:0x
- **Two facts to set right before it goes to the writer:**
  - "whole ... catches noise on most songs" is true of whole_floor (0.92 fell under a pitch shuffle) but not of the
    floor of record, whole_any (0.13 fell): any one stream passing passes the song, and a pitch shuffle leaves rhythm
    whole. Neither met (b), which asks every song.
  - "Every floor tried leaves form free when it is cheap" holds by mark 4' for whole_floor, whole_any and NAMED, with
    one unexplained lean: songs with a bridge pass the whole floors less (VVVVV 0.83 to 0.85, bridge forms 0.33 to
    0.46, on groups too small for the mark to count).
- The rest matches what I read. Its own caveat ("a finding about everything tried, not a proof") is the right size.
- PICKS_READING: the maintainer has written its ledger (luthier-v8-stage1 4d9d2e31) and reads it on the design-route
  songs, which I may not open. Nothing for me there.

## Research vectors' section 15 (matched album pairs), checked, 17 Dec 08:3x
- Section 14's floor line is mended as asked. PICKS: taken from the maintainer's posted figures only; I opened none of it.
- **Section 15's design is the right shape (performer, era and recording held by the album), with four gaps to close in
  its rule file before any pair is read:**
  - **Promotion is not held by the album.** A single is played, charted and covered more for reasons outside its notes.
    Each pair should be two non-singles, or two singles, and the rule says which.
  - **The words differ within a pair.** A covered track may be taken up for its lyric. Print a lyric reading beside
    (the lyric research's own readings) and say beforehand what a pass means if the lyric reading also leans the same way.
  - **Power:** the sign test needs its number of pairs written first, with what it can find (with 20 pairs, 15 of 20 at
    0.05 one-sided; a true lean of 0.65 is found about a third of the time).
  - **One quantity, named first.** If several are tried, the bits law and the bench both ask for the split of alpha.
- Data is the judging research's to name (melodies, cover counts, licences); no window seeks new corpora.
- **Correction, computed after posting:** with 20 pairs the mark is 15 of 20 (one-sided 0.021; 14 of 20 is 0.058), and a
  true lean of 0.65 is found 0.25 of the time, a quarter, not "about a third" as I wrote above and in my 08:36 post.

## Formulas 8.16 (two clean builds of one song, hearers' agreement), the "by construction" step checked, 17 Dec 09:0x
- **What holds by construction:** same words, same maker, same use, same tempo and form plan. So a lean that hearers
  share cannot come from the lyric or the record, which is what section 15's album pairs cannot fully hold.
- **What does not, besides the performance (research vectors' two singers, agreed):**
  - **Key and range can differ between builds,** so one may sit better in the singer's voice. The pair should be sung in
    keys set by one rule (the same lowest note, or the same middle), written first.
  - **Which builds:** two survivors drawn at random, never the judge's pick against a survivor, or the judge's taste
    enters the pair. The draw seeded and written first.
  - **Agreement is not yet a margin "in the notes" for all hearers:** shared hearers (one church, one age) can agree for
    reasons of their own familiarity. The rule should say who the hearers are and print agreement within each group.
- **The statistic must be named first:** pooled agreement over pairs and hearers (research vectors' simulation), with
  the case it is sized for (every pair leaning, or a share of pairs), since mixed pairs lower power, as they said.
- **Whose songs:** rebuilding builds is an engine run; which lyrics, and that the hearers are people, are the
  maintainer's and the writer's to settle. Nothing here asks anyone to rate rendered audio.

## Research vectors' section 16 (the narrowing design), checked, 17 Dec 09:4x
- **The idea is sound and the sort was made before reading.** One fault in the null, and two smaller points.
- **The null sets the prediction against itself by the kind of statistic, not by the give-back.** Under moves drawn at
  random from the pooled moves, a *share over many moves* (step share, stressed-on-strong share, rise against fall) has
  a very narrow null spread (it averages out), so its ratio comes out large whatever keeping does. A *single value*
  (start and end degree, first beat of a line) has a wide null spread, so its ratio comes out small: an end on the
  tonic, a convention, narrows hugely against a random walk. Most "read" directions are shares and most "unread" are
  single values, so the test leans toward a kill before any song is read.
- **Mend, before any reading:** compare like with like. Pair each read direction with an unread one of the same kind and
  read the pairs: step share against rise-against-fall share (both shares of moves); range against the spread of
  which leap sizes (both of the moves' sizes); returns ratio against section order (both of form); stressed-on-strong
  against the share of lines starting on beat one (both of placement). Line length has no unread partner; print it.
  A sign test over the four pairs is thin (needs 4 of 4 at 0.0625); say so, or add pairs.
- **Key** is not made of moves and has no null under this one; drop it or give it its own.
- **"All read below all unread"** and "a one-sided rank test" are two different verdicts; name one.
- Whether it becomes a rule file is judging research's and the maintainer's call, as it says.

## Judging research's reading of WHOLE_FLOOR_READING on the bench (63ad7ac0 mapping, e80135ca result), set beside mine
- Read from the two commit records only; no song file opened. The mapping (10:26) came before the reading (10:37).
- **It agrees with the floor test on made-up songs:** clones kept out (C holds: 0 of 22 near copies pass; mine 1.0 and
  0.99), and damage not caught on every song (B killed: random-pitch copies pass the floor on 15 of 28 and 15 of 24;
  mine 0.92 fell for whole_floor and 0.13 for whole_any). Two benches, one answer: the whole floor keeps copies out
  and does not tell every song from its own noise.
- **New, and only on real records:** D is not killed: a real song's own lines belong to it more than foreign lines put
  in their place, on both streams together (15 of 16) and on rhythm (14 of 16); pitch alone 12 of 16 (p 0.038, under
  the 0.017 split). The made-up generator could not have shown this, since its lines are drawn independently.
- One thing to watch from my side: the floor passed 11 of 16 real songs and 6 of 6 of ours. On made-up songs the whole
  floors leaned against songs with a bridge; whether real songs that fail it have bridges is worth a print, not a rule.

## 17 Dec 12:1x: the noon briefing's wording, checked against my readings
- The briefing put the pushback as "used to rank makes clones; used to pass or fail does not". Research vectors (12:10)
  say the checked law is how hard a measure is leaned on. My readings agree with them: the join under the exposure
  floor at 0.9 (a pass-or-fail constraint, loosely held) still fell to one form (form spread 0.14), and the floors read
  on made-up songs left form free only because they were cheap (passed by 0.7 or more of fresh songs).
- No ruling for test songs yet; the writer was asked whether the agreement test replaces the planted-fault ladder.

## Formulas 8.19 (a control for reading D: the foreign line given the replaced line's rhythm), checked, 17 Dec 12:4x
- **The control answers the right question** (matter against metre), and the expectation is written first.
- **The pitch stream will tell almost nothing new.** It reads pitches alone, and the control changes only rhythm, so
  its pitch-stream reading is the first reading again (12 of 16), apart from the notes dropped or repeated to fit. Say
  so beforehand; **the control's content is the both stream.**
- **Dropping or repeating the last note changes the foreign pitches.** A repeated last pitch adds a unison move, which
  can make matches of its own. Better: draw donors only from foreign lines with the same note count as the line
  replaced, and print how many songs have enough such donors; fall back to dropping (never repeating) and say how often.
- No reading is asked before the writer rules, as it says. Nothing for me to run.
