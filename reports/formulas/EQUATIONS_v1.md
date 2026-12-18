# EQUATIONS, version 1 (posted 17 Dec 19:23 ET; superseded by EQUATIONS.md, version 2; kept as the record)

Formulas window, version 1, 17 Dec 2026. Under `coord/ORDER_the_equations.md`. Written apart: I have not read research vectors' set or the sixth window's.

Mantra. 1. Checked first what the engine and my own pages already hold (the paper's energy arc and summit; FORMULAS; IDENTITY; MOTION). 2. The goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works, and an engine that writes great music by it, not by imitation. 3. Mathematics forward; no song was opened; every figure below is from bare paths or from made-up songs.

## Standing, at a glance

- **There is one quantity, Q, and a closed solution of it.** The solution is a field (how far from home the song should stand at every beat), and a song is written to the field. On a bare grid the field the solver builds is within 1% of the best that a blind climb of Q can find, and blind climbs from random starts end below it.
- **Four results are exact, checked to three figures on bare grids:** the law of shares (how effort divides among the scales); the ceiling Q_max = L^(p/2) × a(n) × S^((2−p)/2) for L streams and S scales; the count of units to a journey (two and three tie at p = 1.305; four stands 3% under; eight 14% under); and the breadth law (the streams, tune, chords and rhythm, should leave and return together and alike in size).
- **Songs the solver writes** read Q 1.63 to 1.74 (sd about 0.2) against 1.20 (sd 0.08) for the yardstick's random songs: five to seven of the random songs' sds above them. Every written song of an order that has a journey of sections is above the random mean (0.82 and 0.93 of them for A A A A and A A B A). They read lower backwards on 0.93 to 1.00, and the yardstick's gross damage lowers 0.95 to 0.97 of them (of random songs: a coin).
- **What is weak or failed, said first:**
  - **Repetition is not held by Q. It is a limit here, not a result.** I tried to bring it inside as a fifth ladder ("heard": matter sung again stands at home). The ladder failed three checks of its own, each with its expectation written first, and under the clone test it held no copy (form 0.00). **It is withdrawn** (2.6).
  - **The order of sections is not reached.** Three readings, three different answers; the forms songs use (A A B A; verse, chorus, bridge) are not picked out by any of them (5.2).
  - **A home note, a small scale, and steps are not derived.** They are in the object or the limits.
  - **The clone test on Q: three marks of five.** Form 0.00, and the ten best ends of a blind climb a little closer than asked (part 7).
  - **At the scale of the line, in the tune, Q's journey is the reverse of what the engine holds.** Q asks for a slow rise and a sudden return. The paper holds (Window 124, 4273 sung lines) that a pop line is "a quick rise and a long fall", its highest note a quarter of the way through; and gap-fill, a leap out and steps home, is one of its six invariants. On test songs' own probes, read before posting, **a plain nursery tune reads higher backwards than forwards** (95th percentile against 89th). At the scale of the whole song Q's late top agrees with the engine (0.65 to 0.85). So the store that looks back is right about the song and wrong about the line; what is missing is what looks forward, the return foreseen (part 9, part 11). I should have set this figure against Derivation 1 on the day I wrote it.
  - **A one-chord vamp reads at the very bottom** on the same probes (part 9).
  - **A one-note chant of my own building read above random songs with tunes** under the form of an hour before. Counting effort stream by stream answers it (2.6); the answer came after the counterexample, and I say so.
  - **By Q alone the best song is almost never at home.** The field stands away three units in four at every scale; written to it, a song sounded its home chord in 2 bars of 100. A limit (H0, home is known) mends it. Q does not supply that limit.
  - **The solver's notes are crude:** one chord a bar, a tune that hugs two or three notes. Its songs reach about two thirds of the bare ceiling, do not carry the field's spectrum, and are demonstrations that the equations can be solved to notes, not songs to judge.
  - **Nothing here has been read on a kept song.** I open none. Part 9 says what such a reading would have to show.

## 0. The set on one page

**Object.** A song S: notes (pitch, length) and rests in lines, lines in sections; a chord and a bass note at every moment; a bar of b beats; a stress on every syllable; a home (a home pitch, a home chord, the bar's first beat).

**Path.** X_ℓ(t) ≥ 0, the song's distance from its own home at each sounding moment in each stream ℓ: harmony, between, tune, bar (part 1).

**Scales.** s = note, bar, line, section. Z_{s,ℓ}(i) = [ mean of X_ℓ over unit i − mean of X_ℓ over the unit of the next scale that holds i ]₊ , and Z_s = Σ_ℓ Z_{s,ℓ}. The song holds its sections.

**Store and return, at each scale.** k(n) = (n + 1)^(−1/2), n counted in that scale's units. Each unit i carries a kept share κ_i, at first 1.
- Store at a return r: E_s(r) = Σ_{i before r} Z_s(i) · κ_i · k(r − i).
- A fall is a stretch in which Z_s only comes down, from Z₁ to Z₂. It is one return. It pays σ·E, with σ = 1 − Z₂/Z₁, and every κ_i before it becomes κ_i(1 − σ).

**The quantity.**

    W = Σ_s  u_s · Σ_{returns r at s} ( σ_r E_s(r) )^p          u_s = the length of a unit at scale s
    C = Σ_s Σ_ℓ ∫ Z_{s,ℓ}(t)² dt                                 the store takes the streams' sum; effort adds their squares
    Q = (W / T) / (C / T)^(p/2)                                  T = sounding length,   1 < p < 2

**Limits.** The voice's range, steps and breath; what a listener can hold (home is known; a kind of section is the same notes each time it is sung; few kinds; a few places in the octave); the bar and the words' stresses (part 3).

**Solution.** With n_s units to a journey at scale s, and J_n the journey of n units (n − 1 away as the mirror of memory, (n−1)^(−1/2) … 2^(−1/2), 1, then one at home; written about its own mean):

    Φ(t) = Σ_s A_s · J_{n_s}( the place of t in its unit at scale s ),      A_s² ∝ a(n_s)^(2/(2−p))
    X_ℓ(t) = Φ(t) / L   for every stream ℓ (all leave and return together, alike in size)
    Q_max = L^(p/2) · ( Σ_s a(n_s)^(2/(2−p)) )^((2−p)/2)

a(n) is what a path of such journeys returns for its effort. The song is any setting of notes, chords and copies, inside the limits, whose streams follow Φ.

## 1. The object

A song is, as mathematics:

| Part | What it is | In the path |
|---|---|---|
| Tune | notes: pitch and length; rests | **tune** ladder: scale steps to the nearer home pitch, 0 to 3 |
| Harmony | a chord at every moment | **harmony** ladder: the chord's root, in fifths from the home chord, 0 to 5; **between** ladder: 0 if the tune's note is a tone of the chord, 1 if not |
| Rhythm | where each note begins in its bar | **bar** ladder: 0 on the bar's first beat, 1 on another beat, 2 between beats |
| Matter | which lines and sections are sung again | **Not in the path.** A limit (H1). Tried as a fifth ladder, "heard", and withdrawn (2.6) |
| Bass | the lowest note at every moment | **Not yet in the path.** Proposed ladder: 0 if the bass sounds the chord's root, 1 another chord tone, 2 otherwise. Unread: the yardstick's songs carry no bass |
| Words' stresses | a stress on every syllable | **Not yet in the path.** Proposed ladder: 1 where a stressed syllable falls off the beat or an unstressed one takes the bar's first beat. Unread: the yardstick's songs carry no words. Until then it is a limit (part 3) |
| Its own home | home pitch, home chord, the bar's first beat; the song's own parts (bars, lines, sections) | every ladder is counted from the song's own home; the parts are the scales |

Each ladder is a **stream** X_ℓ(t), in whole steps. **Assumed:** that a step is the same size on every ladder; and the rungs themselves (the fifths table, the three rungs of the bar). They are MOTION's. The bass and the stresses, when they come in, are two more streams.

**Time is sounding time.** Rests are not counted, so bars of silence change nothing (yardstick T8, exact), and every ladder is relative, so transposing changes nothing (T7, exact).

## 2. What is maximised

### 2.1 The idea, from MOTION

A listener holds how far the song has gone from home. While it is away a store fills; what the store holds fades as memory fades; when the song comes home the store pays out, and what a return is worth grows faster than what it pays. Going away costs effort. **Q is the worth of the song's homecomings for the effort of its goings away.**

### 2.2 Home at each scale is where the larger journey stands

The note is read against its bar, the bar against its line, the line against its section, the section against the song. At each scale only what stands above that home is a journey: Z_s = [unit mean − holding unit's mean]₊.

*Why relative (assumed, with a reason):* a bar in the far part of a line is not, to the listener, far from where he now stands. The same thought is in Lerdahl's tension model, where an event inherits tension from the event above it in the tree (borrowed as a parallel, not as a formula).

### 2.3 One store at each scale, counted in that scale's units

A finished unit is held as one thing. So the memory k(n) = (n + 1)^(−1/2) counts n in units of the scale it is read at: beats for notes, bars for bars, lines for lines, sections for sections. *(Assumed: this is the chunk of memory research, put to work. The exponent ½ and the offset of one unit are borrowed from ACT-R's base-level decay.)*

A fall is one homecoming however many steps it takes, and pays the share σ = 1 − Z₂/Z₁ of the store; the rest is kept for a deeper return. What is paid has left the store. *(MOTION section 12: this form came out of four faulty ones, each found by asking the quantity which path it likes best.)*

### 2.4 The quantity

    Q = (W / T) / (C / T)^(p/2),   W = Σ_s u_s Σ_returns (paid)^p,   C = Σ_s Σ_ℓ ∫ Z_{s,ℓ}² dt

- **Effort** is the square of the distance, summed over time *(assumed, as in MOTION)*, **and counted stream by stream**: each stream is its own load, so the squares add over the streams.
- **The store is one:** it takes in the sum of the streams. The listener holds one sense of how far from home the song stands. *(Assumed, with a consequence that can be checked: returns in several streams at once are worth more than the same returns apart, part 5.)*
- **Worth** of a return is (what it paid)^p, counted for the length of the unit it is a return of *(assumed: a section's homecoming lasts a section)*.
- **The ratio** makes Q blind to the size of the whole path: doubling every distance changes nothing. How far a song goes is set by the limits, not by Q. What Q fixes is shape and proportion.

**It is one thing, not a list.** There are no weights. The scales and the streams are added because effort adds (they are one path, taken scale by scale and stream by stream) and worth adds (each return is paid once). The division among the scales and among the streams is not chosen; it is solved (the law of shares and the breadth law, part 5).

### 2.5 What p must be

Checked on a path of equal journeys (D units away, one at home), `code/equations_checks.py` part A: what the path returns for its effort.

| p | D=1 | 2 | 3 | 4 | 5 | 6 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|---|---|---|
| 1.0 | 0.586 | **0.602** | 0.586 | 0.565 | 0.544 | 0.525 | 0.492 | 0.407 | 0.324 |
| 1.2 | 0.605 | 0.678 | **0.695** | **0.695** | 0.690 | 0.681 | 0.663 | 0.599 | 0.521 |
| 1.3 | 0.614 | 0.719 | 0.757 | 0.771 | **0.776** | **0.776** | 0.769 | 0.726 | 0.660 |
| 1.5 | 0.634 | 0.810 | 0.898 | 0.950 | 0.983 | 1.007 | 1.036 | **1.069** | 1.061 |
| 2.0 | 0.686 | 1.089 | 1.374 | 1.596 | 1.777 | 1.930 | 2.180 | 2.812 | **3.472** |

- **p ≤ 1:** the best journey is the shortest there is. Nothing is worth waiting for.
- **p ≥ 2:** the best journey is as long as the song: one rise, one return, nothing inside it. (MOTION's quantity had p = 2, and this is why its best path was a single mirror of memory.)
- **So 1 < p < 2 is forced** by two facts: journeys last longer than one unit, and there is more than one of them. In continuous time the best span away is where x / ((1 + x) ln(1 + x)) = (2 − p)/p (MOTION Derivation 3; research vectors checked it): 3.0 units at p = 1.3. The account in whole units, where the home unit takes time too, puts it a little longer: five or six away, and nearly flat from three to eight.
- **One scale alone would choose long journeys; a song of given length chooses short ones,** because short journeys leave room for more scales, and each scale adds to the ceiling (5.1b, 5.1c).
- **p < 2 is also what lets every scale have a share** (part 5): at p = 2 all the effort goes to the one best scale.

The value p = 1.3 is fixed in part 5 by one fact (twos and threes are equally good) and is not known by any other road.

### 2.6 What changed on the way (the record)

- **MOTION's P** (posted 14:40, withdrawn 14:53, replaced by `motion_path.py`): p = 2, doubling blocks, a mean of readings.
- **First form here** (`code/equations_v1.py`, 18:13): p = 2, blocks of 4 bars, the mean of the scales' readings. My solver's first two fields read below random songs under it; a blind climb showed why (the field put the farthest unit last and the fall in the next journey). Its yardstick reading is kept (part 7).
- **Second form** (`code/equations.py`, this page): p < 2 by 2.5; one ratio in place of a mean of ratios, so that the shares are solved, not set; the song's own parts in place of blocks.
- **The heard ladder, tried and withdrawn** (18:30 to 18:55). A fifth ladder: HEARD × (1 − what memory still holds of the line), so that a line sung again stands at home. Its first form held a line for ever once heard; the second let matter fade by the same k as everything else. What it got right: orders of all-new sections read lowest, and A A B A stood 2nd or 3rd of 15. What failed, each against an expectation written first:
  - one section sung four times read **highest** of all orders of four (`equations_form2_output_heard_*.txt`): the ladder counts newness wearing off as a homecoming;
  - Q did **not** prefer a change made in every copy to the same change made in one (0.38 of the changes that raise Q; `equations_copies_output.txt`): it gave the climb a new way to be far, by spoiling a copy;
  - Q did **not** want the home line to be the heard line (0.904 against 0.903 for every line new; `equations_refrain_output.txt`);
  - and the clone test read form at 0.00 with it (`equations_heard_path_test_output.txt`).
  The code keeps it behind a switch (HEARD = 0). A failed thing is not re-formed to pass: repetition goes to the limits, and "what is home in matter" is the first gap (part 11).
- **The streams apart** (19:10). Until then effort was the square of the *sum* of the ladders. Attacking my own set I built a chant: one note over one chord, whose rhythm alone makes the journeys (`code/equations_chant.py`). **It read 0.875 where random songs with tunes and chords read 0.76** (sd 0.05). Q could not tell a song alive in tune, chords and rhythm from one alive in rhythm alone. The answer is in the mathematics, not a patch: effort is counted stream by stream. Then for a given effort the store is greatest when every stream stands equally far, (Σ_ℓ Z_ℓ)² ≤ L·Σ_ℓ Z_ℓ², and the chant (still 0.875) sits four sds *below* random songs (1.20, sd 0.08). The sum form's readings are kept (`code/equations_sum_*.txt`).

## 3. The limits

Limits bound the search. They are not maximised. A song inside all of them is **sound**; part 6 says what more a great one has.

| | Limit | From | Standing |
|---|---|---|---|
| V1 | **Range.** The tune's span S ≤ R − w (R one voice's comfortable range; w the arc of the octave a crowd's voice centres cover; one voice has w = 0) | FORMULAS, the range | Read on a bench: not killed, weakly (+9 semitones at the wide end, +1.1 at matched length) |
| V2 | **Steps, and the turn back.** The voice moves mostly by step; a leap is followed by a turn | FORMULAS L4 | The turn back is derived from V1 alone and sits inside the engine's held band (0.43 to 0.73). Steps: a limit of the voice; my plainest cost for them failed a held figure |
| V3 | **Breath.** A line is one breath: 2 to 6 seconds, 8 at most | the engine's perception checks | Held by the engine |
| H0 | **Home is known.** The song stands at home more than anywhere else: the home chord is its commonest chord; what lies below the middle of the field is home | needed by the object itself: a home the song seldom stands at is not the home a listener will hear | **Q does not supply it.** By Q alone the field stands away three units in four at every scale. The solver keeps H0 by setting the field on a ground (part 4). FORMULAS L2 had the same thought as a ceiling on how seldom home may sound |
| H1 | **Hearings.** A kind of section is the same notes each time it is sung, or nearly; the kinds are few (three at most in the solver); the last section is one already heard | FORMULAS L7 (a floor on hearings, 2.5 to 4.5) | A floor only. **Q does not hold it** (2.6), so it stays a limit; the solver keeps it by writing each kind of section once |
| H2 | **Places.** Five to seven pitches to the octave | FORMULAS L1 (five if a wrong note loses the thread, seven if only itself) | Derived there given one named cost; unread |
| H3 | **The song's own matter is small.** 4 to 8 notes can be the song | FORMULAS L8 | Arithmetic; agrees with the spec's hook row |
| B1 | **Stress.** A stressed syllable takes a beat; the bar's first beat takes a stress | the engine (749.4 to 749.7) | Held by the engine. To become a ladder (part 1) |
| B2 | **The line of words** is the unit of the line scale | the object | By definition |
| E1 | **The end.** The last note is the home pitch on the home chord | follows from Q at the scales of note, bar and line (a store not paid by the end is lost) | Kept by the solver. At the scale of sections it is not always what Q's own best levels give (5.2) |

**The identity floors, given back whole and named, and why they are not limits here:**
- **`whole_floor`** (a song's join reads above every one of 20 copies of itself with the pitches shuffled inside each line). Read by judging research: its B was killed (random-pitch copies passed 15 of 28), its D not killed (own lines belong more than foreign). By its build a scrambled song passes once in 21, so it cannot meet "every song". **Left out.**
- **`whole_any`** (whole if it passes on any of three streams). Failed: it cannot tell a song from itself with the tune destroyed. **Left out.**
- **The join, "own and bound"** (IDENTITY). Standing: a reading of matter, not a margin; pushed, it is a recipe of form (lemma 8.10). **Left out of Q.** The heard ladder was my try at giving it a place inside, and it failed (2.6). H1 is what remains of it here.

**FORMULAS' other laws:** L2 (one origin) is the object's home, assumed here. L3 (two cheapest, three next) is now derived on another ground in part 5; both grounds are named there. L5 (line length from the cost of an end) is a rival ground for "how long". L6, L10, section 8 and its dose form were withdrawn or killed on readings and are **left out**. L9 is suspended and **left out**.

## 4. How it is solved

"The solution of the equations is the song." In order; this is also what the engine would compute.

1. **Choose the lengths.** Units to a journey at each scale: beats to the bar, bars to the line, lines to the section, and the number of sections. *Free among near-ties:* two and three are equally good, four 3% under (part 5). The words' lines decide where they can.
2. **Compute the field** Φ(t) of part 0. Closed form, no search. In the bar the first beat is the home unit (the bar ladder says so); above the bar the last unit is.
3. **Choose the order of sections and give each kind its level.** A kind of section is written once and sung again as written (limit H1), so it stands at one level each time: how far its chords and tune sit from home. The levels are solved at the scale of sections (`best_levels`: the choice of 0, 1 or 2 steps for each kind that reads highest there, sized by the law of shares). The order itself is not reached by these equations (5.2); the writer or the words choose it.
4. **Set the field on its ground** (limit H0): what lies below the field's middle is home; what lies above is spread over the room the streams have.
5. **Share the field among the streams** (the breadth law): every stream moves with the field, each in proportion to its room, so that all leave and return together.
6. **For each bar, the chord:** one whose distance in fifths is harmony's share. *Free:* which chord at that distance.
   **For each beat, the rhythm:** where the bar stream's share is high a note begins between the beats and is held over the next beat; where it is low the note begins on the beat and is held. *So the equations say when to push off the beat and when to land on it.*
   **For each note, the pitch:** by step from the last, inside the range (V1, V2), the scale note whose distance from home and whose fit to the chord are nearest the tune's and the between stream's shares. *Free:* above or below home; which of several notes at one distance.
7. **End at home** (E1): last note the home pitch, last chord the home chord.
8. **Read Q** and its shares by scale against the ceiling and the law of shares. A scale whose share is far from the law's is the place to mend.

Not yet in the solver: the bass and the words' stresses as streams (the engine's own limits must hold them meanwhile), and copies of lines inside a section.

**Checks that the solver solves the quantity** (`code/equations_checks.py`, `code/equations.py`):

| Check | Result |
|---|---|
| Bare grid, 4 beats × 4 bars × 4 lines × 2 sections: the solver's field | Q 1.169; shares of effort 0.28, 0.28, 0.28, 0.16 |
| Three blind climbs of Q from random starts, 20,000 steps each | 1.117, 1.126, 1.121. **Below the field** |
| A blind climb starting from the field | 1.180: **1% above it**, and the same shape |
| Law of shares for that grid | 0.28, 0.28, 0.28, 0.155; ceiling 1.179 |
| The yardstick generator's random songs (60) | Q 1.199, sd 0.076 |
| Songs written to the field (4 beats, 4 bars, 4 lines; 40 of each order) | Q 1.736 (A B C A), 1.693 (A B A B C B), 1.693 (A B A B), 1.648 (A A B A), 1.626 (A A A A); sd 0.17 to 0.28. That is 5.6 to 7.0 of the random songs' sds above them |
| Written songs above the random mean | 1.00 for A B C A, A B A B, A B A B C B; 0.93 for A A B A; 0.82 for A A A A |
| Written songs lower when walked backwards | 0.93 to 1.00 of them |
| The yardstick's gross damage (pitch, length, chord, all three) lowers Q | on 0.95 to 0.97 of written songs; on 0.45 to 0.55 of random songs |
| Lines shuffled inside sections lowers Q | on 0.95 of written songs |
| **Sections shuffled lowers Q** | **on 0.70 of written songs** |
| The home chord sounds | in 0.23 to 0.44 of the bars (before H0: 0.02) |
| What H0 costs | nothing here: with the ground at the field's lowest point (no H0) written songs of the same build read 1.45; with it at the middle 1.67. On the solver's coarse rungs the ground gives the top of the field more of the rungs. Not checked on finer rungs |
| The field on its ground against the written notes, beat by beat, one section, 20 songs | correlation 0.91 (sd 0.03) |
| Shares of effort in one written song (note, bar, line, section) | 0.30, 0.33, 0.19, 0.18; the law says 0.28, 0.28, 0.28, 0.155 |
| **The spectrum of written songs' paths** | **slope −0.22 (sd 0.28); random songs' −0.14 (sd 0.33); the field's −0.85.** The written notes do not carry the field's spectrum |
| One written song, as notes (A B A B) | section A: three lines on ii ii ii and a bar turning home (I, V or IV), the tune going D E E E… with pushes off the beat and a held note at each line's end; a fourth line IV V IV I. Section B the same shape a level lower (IV IV IV I), its last line I I I I on the held home note. **Dull:** a tune of two or three notes beside home. It follows the field and nothing else |

**What the checks say.** The field is the solution of Q on the grid. The notes realise it roughly: about 1.7 where the bare ceiling for four such streams in step is about 2.6. The loss is in step 6 (coarse rungs, one chord a bar, a timid tune), and the spectrum says the same. The hold on the order of sections is weak (0.70). **These written songs show that the equations can be solved down to notes. They are not songs to judge:** the engine's own writers, with real chords and a real tune inside the same field, are the test (proof of worth 2).

## 5. What follows from them

Marks: **Derived** (follows from Q, and checked by number), **Derived given** (follows from Q once one named thing is granted), **Assumed** (put in), **Not reached**.

### 5.1 Four exact results

**(a) The law of shares.** Let scale s return a_s for its effort, and x_s be its share of the song's effort. Then Q = Σ_s a_s x_s^(p/2), and since p/2 < 1 the best division is

    x_s ∝ a_s^(2/(2−p)).

The last step of effort is worth the same at every scale. Like journeys get equal effort; a scale with a poorer journey gets less. *Checked:* blind climbs gave the two-unit top scale 0.16 to 0.18 where the law says 0.155, never having been told.

**(b) The ceiling.** Q_max = ( Σ_s a_s^(2/(2−p)) )^((2−p)/2). For S scales of like journeys, **Q_max = a(n) × S^((2−p)/2)**. *Checked on pure grids of 4096 units (part F): n = 2, twelve scales: 1.466 read, 1.466 by the law; n = 4, six: 1.417, 1.417; n = 8, four: 1.256, 1.256; n = 16, three: 1.075, 1.075; n = 64, two: 0.748, 0.748.*

**(c) How many units to a journey.** A song of T units holds ln T / ln n scales of n. So the best n is where a(n) / (ln n)^((2−p)/2) is greatest:

| p | n=2 | 3 | 4 | 5 | 6 | 8 | 16 |
|---|---|---|---|---|---|---|---|
| 1.2 | **0.700** | 0.653 | 0.610 | 0.575 | 0.546 | 0.501 | 0.403 |
| 1.3 | **0.698** | **0.696** | 0.675 | 0.653 | 0.633 | 0.598 | 0.512 |
| 1.4 | 0.697 | 0.742 | **0.747** | 0.742 | 0.733 | 0.714 | 0.651 |
| 1.5 | 0.695 | 0.791 | 0.827 | 0.843 | 0.850 | **0.852** | 0.828 |

**Two and three tie at p = 1.305.** There four stands at 0.972 of them, five 0.941, six 0.913, eight 0.864. At p = 1.2 threes would be 7% under twos; at p = 1.4 twos would be 7% under threes and fours.

**(d) The breadth law.** With effort counted stream by stream and one store, (Σ_ℓ Z_ℓ)² ≤ L·Σ_ℓ Z_ℓ², with equality when every stream stands equally far. So **the streams should leave together, stand alike in size, and return together**, and then Q_max gains the factor L^(p/2). *Checked on a bare grid (part H):* one stream 1.225; two in step 1.922 (law: 1.922); three 2.501 (2.501); four 3.016 (3.016). Two streams with one four times the other: 1.574. Two alike with the second late by a beat, a bar, a line: 1.630, 1.691, 1.694. **Two streams that divide the work, one carrying beats and bars and the other lines and sections: 1.225, no better than one stream.**

### 5.2 The large facts

| Fact | Mark | How |
|---|---|---|
| **A home note** | **Assumed.** | The object brings its home. What is derived: one home to each holding unit (a mean is one place), and that the song should end at home, since a store not paid by the end is lost (E1) |
| **A regular beat** | **Derived in part.** | Every journey at a scale meets the same trade (same k, same p, an equal share by 5.1a), so the best count of units is the same each time, and it is small: the returns at each scale come evenly. A bar is the journey of beats; a line the journey of bars. *Not forced:* strict evenness. Where two counts tie (two and three), mixing them should cost little, as additive metres do; I have not checked that by number |
| **In twos and threes** | **Derived given** that both are common. | That fact fixes p = 1.3 (5.1c). Then it follows, with nothing further, that **fours are close behind and fives and more fall away**; and that the same small counts hold at every scale, beats in a bar, bars in a line, lines in a section |
| **A small scale** | **Not reached.** | Limit H2 (FORMULAS L1). A pointer only: a journey of n units uses n levels of distance, and n is 2 to 4 |
| **Short phrases** | **Derived.** | The same law at the scale of bars: a line is the journey of 2 to 4 bars. That it is also one breath (V3) is a second ground, not used |
| **In pairs** | **Derived given** p = 1.3. | Two is one of the two best counts. FORMULAS L3 reached two on another ground (the cost of a count); the two grounds do not depend on each other |
| **Repetition** | **Not reached.** A limit (H1). | Q is blind to whether matter has been heard. The one try at bringing it inside failed and is withdrawn (2.6) |
| **Steps and the turn back** | **Not reached** by Q. | Limits V1, V2. The turn back follows from the range (FORMULAS L4). MOTION's Derivation 6 got a late top from a cost on speed; that cost is not in Q |
| **A refrain that differs from its verse** | **Reached in one thing only.** | Under H1 a kind has one level, and Q then wants more than one kind: one section sung throughout has no journey of sections and reads lowest of all orders of four and five (reading 3 below: 0.956 against 1.03; in the final form 1.63 against 1.69 to 1.74). And the section that is come home to is the one that stands nearest home in chords and tune, which agrees with a figure the engine holds (the chorus ends on the home note 49% against the verse's 31%, Window 124). Which order, how many kinds, and what else differs: not reached |

**The order of sections: three readings, none of which picks out the forms songs use.** Each had its expectation committed before its run; the files keep them.

| Reading | What stood highest | A A B A | A B A B C B | My expectation |
|---|---|---|---|---|
| **1. With the heard ladder** (withdrawn). Whole songs written by the solver, every order of 4 to 6 sections, 8 songs each (`equations_form2_output_heard_*.txt`) | one section sung throughout, at four and five sections | 2nd and 3rd of 15 | 34th and 55th of 203 | "returning orders above all-new": met. "A A A A on top would be a mark against the ladder": it was on top |
| **2. Levels only, bare** (`equations_form3.py`): each kind at one level, at most three kinds, the last section heard before; the sections read against the song | one long journey: several sections away, the opening one back at the end (A B B A, A B C B A) | 7th of 10 | 78th of 106 | "long journeys best, verse-chorus-bridge in the lower half": met |
| **2b. The same, with the scale between held** (sections in twos or threes, the groups against the song) | orders such as A B C C, A B A C C, A B B A C C | 9th of 10 | **9th of 106**, with the chorus lowest | "A A B A and A B A B C B in the top quarter": met for the second, **missed for the first**. "The lowest kind is the one most sung": **not so** |
| **3. Whole songs again, heard ladder withdrawn, levels written** (effort still on the sum of the ladders; `equations_form2_output_sum.txt`; not run again in the final form, where the five orders of part 4 keep the same order: A B C A highest, A A A A lowest) | A B C A, A B B A, A A B B; A B C C A | 14th of 15 | 75th of 203 | "follows reading 2; A A A A lowest; A A B A in the lower half": met. "A B A B C B in the lower half": **missed** (upper half). "All-new no worse than the rest": met at four, **missed** at six |

What can be said: **Q wants a journey of sections and does not much care which.** One section sung throughout is the worst order of four and of five. Beyond that the spread among orders is a few sds and its top is taken by orders songs seldom use. **A A B A reads low in every reading without the heard ladder**: by levels it is one short journey. That is a fact against the set as it stands.

### 5.3 The path facts

| Fact | Mark | What the equations say |
|---|---|---|
| **Departure** | **Derived.** | A journey leaves at once: its first unit already stands at (n−1)^(−1/2) of its top (0.71 of it for three units, 0.58 for four). It does not creep out. *(This much agrees with the paper: a line's first note is its most surprising, 4.3 bits against 2.8.)* |
| **How far** | **Derived** in proportion; **not reached** in size. | Q is blind to the size of the whole (2.4): the limits set it. Among the scales the law of shares sets it: like journeys, equal effort. A song whose sections wander three times as far as its bars and lines reads 0.88 of the best; one whose journeys inside the bar are a third the size, 0.96 |
| **How long** | **Derived given** p. | Two to four units, at every scale (5.1c) |
| **The top comes late** | **Derived; right for the song, wrong for the line.** | In every journey the farthest unit is the last one away, just before the return, because the store fades and the last is remembered best. For a song of 4 to 6 sections the farthest section is the last but one, centred at 0.63 to 0.75 of the song; the engine holds 0.65 to 0.85 (749.17) from other grounds. **But for the sung line the engine holds the opposite:** the highest note comes a quarter of the way through, and the line is "a quick rise and a long fall" (Window 124). Height is not distance from home, but a line that ends near home and peaks early is far early and comes home slowly. Q says the reverse at that scale. An even arch at every scale reads 0.85 of the best |
| **Each rise above the last** | **Derived**, by nesting only. | Inside a line each bar's journey stands higher than the one before, because the line's own journey is rising under them; then the home bar. Research vectors found the same in checking MOTION |
| **The return** | **Derived, and in the tune it is against the facts.** | It is sudden and whole: one unit, at the mean's far side. A fall is one homecoming however many steps it takes. Returns at several scales fall together at the big joins, and all of them at the end. *But tunes come home by steps, and Q has no cost on speed to say why; a plain tune read higher backwards (part 9)* |
| **The cadence: every stream home at once** | **Derived.** | By the breadth law (5.1d) the tune, the chord and the bar should come home in the same moment: the same returns a beat apart read 15% lower. And a song should be alive in every stream at every scale: dividing the scales among the streams gains nothing |
| **Its worth** | **Derived.** | (What the store pays)^p, p = 1.3. Each scale that carries a journey adds an equal part; the whole grows as (number of scales)^0.35 × (number of streams)^0.65 |
| **Time's arrow** | **Derived for the field; not borne out on a plain tune.** | The field walked backwards reads 0.68 of itself. Written songs read lower backwards on 0.93 to 1.00 of them. Test songs' nursery tune reads *higher* backwards (part 9) |
| **The spectrum** | **Derived for the field; not carried by the solver's notes.** | Equal effort at every scale gives the field a spectrum near 1/f (slope −0.85 by octave bands), the form Voss and Clarke found in music. The yardstick's random songs read −0.14 (sd 0.33); **songs the solver writes −0.22 (sd 0.28)**: no nearer. A reading for kept songs (part 9) |

## 6. What a great song is, by these equations, as against a merely sound one

**A sound song** stays inside the limits of part 3: it can be sung, held, and scanned.

**A great song is one in which every scale of it, from the beat to the whole, makes a journey of its own, in every stream at once (tune, chords, rhythm); the journeys are alike in size; each rises to its farthest point just before its return; and the returns fall together.** Q is how nearly a song does this, and Q ranks any two songs.

It has a closed form at the top: **Q_max = L^(p/2) · a(n) · S^((2−p)/2)**, S the number of scales that carry a journey and L the number of streams that carry it together. So greatness, here, is **depth and breadth**: how many scales are alive at once, in how many streams at once, times how well each journey is made. In one stream, one scale alive gives 0.76; two, 0.96; three, 1.11; four, 1.23. Each further stream in step multiplies it: two streams by 1.57, three by 2.04, four by 2.46.

What is lost by what, on a bare grid of four scales (`equations_checks.py` part D):

| | Q | of the best |
|---|---|---|
| A journey at every scale, alike in size, each rising to its return | 1.225 | 1.00 |
| The journeys inside the bar a third the size of the others | 1.171 | 0.96 |
| No journey at one scale (any one: sections, lines or bars) | 1.106 | 0.90 |
| The sections' journey three times the size of the others | 1.077 | 0.88 |
| Every journey an even arch instead of a rise to the return | 1.046 | 0.85 |
| The whole walked backwards | 0.837 | 0.68 |
| The same values, the bars in a random order | 0.811 | 0.66 |
| Journeys of sections only, nothing below | 0.757 | 0.62 |
| Journeys inside the bar only, nothing above | 0.745 | 0.61 |
| The same values in a random order of beats | 0.718 | 0.59 |

The table is for one stream; the streams' table is 5.1d. On songs: random within the yardstick's generator 1.20; written to the field 1.63 to 1.74; the bare ceiling for four such streams in step about 2.6.

**Six questions this puts to a printed score,** in the order of what they cost:
1. Is every stream alive: do the tune, the chords and the rhythm leave together and land together, or does one of them do the travelling while the others stay home? (One stream of three doing it all: half lost.)
2. Is there a journey at every scale: inside the bar, across the line, across the section, across the song? (A scale with none: a tenth lost each. Only one alive: four tenths.)
3. Read backwards, would it be as good? (It should lose a third.)
4. Does each journey rise to its farthest point just before it comes home, or does it peak in the middle? (An arch: a sixth lost.)
5. Are the journeys alike in size, or does one scale shout? (A tenth.)
6. Do the homecomings fall together, stream with stream, and scale with scale at the big joins and at the end? (A beat apart: a sixth lost.)

**What greatness is not, by these equations:** not more repetition, not more surprise, not a farther reach. Q is blind to the size of the whole, and repetition is a limit.

**What this leaves out, and I think wrongly:** which matter it is. Two songs with the same path read the same, whatever their tunes. If greatness lives also in the matter itself (IDENTITY's question), these equations do not see it.

## 7. Why it is not a recipe

**How many songs solve it.** The field is one, once the lengths are chosen. The songs are not:
- **Q is blind** to: which chord stands at a given distance; which of the notes at a given distance is sung, above home or below; the lengths of notes, but for whether each begins on the first beat, a beat, or between; the key; the tempo; the words; which matter it is that returns.
- **Near-ties are free:** two, three or four units to a journey at each scale. The order of sections is free because Q barely reads it.
- A count: at least two pitches are open at nearly every note, so a song of 200 notes has more than 2^200 solutions of one field.

**What keeps two solutions apart** is everything in that list. The equations fix when the song is far and when it is home; they do not fix where "far" is.

**The clone test and the path yardstick, on Q** (test songs' yardstick; `code/equations_path_test_output.txt`; expectations written first, in `code/equations.py`):

| Mark | First form (`equations_v1`) | With the heard ladder (withdrawn) | Effort on the sum of the ladders (`equations_sum_*`) | **This page (streams apart)** | Expected for this page |
|---|---|---|---|---|---|
| T1 to T6 read differently (median change, in sds) | 0.48, 0.48, 0.62, 0.70, 0.59, 0.34 | 0.36, 0.41, 0.59, 0.80, 0.69, 0.44 | 0.37, 0.43, 0.60, 0.96, 0.86, 0.52 | **0.38, 0.37, 0.59, 1.07, 1.06, 0.48: all met** | "all differ; harmony re-chosen and harmony all home the most": met |
| T7, T8 exact | exact | exact | exact | **exact** | met |
| T9 not a count of returns | met; R² 0.05 | met; R² 0.21 | met; R² 0.054 | **met; R² 0.107** | met |
| T10 gross damage lowers, every song | 0.46: failed | 0.47: failed | 0.53: failed | **0.58: failed** (pitch 0.41, length 0.40, chord 0.52) | "fails; chord nearer 0.6": **failed as said; wrong about chord.** On songs the solver writes it is 0.95 to 0.97 (part 4) |
| T11 clone test | four marks of five | four of five | three of five | **three marks of five** | "three or four of five": met |
| …1 no collapse; 2 no single attractor; 5 no template | met | met | met | **met** (and the side mark with length held is met too) | |
| …3 many maxima | met | met | missed narrowly | **missed, narrowly:** the seeds' ends stand well apart (0.775 of them), but the ten best stand 0.254 apart where 0.267 is asked | |
| …4 no part collapses | form 0.03: failed | form 0.00: failed | form 0.05: failed | **form 0.00: failed.** Chord motion 0.60, section order 0.84, the rest 0.86 to 1.06 | "form fails near 0": as expected. Nothing in Q holds a copy |

**So the check of part 7 is not passed: three marks of five.** A blind climb of Q does not collapse onto one song, has no single attractor and follows no template. But its ten best ends are a little closer together than asked, and it dissolves every copy. The second is the limit H1 doing work Q does not do. The first I did not foresee.

**The solver's own songs, set against each other:** two of one order stand 0.12 to 0.18 apart by the yardstick's shape, where two random songs stand 0.26. Part by part (written / random): intervals 0.15 / 0.30, duration ratios 0.07 / 0.25, contours 0.50 / 0.39, range 0.47 / 0.05, chord motion 0.25 / 0.28, home-chord share 0.21 / 0.35. **They are not clones, and they are more alike than they should be.** The narrowness is the solver's (one chord a bar, one way of taking steps), not the field's.

**Leaning lightly** (the lesson of 16 Dec). The solver does not climb Q. It writes once to the field and stops. A blind climb of Q ends lower than the field anyway. Q is for reading where a song is thin (step 8), not for squeezing.

## 8. Every constant, and where it comes from

| Constant | Value | Source |
|---|---|---|
| p, how fast a return's worth grows with what it pays | 1.3 | **Bounds derived** (1 < p < 2, section 2.5). **Value fixed by one fact**: twos and threes are equally good at p = 1.305 (5.1c). Not known otherwise |
| Memory's exponent | ½ | **Borrowed**: ACT-R base-level decay (Anderson and Schooler 1991; Anderson and Lebiere 1998) |
| Memory's offset | one unit of the scale read | **Borrowed** with it; "of the scale read" is **assumed** (2.3) |
| Effort as the square of distance | 2 | **Assumed** (MOTION) |
| Effort adds over the streams by squares; the store takes their sum | | **Assumed**, with the reason of 2.4 and the checkable consequence of 5.1d |
| The streams' room | harmony 4, between 1, tune 3, bar 2 steps | The rungs' own ranges (harmony's fifth rung unused by the solver) |
| Worth counted for the unit's length | u_s | **Assumed** (2.4). Without it the largest scales would carry almost none of Q |
| HEARD (withdrawn) | 0; was 3 steps | The heard ladder's size. Off (2.6) |
| The rungs: fifths table 0 to 5; tune 0 to 3; bar 0, 1, 2; between 0, 1 | whole steps | **Assumed** (MOTION); the fifths table follows the usual circle |
| Units to a journey | 2, 3 or 4 | **Derived** (5.1c). The solver's default is 4 at each scale (four beats, four-bar lines, four lines). Note: the code reads four fixed scales, and so reads a journey of two 19% under a journey of four, scale for scale; the gain of twos comes only if the scales between are held too (gap 4) |
| In the solver only, not in Q: the ground at the field's middle (H0); the top given 0.75 of the streams' room; a step's small cost 0.15; the free draw 0.3 on the rungs and 0.5 on the pitch; range ±6 scale degrees; one chord a bar; a kind's level one of 0, 1, 2 | | **Free choices** of the writing, inside the limits. They change which solution is written, not what is maximised |

There is no weight among the scales and none among returns.

## 9. What would show it false

On kept songs, which I do not open; each is a reading another window could make under a rule committed first.

1. **Time's arrow.** Kept songs read no lower on Q backwards than forwards. (The field loses a third; a random song loses nothing.)
2. **Depth.** The scales of kept songs do not carry journeys at once: effort or worth sits at one scale. Or: the shares of effort are far from the law's.
3. **The late top.** In kept songs the farthest unit of a journey is not the last one away, at the scale of the bar, the line or the section.
4. **One p.** The count of units to a journey read at one scale gives a p that another scale contradicts (bars of two with sections of eight).
5. **Statement B, the final exam.** Q as fixed here does not pick the later-covered song of two from one album at 65 in 100 on unseen pairs. A pass on length or tempo alone would not count: Q is blind to tempo and to the size of the path, and near-blind to length (the ceiling grows only as the number of scales to the power 0.35).
6. **The writer's judgment of the printed score.** Songs the engine writes to the field are no better than those it writes now.
7. **The clone test on written songs.** Songs written to the field, by the engine with its own limits, stand as close as copies.

8. **The spectrum.** The path of kept songs, read as in part G of the checks, is not nearer the field's slope than random songs' paths are.

Already against it, on made-up songs and bare paths:
- **Repetition is outside Q.** The try at bringing it in failed four ways (2.6). A set that derived repetition would be the better set.
- **A A B A reads low** by levels (14th of 15; 7th and 9th of 10). If that order is as good as songs' use of it says, Q is missing what makes it good.
- **The order of sections generally:** Q's favourites (A B C A, A B B A, A B C C A) are not the orders songs favour.
- **By Q alone the best song is almost never at home.** The field stands away three units in four at every scale, and Q is blind to where the ground lies. Kept songs stand at home a great deal. H0 is a limit I had to add, and Q does not give it.
- **A song of rhythm alone** read above random songs under the sum form (2.6). Answered by counting effort stream by stream; kept here because the answer was made after the counterexample, and the same kind of blindness may hide elsewhere: **Q still cannot tell two songs apart that have the same paths in every stream.**
- **The clone test** (part 7).
- **The solver's notes do not carry the field's spectrum** (−0.22 against −0.85; random −0.14).

**Test songs' counterexample probes, read on Q by me before posting** (their `studies/yardstick/counterexamples.py`, written before any set was read; my expectations committed first in `code/equations_probes_expected.txt`; percentile among their made-up songs):

| Probe | Q | Percentile | I expected | |
|---|---|---|---|---|
| nursery: a plain stepwise tune, I and V, A A B A | 1.293 | 89 | 60 to 90, not the top | met |
| **retro: the nursery tune backwards** | **1.363** | **95** | below the nursery | **wrong: Q reads the plain tune higher backwards** |
| ends_away: the nursery ending on V | 1.135 | 44.5 | a little below the nursery | far below: one ending away costs 12% |
| vamp: one chord throughout, a riff | 0.879 | 0.5 | below 40 | met, and at the very bottom |
| two_chord: I and IV by turns | 0.898 | 0.5 | between vamp and nursery | barely above the vamp |
| through: nothing returns | 1.076 | 24 | near the middle; Q blind to it | met: Q does not read it as worse for having no return |
| noise | 0.814 | 0 | near the middle | wrong: below every made-up song |
| tempo 60 and 180 | 1.293, 1.293 | 89, 89 | identical | met |

Two of these are against the set:
- **The plain tune reads higher backwards.** Its lines leap or climb early and come home by steps (4 3 2 1 … 0). That is how sung lines go: the paper's count is a quick rise and a long fall, the top a quarter of the way through (Window 124), and a leap filled by steps home is one of the engine's invariants (Window 51). Q's store looks only back, and what it remembers best is what came last; so it wants the far point last and the return sudden, and reads a line's true shape under its own reverse. **This is the largest fact against the set, and it was in the engine before I began.** Two things are missing, and I do not yet know how they join the store: a cost on speed (MOTION's Derivation 6: it gives the return its time, and with little forgotten gives an arch), and the return *foreseen* (a long steady approach is a return the listener can see coming; research vectors' side of the question). A line lasts a few seconds and little of it is forgotten; a song lasts minutes. A memory counted in real time, not in each scale's own units, would make the two scales differ as the facts do. That is the first thing I would try.
- **The vamp and the two-chord song at the very bottom.** If songs on one chord are loved, the breadth law is too hard on a stream that stays home: it may be that a stream left at home costs nothing and only pays nothing. As Q stands, it costs.

What would not show it false: damage not lowering random songs (they stand at no top of anything).

## 10. What I read and what I borrowed

- **ACT-R** (Anderson and Schooler 1991): memory's power-law fading with exponent ½. Used as k, for the store.
- **Lerdahl, Tonal Pitch Space (2001); Lerdahl and Krumhansl (2007):** tension has a part inherited from the event above in a tree. Parallel to "home is where the larger journey stands". Not their formula; no tree is built.
- **Farbood (2012):** tension as trends read inside a moving window of attention and memory. Parallel to a store that fills and fades. Not used as a formula.
- **Chunking** (Miller 1956; Cowan 2001): a finished unit is held as one thing. Used in 2.3. Cowan's "about four" is a rival ground for 2 to 4 units to a journey; I did not use it, and note that the two grounds agree.
- **Voss and Clarke (1975, 1978):** 1/f spectra in music. The field has that form by the law of shares; used as a check (5.3, part 9).
- **A variational principle needs** a functional, admissible paths, and a constraint that keeps the maximum finite. Here: W, the paths inside the limits, and effort C. The Cauchy-Schwarz step that makes the mirror of memory the best single journey is MOTION's Derivation 1. The law of shares is the first-order condition of Σ a_s x_s^(p/2) on Σ x_s = 1.

## 11. The gaps, in the order I would take them

1. **What is home in matter.** Repetition, the refrain, and why A A B A is good are one gap. The heard ladder made matter a rung of distance and failed. The next thing to try is not a sixth ladder but a different place for matter: as what the store is a store OF (a return pays only if what returns is known), not as how far away the song stands.
2. **Home is known, inside the quantity.** H0 is a limit bolted on. If home is what memory holds most (the same k), the ground should come out of Q, and with it how much of a song is spent at home.
3. **The notes and the streams' rungs.** A finer setting of the field (two chords a bar where the field moves; a tune that travels; the bass and the stresses as streams), on rungs that are alike across streams (now "between" has one step and harmony four). Who leads among the streams (MOTION's Derivation 5) is not in Q: here all streams move in step.
4. **The line's true shape: the return foreseen, and a cost on speed.** Q wants returns sudden and tops late at every scale; the sung line has its top early and comes home by steps. First try: memory counted in real time (little is forgotten inside a line), with Derivation 6's cost on speed; then the forward-looking term. This may belong first on the list.
5. **More scales than four.** If a listener holds the half-bar and the pair of bars, twos gain on fours; the reading holds only bar, line and section.

## Files

| File | What |
|---|---|
| `code/equations.py` | Q (the path, the scales, the account) and the solver (`journey`, `field_grid`, `section_field`, `write`); defines P = Q for the yardstick |
| `code/equations_checks.py`, `…_output.txt` | A: journey length by p. B: nine paths at one scale. C: blind climbs against the field. D: what lowers Q. E: damage and distance on written songs. F: units to a journey; the ceiling. G: the spectrum. H: the streams |
| `code/equations_form.py`, `equations_form2.py`, `equations_form3.py`, outputs | the order of sections: the readings of 5.2, each with its expectation |
| `code/equations_copies.py`, `equations_refrain.py`, outputs; `code/equations_heard_*.txt` | the heard ladder's checks and its readings, kept |
| `code/equations_path_test_output.txt` | test songs' path yardstick and clone test on Q |
| `code/equations_probes_expected.txt`, `equations_probes_output.txt` | test songs' counterexample probes read on Q, with my expectations first |
| `code/equations_chant.py`, outputs; `code/equations_sum_*.txt` | the counterexample of rhythm alone, and the readings of the sum form it was found against |
| `code/equations_v1.py`, `equations_v1_output.txt`, `equations_v1_path_test_output.txt`, `equations_write.py`, `equations_best_field.py` | the first form and its faults, kept as the record |
| `code/motion_path.py` | MOTION's four ladders, used here |
| `MOTION.md`, `FORMULAS.md`, `IDENTITY.md` | the pages this grows from and gathers |
