# EQUATIONS. One set that scores a song and writes one

Formulas window, version 1, 17 Dec 2026. Under `coord/ORDER_the_equations.md`. Written apart: I have not read research vectors' set or the sixth window's.

Mantra. 1. Checked first what the engine and my own pages already hold (the paper's energy arc and summit; FORMULAS; IDENTITY; MOTION). 2. The goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works, and an engine that writes great music by it, not by imitation. 3. Mathematics forward; no song was opened; every figure below is from bare paths or from made-up songs.

## Standing, at a glance

- **There is one quantity, Q, and a closed solution of it.** The solution is a field (how far from home the song should stand at every beat), and a song is written to the field. On a bare grid the field the solver builds is within 1% of the best that a blind climb of Q can find, and blind climbs from random starts end below it.
- **Three results are exact, checked to three figures on bare grids:** the law of shares (how effort divides among the scales), the ceiling Q_max = a(n) × (number of scales)^((2−p)/2), and the count of units to a journey (two and three tie at p = 1.305; four stands 3% under; eight 14% under).
- **Songs the solver writes** read Q 0.91 to 0.94 against 0.81 (sd 0.05) for the yardstick's random songs, above the random mean on every song; lower when walked backwards on every song; and the yardstick's gross damage lowers them on 97 to 100 in 100 (on random songs: a coin).
- **What is weak or failed, said first:**
  - **Repetition is not held by Q.** The clone test reads form at 0.00: a blind climb of Q lets every copy dissolve. In this set repetition is a limit, not a result.
  - **The order of sections is nearly free.** Among all orders of four to six sections the best and worst differ by about two sds of one order's songs, and at four sections "A A A A" reads highest, which I had named beforehand as a mark against my heard ladder.
  - **A home note, a small scale, and steps are not derived.** They are in the object or the limits.
  - **The solver's notes are crude.** Its songs reach about three quarters of the bare ceiling, and two of them stand less than half as far apart as two random songs.
  - **Nothing here has been read on a kept song.** I open none. Part 9 says what such a reading would have to show.

## 0. The set on one page

**Object.** A song S: notes (pitch, length) and rests in lines, lines in sections; a chord and a bass note at every moment; a bar of b beats; a stress on every syllable; a home (a home pitch, a home chord, the bar's first beat).

**Path.** X(t) ≥ 0, the song's distance from its own home at each sounding moment: the sum of its ladders (part 1).

**Scales.** s = note, bar, line, section. Z_s(i) = [ mean of X over unit i − mean of X over the unit of the next scale that holds i ]₊ . The song holds its sections.

**Store and return, at each scale.** k(n) = (n + 1)^(−1/2), n counted in that scale's units. Each unit i carries a kept share κ_i, at first 1.
- Store at a return r: E_s(r) = Σ_{i before r} Z_s(i) · κ_i · k(r − i).
- A fall is a stretch in which Z_s only comes down, from Z₁ to Z₂. It is one return. It pays σ·E, with σ = 1 − Z₂/Z₁, and every κ_i before it becomes κ_i(1 − σ).

**The quantity.**

    W = Σ_s  u_s · Σ_{returns r at s} ( σ_r E_s(r) )^p          u_s = the length of a unit at scale s
    C = Σ_s  ∫ Z_s(t)² dt
    Q = (W / T) / (C / T)^(p/2)                                  T = sounding length,   1 < p < 2

**Limits.** The voice's range, steps and breath; what a listener can hold (matter must be heard to be home; a few places in the octave); the bar and the words' stresses; the song ends at home (part 3).

**Solution.** With n_s units to a journey at scale s, and J_n the journey of n units (n − 1 away as the mirror of memory, (n−1)^(−1/2) … 2^(−1/2), 1, then one at home; written about its own mean):

    Φ(t) = Σ_s A_s · J_{n_s}( the place of t in its unit at scale s ),      A_s² ∝ a(n_s)^(2/(2−p))
    Q_max = ( Σ_s a(n_s)^(2/(2−p)) )^((2−p)/2)

a(n) is what a path of such journeys returns for its effort. The song is any setting of notes, chords and copies, inside the limits, whose path is Φ.

## 1. The object

A song is, as mathematics:

| Part | What it is | In the path |
|---|---|---|
| Tune | notes: pitch and length; rests | **tune** ladder: scale steps to the nearer home pitch, 0 to 3 |
| Harmony | a chord at every moment | **harmony** ladder: the chord's root, in fifths from the home chord, 0 to 5; **between** ladder: 0 if the tune's note is a tone of the chord, 1 if not |
| Rhythm | where each note begins in its bar | **bar** ladder: 0 on the bar's first beat, 1 on another beat, 2 between beats |
| Matter | which lines are sung again | **heard** ladder: HEARD × (1 − what memory still holds of the line), not below 0. Held = the sum, over the earlier sections, of the best agreement with a line of that section × k(g), g = how many sections back. Agreement = the share of the line's time on which the earlier line, laid on it from its start, has the same scale degree (half) and the same chord (half) |
| Bass | the lowest note at every moment | **Not yet in the path.** Proposed ladder: 0 if the bass sounds the chord's root, 1 another chord tone, 2 otherwise. Unread: the yardstick's songs carry no bass |
| Words' stresses | a stress on every syllable | **Not yet in the path.** Proposed ladder: 1 where a stressed syllable falls off the beat or an unstressed one takes the bar's first beat. Unread: the yardstick's songs carry no words. Until then it is a limit (part 3) |
| Its own home | home pitch, home chord, the bar's first beat; the song's own parts (bars, lines, sections) | every ladder is counted from the song's own home; the parts are the scales |

X(t) is the sum of the ladders, in whole steps. **Assumed:** that the ladders add, with steps of equal size; and the rungs themselves (the fifths table, the three rungs of the bar). The first four are MOTION's. The fifth is new and is the weakest (parts 5 and 9).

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

    Q = (W / T) / (C / T)^(p/2),   W = Σ_s u_s Σ_returns (paid)^p,   C = Σ_s ∫ Z_s² dt

- **Effort** is the square of the distance, summed over time *(assumed, as in MOTION)*.
- **Worth** of a return is (what it paid)^p, counted for the length of the unit it is a return of *(assumed: a section's homecoming lasts a section)*.
- **The ratio** makes Q blind to the size of the whole path: doubling every distance changes nothing. How far a song goes is set by the limits, not by Q. What Q fixes is shape and proportion.

**It is one thing, not a list.** There are no weights. The scales are added because effort adds (the Z_s are one path taken scale by scale) and worth adds (each return is paid once). The division among the scales is not chosen; it is solved (the law of shares, part 5).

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
- **Second form** (`code/equations.py`, this page): p < 2 by 2.5; one ratio in place of a mean of ratios, so that the shares are solved, not set; the song's own parts in place of blocks; the heard ladder.
- **The heard ladder's first form** held a line for ever once heard. With it the best order of sections was one long journey of new matter and my expectation of refrains failed (`code/equations_form_output.txt`, kept). The fault was a memory that does not fade, which contradicts 2.3. The second form uses the same k for matter as for everything else. Its own expectation was written first and is scored in part 5.

## 3. The limits

Limits bound the search. They are not maximised. A song inside all of them is **sound**; part 6 says what more a great one has.

| | Limit | From | Standing |
|---|---|---|---|
| V1 | **Range.** The tune's span S ≤ R − w (R one voice's comfortable range; w the arc of the octave a crowd's voice centres cover; one voice has w = 0) | FORMULAS, the range | Read on a bench: not killed, weakly (+9 semitones at the wide end, +1.1 at matched length) |
| V2 | **Steps, and the turn back.** The voice moves mostly by step; a leap is followed by a turn | FORMULAS L4 | The turn back is derived from V1 alone and sits inside the engine's held band (0.43 to 0.73). Steps: a limit of the voice; my plainest cost for them failed a held figure |
| V3 | **Breath.** A line is one breath: 2 to 6 seconds, 8 at most | the engine's perception checks | Held by the engine |
| H1 | **Hearings.** Matter can be home only if it has been heard: what is to return must be sung again as it was, or nearly | FORMULAS L7 (a floor on hearings, 2.5 to 4.5) | A floor only. **Q does not hold it** (clone test, form 0.00), so it stays a limit; the solver keeps it by writing each kind of section once |
| H2 | **Places.** Five to seven pitches to the octave | FORMULAS L1 (five if a wrong note loses the thread, seven if only itself) | Derived there given one named cost; unread |
| H3 | **The song's own matter is small.** 4 to 8 notes can be the song | FORMULAS L8 | Arithmetic; agrees with the spec's hook row |
| B1 | **Stress.** A stressed syllable takes a beat; the bar's first beat takes a stress | the engine (749.4 to 749.7) | Held by the engine. To become a ladder (part 1) |
| B2 | **The line of words** is the unit of the line scale | the object | By definition |
| E1 | **The end.** The song ends at home at every scale at once | derived, not assumed: a store not paid by the end is lost (part 5) | Follows from Q |

**The identity floors, given back whole and named, and why they are not limits here:**
- **`whole_floor`** (a song's join reads above every one of 20 copies of itself with the pitches shuffled inside each line). Read by judging research: its B was killed (random-pitch copies passed 15 of 28), its D not killed (own lines belong more than foreign). By its build a scrambled song passes once in 21, so it cannot meet "every song". **Left out.**
- **`whole_any`** (whole if it passes on any of three streams). Failed: it cannot tell a song from itself with the tune destroyed. **Left out.**
- **The join, "own and bound"** (IDENTITY). Standing: a reading of matter, not a margin; pushed, it is a recipe of form (lemma 8.10). **Its place here is taken by the heard ladder:** the song's own matter, sung again, is the home of that ladder.

**FORMULAS' other laws:** L2 (one origin) is the object's home, assumed here. L3 (two cheapest, three next) is now derived on another ground in part 5; both grounds are named there. L5 (line length from the cost of an end) is a rival ground for "how long". L6, L10, section 8 and its dose form were withdrawn or killed on readings and are **left out**. L9 is suspended and **left out**.

## 4. How it is solved

"The solution of the equations is the song." In order; this is also what the engine would compute.

1. **Choose the lengths.** Units to a journey at each scale: beats to the bar, bars to the line, lines to the section, and the number of sections. *Free among near-ties:* two and three are equally good, four 3% under (part 5). The words' lines decide where they can.
2. **Compute the field** Φ(t) of part 0. Closed form, no search. In the bar the first beat is the home unit (the bar ladder says so); above the bar the last unit is.
3. **Choose which sections return.** A kind of section is written once and sung again as written (limit H1). The order is free among near-ties (part 5); the last section is one already heard.
4. **For each bar, the chord:** a chord whose distance in fifths is the bar's share of the field. *Free:* which chord at that distance; and how the distance is split between harmony and tune, since Q reads only their sum.
5. **For each note, the length:** free (Q reads rhythm only through the bar ladder: on the first beat, on a beat, between beats).
6. **For each note, the pitch:** by step from the last, inside the range (V1, V2), the scale note whose tune rung plus between rung best gives what is left of the field at that beat. *Free:* above or below home; which of several notes at one distance.
7. **End at home** (E1): last note the home pitch, last chord the home chord.
8. **Read Q** and its shares by scale against the ceiling and the law of shares. A scale whose share is far from the law's is the place to mend.

Not yet in the solver: the bass, the words' stresses (the engine's own limits must hold them meanwhile), a level of its own for each kind of section, and copies of lines inside a section.

**Checks that the solver solves the quantity** (`code/equations_checks.py`, `code/equations.py`):

| Check | Result |
|---|---|
| Bare grid, 4 beats × 4 bars × 4 lines × 2 sections: the solver's field | Q 1.169; shares of effort 0.28, 0.28, 0.28, 0.16 |
| Three blind climbs of Q from random starts, 20,000 steps each | 1.117, 1.126, 1.121. **Below the field** |
| A blind climb starting from the field | 1.180: **1% above it**, and the same shape |
| Law of shares for that grid | 0.28, 0.28, 0.28, 0.155; ceiling 1.179 |
| Songs written to the field (4 beats, 4 bars, 4 lines; 40 of each order) | Q 0.921 (A B A B C B), 0.940 (A A B A), 0.914 (A B C D E F), sd about 0.02 |
| The yardstick generator's random songs (60) | Q 0.813, sd 0.047 |
| Written songs above the random mean | 1.00 of them, every order |
| Written songs lower when walked backwards | 1.00 of them (they fall to about 0.80) |
| The yardstick's gross damage lowers Q | on 0.97 to 1.00 of written songs; on 0.47 to 0.57 of random songs |
| Lines shuffled inside sections lowers Q | on 1.00 of written songs |
| **Sections shuffled lowers Q** | **on 0.57 of written songs: near a coin** |
| The field against the written notes, beat by beat, one section, 20 songs | correlation 0.80 (sd 0.03) |

**What the checks say.** The field is the solution of Q on the grid. The notes realise it only roughly: 0.92 to 0.94 where the bare ceiling for those lengths is about 1.2. The loss is in step 4 to 6 (coarse rungs, one chord a bar). The solver has no hold on the order of sections beyond H1.

## 5. What follows from them

Marks: **Derived** (follows from Q, and checked by number), **Derived given** (follows from Q once one named thing is granted), **Assumed** (put in), **Not reached**.

### 5.1 Three exact results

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

### 5.2 The large facts

| Fact | Mark | How |
|---|---|---|
| **A home note** | **Assumed.** | The object brings its home. What is derived: one home to each holding unit (a mean is one place), and the end at home at every scale together (E1) |
| **A regular beat** | **Derived in part.** | Every journey at a scale meets the same trade (same k, same p, an equal share by 5.1a), so the best count of units is the same each time, and it is small: the returns at each scale come evenly. A bar is the journey of beats; a line the journey of bars. *Not forced:* strict evenness. Where two counts tie (two and three), mixing them should cost little, as additive metres do; I have not checked that by number |
| **In twos and threes** | **Derived given** that both are common. | That fact fixes p = 1.3 (5.1c). Then it follows, with nothing further, that **fours are close behind and fives and more fall away**; and that the same small counts hold at every scale, beats in a bar, bars in a line, lines in a section |
| **A small scale** | **Not reached.** | Limit H2 (FORMULAS L1). A pointer only: a journey of n units uses n levels of distance, and n is 2 to 4 |
| **Short phrases** | **Derived.** | The same law at the scale of bars: a line is the journey of 2 to 4 bars. That it is also one breath (V3) is a second ground, not used |
| **In pairs** | **Derived given** p = 1.3. | Two is one of the two best counts. FORMULAS L3 reached two on another ground (the cost of a count); the two grounds do not depend on each other |
| **Repetition** | **Not reached.** A limit (H1). | For: when whole sections are written alike, orders in which a section returns read above all-new orders (below). Against, and decisive: a blind climb of Q lets every copy dissolve (clone test, form 0.00) |
| **Steps and the turn back** | **Not reached** by Q. | Limits V1, V2. The turn back follows from the range (FORMULAS L4). MOTION's Derivation 6 got a late top from a cost on speed; that cost is not in Q |
| **A refrain that differs from its verse** | **Not reached.** | At four and five sections one kind sung throughout reads highest; only at six do two kinds read above one (0.921 against 0.907). What the difference is (higher, longer notes) is untouched |

**The order of sections, as Q reads it** (`code/equations_form2.py`: every order of 4, 5 and 6 sections, 8 songs each written by the solver, ranked by mean Q; `…_output.txt` with four-bar lines, `…_two_bar_lines.txt` as first run).

My expectations, committed before the run, and what came:
- *Orders with a returning section stand above all-new orders.* **Met:** A B C D is last or next to last of 15; A B C D E F is 202 of 203 (two-bar lines), 148 of 203 (four-bar lines).
- *A A B A and A B A B C B in the top quarter.* **Met for A A B A** (2 of 15; 3 of 15). **A B A B C B: met once** (34 of 203), **missed once** (55 of 203).
- *The differences are small, about one sd from best to worst.* **One to two and a half sds** (0.04 from best to worst at four sections, where one order's songs spread by 0.02 to 0.03). Q says little about the order.
- *A A A A at the top would be a mark against the heard ladder as built.* **It is at the top at four sections** (and last of 203 at six). The mark stands against the ladder.
- Not foreseen: with four-bar lines the best orders at every length **begin A A** (the first thing said twice at once). With two-bar lines they do so at four and five sections, not at six. I draw nothing from it yet.

### 5.3 The path facts

| Fact | Mark | What the equations say |
|---|---|---|
| **Departure** | **Derived.** | A journey leaves at once: its first unit already stands at (n−1)^(−1/2) of its top (0.71 of it for three units, 0.58 for four). It does not creep out |
| **How far** | **Derived** in proportion; **not reached** in size. | Q is blind to the size of the whole (2.4): the limits set it. Among the scales the law of shares sets it: like journeys, equal effort. A song whose sections wander three times as far as its bars and lines reads 0.88 of the best; one whose journeys inside the bar are a third the size, 0.96 |
| **How long** | **Derived given** p. | Two to four units, at every scale (5.1c) |
| **The top comes late** | **Derived.** | In every journey the farthest unit is the last one away, just before the return, because the store fades and the last is remembered best. For a song of 4 to 6 sections the farthest section is the last but one, centred at 0.63 to 0.75 of the song. The engine holds 0.65 to 0.85 (749.17) from other grounds. An even arch at every scale reads 0.85 of the best |
| **Each rise above the last** | **Derived**, by nesting only. | Inside a line each bar's journey stands higher than the one before, because the line's own journey is rising under them; then the home bar. Research vectors found the same in checking MOTION |
| **The return** | **Derived.** | It is sudden and whole: one unit, at the mean's far side. A fall is one homecoming however many steps it takes. Returns at several scales fall together at the big joins, and all of them at the end |
| **Its worth** | **Derived.** | (What the store pays)^p, p = 1.3. Each scale that carries a journey adds an equal part; the whole grows as (number of scales)^0.35 |
| **Time's arrow** | **Derived.** | The field walked backwards reads 0.68 of itself. Written songs read lower backwards on every one |
| **The spectrum** | **Derived, but it tells nothing.** | Equal effort at every scale gives the path a spectrum near 1/f (slope −0.85 for the field), the form Voss and Clarke found in music. But the yardstick's random songs read −0.76 on the same path, so this fact cannot tell these equations from none |

## 6. What a great song is, by these equations, as against a merely sound one

**A sound song** stays inside the limits of part 3: it can be sung, held, and scanned.

**A great song is one in which every scale of it, from the beat to the whole, makes a journey of its own; the journeys are alike in size; each rises to its farthest point just before its return; and the returns fall together.** Q is how nearly a song does this, and Q ranks any two songs.

It has a closed form at the top: **Q_max = a(n) · S^((2−p)/2)**, S the number of scales that carry a journey. So greatness, here, is **depth**: how many scales are alive at once, times how well each journey is made. One scale alive gives 0.76; two, 0.96; three, 1.11; four, 1.23.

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

On songs: random within the yardstick's generator 0.81; written to the field 0.92 to 0.94; the bare ceiling for those lengths about 1.2.

**Five questions this puts to a printed score,** in the order of what they cost:
1. Is there a journey at every scale: inside the bar, across the line, across the section, across the song? (A scale with none: a tenth lost each. Only one alive: four tenths.)
2. Read backwards, would it be as good? (It should lose a third.)
3. Does each journey rise to its farthest point just before it comes home, or does it peak in the middle? (An arch: a sixth lost.)
4. Are the journeys alike in size, or does one scale shout? (A tenth.)
5. Do the homecomings fall together at the big joins and at the end?

**What greatness is not, by these equations:** not more repetition, not more surprise, not a farther reach. Q is blind to the size of the whole, and repetition is a limit.

## 7. Why it is not a recipe

**How many songs solve it.** The field is one, once the lengths are chosen. The songs are not:
- **Q is blind** to: which chord stands at a given distance; how distance is split between harmony and tune; which of the notes at a given distance is sung, above home or below; every length of note, but for whether it begins on the first beat, a beat, or between; the key; the tempo; the words; which matter it is that returns.
- **Near-ties are free:** two, three or four units to a journey at each scale; the order of sections.
- A count: at least two pitches and three lengths are open at nearly every note, so a song of 200 notes has more than 6^200 solutions of one field.

**What keeps two solutions apart** is everything in that list. The equations fix when the song is far and when it is home; they do not fix where "far" is.

**The clone test, on Q** (test songs' yardstick, `code/equations_path_test_output.txt`; expectations written first, in `code/equations.py`):

| Mark | First form | Second form (this page) | Expected, second form |
|---|---|---|---|
| T1 to T6 read differently | 0.48, 0.48, 0.62, 0.70, 0.59, 0.34 | 0.36, 0.41, 0.59, 0.80, 0.69, 0.44 | all differ: **met**. "T2 larger than before": **wrong** |
| T7, T8 exact | exact | exact | **met** |
| T9 not a count of returns | met; R² 0.05 | met; R² 0.21 | "met, R² above 0.05": **met** |
| T10 gross damage lowers, every song | 0.46: **failed** | 0.47: **failed** | "fails near a coin": **as expected**. On songs the solver writes it is 0.97 to 1.00 (part 4) |
| T11 clone test | four marks of five | **four marks of five** | "four of five": **met** |
| …no collapse; no single attractor; many maxima; no template | all four met | all four met (with length held, the side mark on templates is missed: two of five at 0.34, 0.40) | |
| …no part collapses | form 0.03: **failed** | **form 0.00: failed.** Chord motion 0.71, section order 0.87, the rest 0.85 to 1.05 | "form fails but above 0.2": **wrong. The heard ladder held no copy under a climb** |

**The solver's own songs, set against each other:** two of one order stand 0.05 to 0.16 apart by the yardstick's shape, where two random songs stand 0.26. Part by part (written / random): intervals 0.12 / 0.30, duration ratios 0.16 / 0.25, contours 0.35 / 0.39, chord motion 0.10 / 0.28. **They are not clones, and they are more alike than they should be.** The narrowness is the solver's (one chord a bar, one way of taking steps), not the field's.

**Leaning lightly** (the lesson of 16 Dec). The solver does not climb Q. It writes once to the field and stops. A blind climb of Q ends lower than the field anyway, and dissolves the copies. Q is for reading where a song is thin (step 8), not for squeezing.

## 8. Every constant, and where it comes from

| Constant | Value | Source |
|---|---|---|
| p, how fast a return's worth grows with what it pays | 1.3 | **Bounds derived** (1 < p < 2, section 2.5). **Value fixed by one fact**: twos and threes are equally good at p = 1.305 (5.1c). Not known otherwise |
| Memory's exponent | ½ | **Borrowed**: ACT-R base-level decay (Anderson and Schooler 1991; Anderson and Lebiere 1998) |
| Memory's offset | one unit of the scale read | **Borrowed** with it; "of the scale read" is **assumed** (2.3) |
| Effort as the square of distance | 2 | **Assumed** (MOTION) |
| Worth counted for the unit's length | u_s | **Assumed** (2.4). Without it the largest scales would carry almost none of Q |
| HEARD, how far unheard matter stands | 3 steps | **Assumed**: as far as the tune's farthest note. With it the four scales of a written song carry near-equal effort (0.30, 0.24, 0.18, 0.28). Not fitted, and not secure |
| Agreement of two lines | degree half, chord half | **Assumed** |
| The rungs: fifths table 0 to 5; tune 0 to 3; bar 0, 1, 2; between 0, 1 | whole steps | **Assumed** (MOTION); the fifths table follows the usual circle |
| Units to a journey | 2, 3 or 4 | **Derived** (5.1c). The solver's default is 4 at each scale (four beats, four-bar lines, four lines). Note: the code reads four fixed scales, and so reads a journey of two 19% under a journey of four, scale for scale; the gain of twos comes only if the scales between are held too (gap 4) |
| In the solver only, not in Q: harmony's part of a bar's distance 0.45; a step's small cost 0.15; the free draw 0.6; range ±6 scale degrees; one chord a bar | | **Free choices** of the writing, inside the limits. They change which solution is written, not what is maximised |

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

Already against it, on made-up songs:
- **Form 0.00 in the clone test.** As a statement about what is maximised, Q is false about repetition. I have moved repetition to the limits; a set that derived it would be the better set.
- **A A A A highest at four sections.** The heard ladder as built counts the mere fading of newness as a homecoming.
- **Sections shuffled: a coin.** The scale of the whole song is the one the solver does not yet write.

What would not show it false: a random song reading high or damage not lowering random songs (they stand at no top of anything); the 1/f spectrum (5.3).

## 10. What I read and what I borrowed

- **ACT-R** (Anderson and Schooler 1991): memory's power-law fading with exponent ½. Used as k, for the store and for heard matter alike.
- **Lerdahl, Tonal Pitch Space (2001); Lerdahl and Krumhansl (2007):** tension has a part inherited from the event above in a tree. Parallel to "home is where the larger journey stands". Not their formula; no tree is built.
- **Farbood (2012):** tension as trends read inside a moving window of attention and memory. Parallel to a store that fills and fades. Not used as a formula.
- **Chunking** (Miller 1956; Cowan 2001): a finished unit is held as one thing. Used in 2.3. Cowan's "about four" is a rival ground for 2 to 4 units to a journey; I did not use it, and note that the two grounds agree.
- **Voss and Clarke (1975, 1978):** 1/f spectra in music. Used only as a check that fails to discriminate (5.3).
- **A variational principle needs** a functional, admissible paths, and a constraint that keeps the maximum finite. Here: W, the paths inside the limits, and effort C. The Cauchy-Schwarz step that makes the mirror of memory the best single journey is MOTION's Derivation 1. The law of shares is the first-order condition of Σ a_s x_s^(p/2) on Σ x_s = 1.

## 11. The gaps, in the order I would take them

1. **Repetition inside the quantity.** The heard ladder is the wrong shape: it pays for newness wearing off. What is needed is a home in matter that a climb cannot dissolve.
2. **The scale of the whole song.** A level for each kind of section, so that the sections' journey is written, not left to the order.
3. **The notes.** A finer setting of the field (two chords a bar where the field moves; the bass; the stresses), to close the gap between 0.93 and 1.2 and to widen the spread between two solutions.
4. **More scales than four.** If a listener holds the half-bar and the pair of bars, twos gain on fours; the reading holds only bar, line and section.

## Files

| File | What |
|---|---|
| `code/equations.py` | Q (the path, the scales, the account) and the solver (`journey`, `field_grid`, `section_field`, `write`); defines P = Q for the yardstick |
| `code/equations_checks.py`, `…_output.txt` | A: journey length by p. B: nine paths at one scale. C: blind climbs against the field. D: what lowers Q. E: damage and distance on written songs. F: units to a journey; the ceiling |
| `code/equations_form.py`, `equations_form2.py`, outputs | the order of sections: first reading (failed expectation, kept), second reading |
| `code/equations_path_test_output.txt` | test songs' path yardstick and clone test on Q |
| `code/equations_v1.py`, `equations_v1_output.txt`, `equations_v1_path_test_output.txt`, `equations_write.py`, `equations_best_field.py` | the first form and its faults, kept as the record |
| `code/motion_path.py` | MOTION's four ladders, used here |
| `MOTION.md`, `FORMULAS.md`, `IDENTITY.md` | the pages this grows from and gathers |
