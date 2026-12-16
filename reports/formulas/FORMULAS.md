**Mantra: engine checked (section 1; for version 2: test songs' and research vectors' checks of version 1, FRAMEWORK v10, THE_YARDSTICK, the maintainer's bar of 16:36; for version 3: both windows' checks of version 2, research vectors' check of the range law, test songs' `judge_late/WHY_NO_PAIRS_YET.md`, the maintainer's 18:42 and 19:43, PROTOCOL.md as amended; for version 5: both windows' checks of version 4, FRAMEWORK v15 to v17, the maintainer's 22:00, the paper's Window 120 on the varied return; for version 6: the maintainer's 02:04 question on the margin, FRAMEWORK v21's answer, judging research's 02:34 readings of P11, the range rule and P-c, test songs' check of version 5; for version 7: both windows' checks of section 8, the maintainer's 03:06, 04:07 and 05:07, FRAMEWORK v24, test songs' dry count of the hook records; for version 8: the maintainer's 07:02 briefing and 08:05 queues, FRAMEWORK v27's `margin_quantity.py`, test songs' P12); goal (a mathematical framework by which we can know for certain, from the notes alone, that the music works, and an engine that writes great music by it; this page serves it by asking what a song is the solution to, before asking which song is better); mathematics first (every law was derived before any figure from a song was set beside it; section 7 says which figures were then read, and where the laws failed them).**

# FORMULAS. What a song is the solution to

*The formulas window's one document. Version 8, 16 Dec 2026 (08:5x), amended after four rounds of checks and the first readings (section 11). No song was opened by me. The arithmetic is in `code/formulas_v1.py` to `_v8.py`, and section 8's value as one computable quantity in `code/identity_quantity.py`, with their outputs beside them. The rule files are `rules/RANGE_RULE.md` and `rules/HOOK_DOSE_RULE.md`.*

## 0. The answer, in one paragraph

**A song is the most particular thing that can still be given back.** It is the solution to this problem: make a sound that is itself and no other (it carries identity), and that other people can take in by ear, hold with nothing written down, and sing back together while it sounds (it survives the give-back). Identity pulls toward the strange. The give-back pulls toward the plain. The shape of music is what the second pull forces on anything that wants the first. Written as an extremum:

> **maximise I(x), the song's identity, subject to: every part of x is given back with chance at least 1 − δ, by a voice and a memory with stated limits, among several singers at once.**

Laws follow from the constraint (section 4). After two checks of the steps, the count is plainer than version 1's: **three large facts derived, four in part, and one, the arch, not derived** (section 5). Two laws are offered for a judge: where in a line a fault falls (L5 step 4; section 12), and, from version 6, **the margin itself: of two sound versions, the one whose most-returned line is the more particular** (section 8).

## 1. What the project already holds on the question (mantra 1)

| Where | What it holds | What it does not hold |
|---|---|---|
| Paper v56, Module 0.4 and Window 51 | The large facts as **measured invariants**: steps 0.394 to 0.578 of intervals, leaps 0.087 to 0.195, a leap turned back 0.43 to 0.73 of the time, the arch the commonest contour, nearly every note in the scale | Why any of them is so |
| Paper, Window 68 | Singing passed down chains converges on small pitch sets, small steps, arches (Anglada-Tort et al. 2023); rhythm chains on a steady beat, groups of two, simple ratios (Ravignani et al. 2016). "Transmission simplifies; repertoires keep the typical" (Street et al. 2022: kept tunes at the median complexity, not the least) | A law that says where between plain and strange the kept tune must sit |
| Paper, Window 123 | A line is arched or falling; its top comes a quarter of the way through; it ends 1.2 semitones under its own mean; its last note is 1.43 times its mean note | A derivation of the shape |
| Paper, Windows 177 to 179 | The old judge is a judge of likeness. Way 2 (order at every scale) tells whole from shuffled. Way 3 (tune and words married) is a gate. Neither ranks | The ways read as one idea |
| TRIED.md | About 700 measures of the written tune failed to rank; way 4 failed six times as a measure; the small fixed core (T2) killed; the heard present's span left | |
| FRAMEWORK v5 | HELD = Σ P(decoded) × R: one listener, five axioms, constants from memory research. Predictions of 1% to 6% | It **assumes** the frames (its F4) and the units; it has no term for what makes a song itself; it derives none of the eight large facts |
| THEORY_information_in_time | Load in bits a second inside a band; four laws; law 1 struck | |
| I2 | Any measure from the notes is a function of the work | |
| Searched and not found in the paper | "radix", "checkpoint" as a law of length, "excursion", "von Hippel", "Carey", "Shannon", "error-correct" | |

**So:** the project holds the large facts as readings and holds a memory account of what is kept. It holds no account from which the large facts follow. That is what this page is for.

## 2. The problem stated: the channel (what is assumed)

Everything in this section is **assumed**. Each item says what it borrows.

| | Assumption | Borrowed |
|---|---|---|
| **A1** | A pitch sung or remembered is the pitch meant plus noise of spread σ. A voice has a range R | σ and R, from measurements of untrained voices (not from songs) |
| **A2** | A time interval remembered or sung has an error in proportion to its length | none for the laws' form |
| **A3** | A change of pitch costs more (error or effort) the larger it is | the cost's exact form is **not** assumed (see L4) |
| **A4** | Memory is finite and nothing is written down. One hearing keeps a finite number of bits a note. Each note carries a chance ε of losing the thread | ε |
| **A5** | Pitches an octave apart count as the same place (voices of men, women and children sit about an octave apart and blend at 2:1) | the ratio 2:1, physics of voices |
| **A6** | The song is given back **with others, while it sounds**. So each singer must know what comes next and when, before it comes | none |
| **A7** | The interval 3:2 can be set exactly by two voices (their partials meet). No other interval but the octave can be set as well | the ratio 3:2, physics of voices |
| **A8** | Breath runs down across a phrase, and a voice's power rises with pitch (6 to 9 dB an octave: Titze and Sundberg 1992) | used only where marked |
| **A9** | **One chance of loss.** The chance ε that a note is lost is the same when a singer keeps the thread (L5) and when a hearing stores a line (L7) | A strong assumption, named at both checks' asking. Whether it also covers the placing of a pitch (L1) is open: version 4 said the arithmetic ruled it out, and that came from even spacing and is **withdrawn** (L1 step 4). It is now a test with a figure |
| **A10** | A place inside a group is held by counting from the group's mark, and each count can slip | the slip's rate, which cancels |

**The principle (P), also assumed:** songs are solutions of the extremum in section 0. Nothing here proves that. The eight large facts are its first test, as the order requires.

**The ensemble (E), also assumed:** read over many songs, P says a repertoire is as varied as its mean cost allows. Then any free choice x is met with frequency **p(x) ∝ exp(−λ c(x)): rarer as dearer.** L4 is E for steps; L3 uses it for groups. E is why the dearer choice is not absent, only rarer.

**Credit where due.** Savage et al. (2015) list the statistical universals of the world's music (discrete pitches, seven or fewer scale degrees, small intervals, arched or falling contours, a steady beat, groups of two and three, short phrases, repetition) and suggest that singing together is what unites them. P turns that suggestion into an extremum and derives the list.

## 3. The quantities (each computable from notes and words)

A record is a list of notes i = 1..N, each with pitch p_i (semitones), onset and length d_i (beats), a syllable, and marks for where lines and sections end.

| | Quantity | Definition |
|---|---|---|
| **Q1** | The frame | The pitch places in use, counted to the octave (N places), with one origin; the beat, with its groups. The **origin** is the place carrying the most protection (Q4). It is found from the notes, not given |
| **Q2** | Step | k_i = the move from note i−1 to note i, in places of the frame |
| **Q3** | Surprise | s_i = −log2 P0(k_i), where P0 is the most varied walk on the frame with this tune's own mean step cost (L4). One number per tune sets P0 |
| **Q4** | Protection | E_i = the total time the song gives note i: its length, times the number of times its line returns with the same notes, plus the rest after it if it ends a line |
| **Q5** | End cost | c_u = (the last note of unit u plus the rest after it) divided by the unit's median note, minus 1. In note-slots |
| **Q6** | Length | L_u = the notes in unit u |
| **Q7** | Hearings | n_u = how many times unit u returns: (a) with the same notes, (b) with the same notes and words |
| **Q8** | Start height | a_u = (first pitch − last pitch) / (σ_u √L_u), σ_u the root-mean-square step in the unit. Used only by L6's lemma |
| **Q9** | Identity | I = Σ s_i over first hearings only. A return adds none |

## 4. The laws

Each law: the statement; what is assumed and what is derived; its constants; the steps; what it predicts that could be false.

### L1. The alphabet: a finite set of places, five or seven
**Statement.** On the sets voices can build by fifths (3, 5, 7), the one that carries the most identity a note is **5 if a misplaced note loses the thread, and 7 if it loses only itself,** for a voice's noise σ from 0.3 to 0.6 semitones. "Five to seven" is the width of what a wrong note costs.
**What changed, three times.** Versions 1 and 2 fixed N by a tolerance; test songs said "5 or 7" was then set by the tolerance. Version 4 let P pick N, but computed on evenly spread places; test songs showed the real sets are not even and that this matters; research vectors showed that under information alone no N is best. Version 5 computes on the real sets, takes a note's worth from L4, and names the cost.
**Steps.**
1. *(Derived from A4.)* A memory that keeps finite bits a note cannot keep a pitch as a free value. A sung pitch must be one of a finite set of places. (Independently, Smith 1971.)
2. *(Assumed, A7.)* The places are reached by the fifth, folded into the octave. Three places have steps of 2.04, 4.98, 4.98 semitones; five have 2.04 and 2.94; seven have 2.04 and 0.90.
3. *(Derived from A1.)* A note is taken for a neighbour with a chance set by its own two gaps. Averaged over the places: at σ = 0.4, **0.007 on five places and 0.082 on seven** (0.069 if the half step is 1.0, test songs' figure); on seven even places it would be 0.032. The half steps do nearly all the damage.
4. *(Derived from L4; test songs' point.)* A note's worth is the entropy of L4's walk on N places at a fixed mean step in semitones, not log2 N: at a mean step of 2 semitones, 1.74, 2.32, 2.74 bits on 3, 5, 7. (Close to log2 N here. Were cost counted in places instead of semitones, more places would add nothing at all; A3 says the cost is the size of the change.)
5. *(Assumed, and named at research vectors' asking.)* **A misplaced note is a note not given back.** P counts notes given back, not information. Under information alone a finer set can always be read as a coarser one, what a note carries rises and flattens with N (research vectors: 2.18 bits at 5, 2.30 at 7, 2.34 at 12, at σ = 0.5), and no N is best. So a finite N comes from this cost and from nowhere else.
6. *(Derived from P, given step 5.)* The best N is the greatest worth × what survives:
   - **dear** (a misplaced note loses the thread, as in L5): **5** at every σ from 0.3 to 0.75; 3 at 0.9;
   - **cheap** (it loses only itself): **7** at every σ from 0.3 to 0.6; 5 at 0.75 and 0.9.
   - At σ = 0.45: dear 1.46, 1.82, 1.41 bits a note for 3, 5, 7; cheap 1.72, 2.28, 2.45.
7. *(Assumed: least description.)* One step size gives every place the same surroundings, so no origin can be found from the tune; two is the least unevenness that marks one. Stacked fifths have exactly two sizes at 2, 3, 5, 7, 12, 17 (Carey and Clampitt 1989).
8. *(Derived; research vectors' point.)* At 12 the two sizes are 23.5 cents apart, far under σ: to a voice 12 has one size and no origin. So 12 and 17 are out for voices.
9. *(Open; version 4's step 4 reversed.)* Version 4 said the pitch loss is too small to be L5's loss. That was even spacing. On the real seven places the pitch loss is 0.03 to 0.08, L5's own range, when σ is 0.28 to 0.40; on five places, when σ is 0.51 to 0.65. **So A9 can cover L1, at one voice noise for each set, and version 4's contradiction is withdrawn.** But it then says something sharp: at one voice noise, a five-place tune's best line is **3 to 11 times as long** as a seven-place tune's (16 against 5 notes at σ = 0.45; 42 against 8 at 0.35). I expect that to be false. It has not been read. If it is false, the loss that sets a line's length is not a misplaced pitch after all, for a reason the notes show and not for one I computed wrongly.
10. *(A limit.)* The pentatonic has no single interval that marks its origin as the seven-place set's tritone does (Browne 1981, test songs' citation; not read by me), so step 7 serves 5 less well than 7.
**Constants.** σ, borrowed (0.3 to 0.9 semitones for occasional singers: Dalla Bella et al. 2007, as cited in TRIED §8c; not read by me); the mean step, about 2 semitones (the paper's Module 0.4 reads 1.7 to 2.1). No tolerance.
**Predicts.** (a) **Five where a wrong note is dear, seven where it is cheap.** A crowd with nothing to hold the pitch, five; a voice with an instrument holding the frame, or a practised voice, seven. (b) In a seven-place tune the two places beside a half step are the least sung (E: they are the dearest; and step 3 says they carry nearly all the misplacing). (c) Step 9's test: five-place tunes with lines several times as long as seven-place tunes' at the same voice. Expected false; it tests whether A9 covers L1.
**Kill.** Untrained crowds singing freely, with no instrument, on twelve or more places; (b) not so.

### L2. The frame: a place code with one origin, in pitch and in time alike
**Statement.** A tune is coded as places against an origin that is sounded again and again; a rhythm as places against a pulse that never stops. The origin is the most protected place, and units end on it.
**Steps.**
1. *(Derived from A1.)* Sing by interval alone and the errors add: after n notes the place is off by σ_I √n. It is off by half a step (d/2) after n* = (d / 2σ_I)² notes. With d = 2 semitones and σ_I = 0.5, n* = 4 notes. An interval code is lost within one phrase.
2. *(Derived.)* So each note must be coded as a place against something held, and the error then does not add. The thing held is the frame.
3. *(Derived, with the tune free to start on any pitch.)* The frame's origin must be findable from the tune itself. It is marked two ways: by the lattice's unevenness (L1 step 4), and by getting the most time. Everything is decoded against it, so losing it costs the most, so it is protected the most.
4. *(Derived.)* Staying on the origin carries no identity. Leaving it does. Returning to it re-sets the frame. **Leave and return is the unit of the code.**
5. *(Derived from A2, A6: the same law in time.)* Intervals of time sung from memory drift apart as √n between any two singers. To sing together one must know the next onset before it comes. The only time frame that can be predicted at every distance from one number is a steady pulse. **The beat is to time what the home note is to pitch.**
6. *(Derived from L5's balance, given two premises; a ceiling, after both checks.)* **How often home need sound, at most.** Premises: (i) only a sounding of the origin re-sets the frame; (ii) a landing on the origin, once the frame is set, carries next to no identity. Then the best gap between origin notes is L5's law with an end cost of one note: an origin note every 1 + √(2/e) notes, **one note in nine to one in six** for e of 0.03 to 0.08. Both checks: premise (i) is too strong. The unevenness of the lattice also marks the origin (step 3; L1 step 7), and the stable places beside it may re-set the frame too. **So this is a ceiling on home's own share, and a figure for the share of whatever re-sets the frame, taken together.** Premise (ii) is an assumption, and Q9 does not give it.
**Constants.** None for the form; e for step 6.
**Predicts.** (a) The home note has the greatest total sounding time and ends the most units. (b) The last pitches of lines are far less varied than their first pitches (an end is pinned, a start is free). (c) The deeper the unit a line closes, the more often it ends on the origin. (d) *Only if the frame is lost as the thread is:* the share of the places that re-set the frame (home, or home with the stable places beside it) falls as lines lengthen. It tests that sub-assumption, not step 6.
**Kill.** A sung tradition, by ear and together, with no steady pulse and no place returned to; or (b) not so; or, for step 6, home's share rising with line length.

### L3. Groups: two is cheapest, three next, and larger groups are built
**Statement.** Holding one's place in a frame nested in groups of g costs (g − 1) / ln g slips a beat, up to a constant. That is least at 2. By E, groups of 3 occur but less often. No larger group is ever primitive.
**What version 1 said, and what the checks showed.** Version 1 offered two counts of what a level costs and said "either way, 2 and 3". Test songs: under A4's own bits a level of g costs log2 g, the total is log2 N for every g, and group size is free. Research vectors: under one count 3 is never chosen, under the other always. Both are right. The cost had to be derived or the law dropped.
**Steps.**
1. *(Derived from L2.)* A bare pulse makes every beat alike, so some beats are marked at a larger period, and so again: a hierarchy.
2. *(Derived from A10 and L2 step 1.)* Inside a group, a place is known by counting from the mark. Counting is an interval code of place: each count can slip, slips add, and the mark re-sets them. This is L2's drift law again, in places instead of pitch. The mean count in a group of g is (g − 1)/2.
3. *(Derived, given A2; the argument is research vectors'.)* A count at level k spans a time g^k beats long. Under A2 a timing error is in proportion to the length timed, so the chance of a slip is the same for a count at every level. A beat meets a level-k count once in g^k beats, and a slip there costs about g^k beats, until the next mark. The two cancel, so each level adds equally. (With an error that did not grow with length, higher levels would be cheaper and large groups favoured: the step rests on A2.) With ln N / ln g levels, the slips a beat are ∝ **(g − 1) / ln g**: 1.443 at 2, 1.820 at 3, 2.164 at 4, 2.485 at 5, 3.083 at 7.
4. *(Derived.)* Nested is always cheaper than flat: 4 as 2·2 costs 1.0 against 1.5; 6 as two threes or three twos costs 1.5 against 2.5; 9 as 3·3 costs 2.0 against 4.0. Flat 5 costs 2.0 and flat 7 costs 3.0; as 2+3 and 2+2+3 they cost 1.4 and 1.86 by the count, **but** their groups are unequal, which breaks the steady pulse one level up (L2 step 5). That cost I cannot count.
5. *(Derived from E.)* Two is the optimum. Three is dearer by a quarter, so it is rarer, not absent.
**Why not bits, and why not a fixed charge.** The count is not memory in bits: it is exposure to slips, which grows with the distance from the last mark. And a fixed charge for each level (suggested in test songs' check) would give a ln N / ln g, which falls as g grows: it favours large groups, not small.
**Constants.** None: the slip rate cancels.
**Predicts.** (a) Two commoner than three at every level, from beat to section. (b) 4, 6, 8 and 9 are always heard as built from twos and threes. (c) 5 and 7 are sung as 2+3 and 2+2+3, never flat. (d) 6 as two threes and as three twos cost the same.
**Not derived.** How much rarer three is (λ is not known); what an uneven group costs.
**Kill.** A tradition whose basic group, not built from smaller ones, is 5 or more; or three as common as two.

### L4. Steps, and the turn back
**Statement.** P0(k) ∝ exp(−λ c(k)): the most varied walk a given mean cost allows. And, apart from that, inside any bounded range a leap is followed by a move back, by an amount that depends only on where it lands.
**Steps.**
1. *(Derived from P and A3.)* To carry the most identity at a given mean cost, choose steps with the greatest entropy at that cost. That is the exponential family above. Dear steps are rare in exact proportion to their cost.
2. *(Derived.)* So I = λ Σ c(k_i) + N log2 Z. **Surprise is cost.** In this ensemble a tune cannot have more surprise without paying more. (Used in section 8.)
3. *(Derived from the range R alone; no cost needed.)* A walk shut in a range has a middle. A leap up lands, more often than not, above the middle; from there most of the room is below. Computed exactly for a walk on 10 to 15 places: after an upward move of 3 or more, the next move that changes pitch is back **0.57 to 0.62** of the time; **0.61 to 0.65** if it landed above the middle; **0.49** if it landed at or below. For three notes drawn at random from any one spread the figure is exactly 2/3.
**Constants.** λ, one per tune (its own mean step). None borrowed.
**Predicts.** (a) The turn back belongs to where the leap lands, not to the leap: a leap that lands at or under the tune's middle is not turned back more than half the time. (von Hippel and Huron 2000 argued this from tessitura; here it is a consequence of R.) (b) The cost function read off a body of tunes, c(k) = −ln p(k) / λ, must match the cost of intervals measured directly on voices.
**Already failed in its plainest form.** If cost is plain distance and a repeated note is free, then p(k) ∝ q^|k| and the share of steps can never exceed **0.343**. The paper's Module 0.4 holds steps at 0.394 to 0.578. **So that form is false,** by a figure the engine already held. I do not re-form it to pass. What stands is the general law, with c to be measured, and one thing the failure shows: **a repeated note is not free.**
**A rival, named.** Tierney, Russo and Patel (2011) put small steps, arched and falling phrases and long last notes down to the cost of producing sound, and find the same in birdsong. A3 is that same cost. So for steps L4 does not part from the rival; it adds only the form (the most varied walk at that cost). Prediction (a) is the range's, and belongs to neither.
**Kill.** (a) not so; or (b) the two costs disagree.

### L5. The phrase: how long, and how it ends
**Statement.** L* = √(2c / ε). And the end cost of a unit grows by equal amounts each time the unit closed doubles: c = c0 ln(S / c0).
**Steps.**
1. *(Assumed, A4.)* Each note loses the thread with chance ε. Once lost, the rest of the phrase is lost. A phrase end re-sets the singer (L2), at a cost of c note-slots that carry nothing new.
2. *(Derived.)* The share of the time that carries is U(L) = (1 − ε)(1 − (1 − ε)^L) / (ε (L + c)). Its maximum is at L* ≈ √(2c / ε). (The same balance as the best interval between saves on a machine that can fail: Young 1974.) Exact maxima are in the output; for c of 2 to 3 slots and ε of 0.03 to 0.08, **L* is 6 to 13 notes.**
3. *(Derived.)* Let a re-set fail with chance e^(−c/c0), and a failed re-set lose the whole unit of size S. The best c minimises c + S e^(−c/c0): c = c0 ln(S / c0). Each doubling of S adds c0 ln 2.
4. *(Derived from step 1; new in version 2.)* **Where a fault falls.** If losing the thread loses the rest of the line, a fault planted at note j of L costs the notes from j to the end. At L = 8, a fault at note 2 leaves 0.12 of the line carried and a fault at note 7 leaves 0.63. **A fault late in a line is cheaper than the same fault early.** The last note is the exception: it is the re-set, and a fault there costs the unit after it (step 3).
5. *(Derived.)* Of two faults on one line, the later is free: the line is already lost. So two faults together cost less than apart, as FRAMEWORK's product form also says; but here by the whole of the later fault's cost, and only when they share a line.
**Constants.** ε and c0, borrowed in principle; but c is read from the notes (Q5), so the law ties two things that can both be read.
**Predicts.** (a) Across tunes, lines are longer where line-ends are held longer, as the square root: a slope of one half on logarithmic axes. (b) The hold at an end rises by equal steps from line to pair to section to song. FRAMEWORK's P-a says only "larger at section ends"; this says by how much. (Research vectors now print this slope beside P-a's sign.) (c) **Late is cheaper** (step 4). This is the law offered for a judge: section 12.
**Kill.** No relation between line length and end cost, or a slope far from one half; or holds that do not rise with depth; or, for (c), singers or listeners in real time who find the early fault no worse than the late one. **(c) is the kill that matters most:** it tests step 1, on which L5 and L7 both stand. *(Mended in version 3, after both checks: step 1 is about a thread lost in real time. A judge reading a printed score loses no thread. Its indifference says nothing about L5; only its preferring the early fault counts against. Section 12 has the outcomes.)*

### L6. The shape of a phrase: withdrawn as a law, kept as a lemma
**What the checks showed.** Both checks, independently: the arch in version 1 came entirely from one assumed step, that a phrase never goes under its last note. A8 gives a falling trend, not a floor; a trend makes the mean a sloped straight line. And predictions (a) to (d) are what any random walk shows once phrases are sorted by where they end, so they could not tell P from no principle at all. **I agree with both. L6 is withdrawn as a law of P.**
**What is kept, as mathematics only.** *Lemma.* A walk that starts a above its end (in units of σ√L), ends on its end and never goes under it has mean height H(t) = s √(2/π) exp(−m²/2s²) + (m + s²/m) erf(m/s√2), m = a(1 − t), s² = t(1 − t); it rises above its start exactly when a < 1. Checked on made-up walks. It says what an arch looks like **given** a floor. It does not say there is one.
**What would have content** (test songs' point): a rate. A plain walk ends on its lowest note 0.28 of the time at 8 notes and 0.22 at 13, and on its highest note exactly as often. "Lines end low" means something only above that. **P does not give the rate.** L2 pins a line's end to a held place; nothing here says the held place is low.
**Equivalent statement** (research vectors): the arch is "home is low", which this page cannot derive.
**The likeliest cause lies outside P.** Tierney, Russo and Patel (2011): one push of breath a phrase, rising then falling, as in birdsong. If that is the cause, the arch is a fact about the body, not about the give-back, and P neither needs it nor explains it.

### L7. Hearings: why songs repeat
**Statement.** A unit must be heard **at least** n = ln δ / ln(1 − r) times inside the song, with r the chance one hearing keeps it whole. So the song holds at most T/n of new matter.
**Steps.**
1. *(Derived from A4.)* If one hearing keeps a unit with chance r, and hearings were independent, n hearings would keep it with chance 1 − (1 − r)^n.
2. *(A bound, after both checks.)* Hearings are not independent. FRAMEWORK's F3 makes a return's worth depend on when it comes, and has measured constants. **One rule for what a return does, as test songs ask: F3's.** Independence is its best case, returns spaced widely enough. So the count above is a floor: n_F3 ≥ ln δ / ln(1 − r). For r of 0.4 to 0.6 and δ of 0.1, **at least 2.5 to 4.5 hearings.**
3. *(Derived only under A9 and one more assumption.)* If the chance a hearing stores a line is the same ε as the chance a singer loses it (A9), then r = (1 − ε)^L; and if every line sits at its own best length (P applied line by line, which is an assumption), then exactly **r ln(1/r) / (1 − r) = L / (L + c)**. The algebra is checked by both windows. The tie is **not derived**: it is what A9 and line-by-line optimality together would imply.
4. *(A table, not a derivation; both checks.)* What returns is what is to be given back. If only the tune is to be given back, the tune returns and the words change (verses). If some words are to be given back too, a part returns whole (a refrain). If everything is, everything returns (a chant). Version 1 called this derived from two switches. It is a classification: the switches are assumed, and the commonest song we hold, one singer with a refrain, shows the "crowd" was the wrong name for the second one. Version 1's claim that through-composed music needs notation is **withdrawn**: without the constraint it is allowed, which is not the same as needing notation, and its kill was near true by definition.
5. *(Derived for three marks; one conditional.)* Where there is a refrain, it is the part given back whole. So against the verse it has: **more returns** (by definition); **longer notes and fewer syllables a beat** (more time a note for the same accuracy, A1 and A3); **its end on the origin more often** (it closes a deeper unit, L2c and L5). And **higher**, only if what matters most is given the most power and power rises with pitch (A8).
**Constants.** δ, a tolerance.
**Predicts.** (a) *Under A9 and line-by-line optimality only:* lines short for their end-holds return more often. A line of 8 notes with an end cost of 2 has r = 0.65; a line of 5 with an end cost of 3 has r = 0.42. **Not to be read as a test of L7.** Read where c and L are both measured, it tests A9. (b) The four marks of the refrain go together.
**Kill.** A tradition passed on by ear whose songs do not return at all.

### L8. The size of what makes a song itself
**Statement.** n_core = log2 M / h notes.
**Steps.**
1. *(Derived.)* To be one song among M a listener could confuse it with, a part must carry log2 M bits.
2. *(Derived from L4.)* A lawful tune carries h bits a note: 2.3 to 3.1 from L4's ensemble at mean steps of 0.8 to 1.5 places; the paper's own reading is 2.8 mid-line (Window 123). (Both checks pass this law as arithmetic.)
3. So for M from a thousand to ten million songs, **n_core is 4 to 8 notes** (3.6, 5.9, 8.3 at h = 2.8).
**Constants.** M, borrowed, but only its logarithm matters.
**Predicts.** A part of 4 to 8 notes is enough to be the song; nothing longer is needed for identity, so everything else may be plain. One line can hold it (L5: 6 to 13 notes).
**What this is not.** It is not the small fixed core (T2, killed): it claims no split of notes into pinned and free. It is a size, from counting.

### L9. Time in proportion to surprise (version 2; restated in version 3)
**Statement.** Among the notes a song keeps, E_i / s_i is one number: the time a note is given, returns counted, is in proportion to its surprise. Whether a song keeps all its notes depends on which reading of P is taken.
**What the check showed.** Version 2 said the ratio is equal "whatever φ is". Research vectors: that needs φ concave; with an S-shaped φ, as F3's recall is, and too little time, the optimum is a corner. **Right, and withdrawn.** The three curves of version 2's check were 1 − e^(−x), x/(1 + x) and √x, all concave.
**Steps.**
1. *(Assumed.)* The chance a note is given back depends on its protection for each bit of its surprise: φ(E_i / s_i), φ rising.
2. *(Derived from P as section 0 states it.)* P asks that **every** part be given back with chance 1 − δ. The least time that does it is E_i = s_i x_δ for every note, with x_δ the place where φ reaches 1 − δ. **One ratio, for any rising φ.** No concavity is needed.
3. *(Derived, the looser reading.)* If P is read as "give back as much as the time allows" (maximise Σ s_i φ(E_i / s_i)), then:
   - φ concave: one ratio at every note (version 2's result);
   - φ S-shaped and time short: **the kept notes share one ratio x\*, where φ(x)/x is greatest, and the rest get nothing.** On made-up surprisals, with half the time full keeping needs, the corner keeps 0.67 of the notes and is worth 60 against 16 for the equal ratio. With time enough, the two agree.
4. *(Derived.)* So on either reading the ratio is equal among what is kept. The readings part on one thing only: **whether a song may carry matter it does not protect.** Under the looser reading and an S-shaped φ it should not: thin protection is worth almost nothing, so what cannot be kept is better left out than sung once.
5. *(Limits.)* A line's last note is outside the law: its time is the re-set's cost (L5). So is its first: after a re-set a note is coded by its place against the origin, not by its step from the line before (L2), so the step surprise of Q3 does not apply there.
**Constants.** None in the condition.
**How this differs from what was tried.** Uniform information density (I9, left): that is surprise a second inside one pass, and a peak at the hook breaks it on purpose. Here returns count as protection, so the hook's peak is lawful if the hook returns most. The maintainer's law 2 (V1: mostly ties): the same thought inside a line, without returns, on 11 places.
**Predicts.** (a) With L4: larger steps land on longer notes or in lines that return more. (b) Among notes in parts that return, the spread of log(E_i / s_i) is small, last notes left out. (c) The fork of step 4: under the looser reading, matter heard once should be scarce in the tune (the words are another matter: a verse's words are to be understood, not given back, which is F1's ground and not this law's).
**Not claimed.** That (b) ranks songs. It is the only place this page's laws leave room for a margin (section 8), and it sits beside a reader that mostly tied.
**Kill.** No relation between a note's surprise and its protection, with returns counted.

### L10. The varied return is a mark (version 5; **withdrawn at the line scale in version 6**)
**Read and failed, on a thin set (judging research, 16 Dec 02:34, research vectors' Pc_RULE).** Test songs sharpened the law to its true reach: a mark is needed only between adjacent identical units, since a verse sung between two refrains already tells which hearing it is. Read so, matched by hearing number: 12 songs; varied endings commoner on adjacent returns in 2, rarer in 5, even in 5. And 62% of late varied returns change the line's **first** half, against step 3. By the rule's letter L10 is withdrawn at the line scale, under power. **I take it, and do not re-form it.** FRAMEWORK's other route passed (varied returns come later: 28 of 40 songs), so what gives variation a worth, where it has been read, is FRAMEWORK's count and not this law. The text below is kept as the record of what was claimed.
**Why it is here.** FRAMEWORK v17 states a gap: its axioms make an exact return best and every change a cost, yet kept songs vary their returns and the engine does so by default (the paper's Window 120 and Principle 26). It names this page's identity as the nearest thing to a reason. This page's own L7 and L9 say the same as FRAMEWORK: a return protects, and a changed note is new matter heard once. So neither page gives variation a worth. One law here does.
**Statement.** A return must differ from its source by a mark, placed at its end, and by no more than a mark, unless something else already tells which hearing it is.
**Steps.**
1. *(Derived from L3 step 1.)* Units that are alike leave a singer unable to tell which one they are in. That is why beats are marked. It holds one level up: two hearings of one line that are alike in every note do not say which hearing this is.
2. *(Derived.)* So the hearings need a mark. The mark is carried by notes that differ, and by L9 every changed note is protection given up. The best mark is the least that can be told: about one bit for a pair, so about one note.
3. *(Derived from L5.)* A mark is needed where the next unit is chosen: at the end, where the re-set is. A change at the start would cost the confirming of the return itself.
4. *(Derived.)* Where the words already differ (a verse), the words are the mark and the tune needs none. Where words and tune both return (a refrain), nothing marks the hearing but the count, and the one hearing that most needs a mark is the last, which closes the deepest unit (L5 step 3).
**Constants.** None.
**What the engine already holds** (Window 120, read after the steps were written): most returns in chart pop are not exact (27% exact); **the change sits at the end** (held, in two collections); the return starts as its source did. Those agree with steps 2 and 3, and they were known, so they are not this law's predictions. The window also found that a return ends **no nearer home** than its source: the mark is a difference, not a closing, and L2's prediction (c) fails at that scale (section 7).
**Predicts, beyond what is held.** (a) Returns with new words are nearer exact in their notes' pitches than returns with the same words, once the re-fitting of notes to syllables is set aside. (b) Among a refrain's returns, the last differs most. (c) The size of the change does not grow with the length of the unit: a mark is a mark.
**Kill.** (c) not so (changes in proportion to length would be variation for its own sake); or the change sitting at the start.

## 5. The eight large facts (regraded after the checks)

| | Fact | From | Status in version 2 |
|---|---|---|---|
| 1 | Songs repeat, in sections; verses change words, a refrain does not | L7 | **Repeat: derived**, as a floor on hearings (2.5 to 4.5). **Verse and refrain: classified, not derived** (was "derived, given the two switches"). Spacing is F3's |
| 2 | Mostly steps; a leap is turned back | L4 | **Turn back: derived** from the range alone, with figures. **Steps: derived as a form** only; the plainest cost failed; a motor rival gives the same fact |
| 3 | Phrases short, and in pairs | L5, L3 | **Short: derived as a law** (√(2c/ε)), given step 1, which the judge's law tests. **Pairs: derived** (two is the optimum of the count), given A10 |
| 4 | A home note, left and returned to | L2 | **Derived**, with no constant. Both checks pass its arithmetic |
| 5 | A regular beat, in twos and threes | L2, L3 | **Beat: derived.** **Two: derived** as the optimum of the count. **Three: derived as the next dearest** (E), not as an equal |
| 6 | Five to seven pitches to the octave; a range of an octave and a half | L1; range below | **Pitches: derived from P given one named cost** (a misplaced note is a note not given back): 5 if it loses the thread, 7 if it loses only itself, on the real fifth-built sets, for σ of 0.3 to 0.6; σ and the mean step borrowed, no tolerance. **Range: derived as a ceiling's direction** (a crowd's lower than one voice's); "an octave and a half" is **not derived** (R and w borrowed) |
| 7 | Phrases arch, and end lower and longer than they begin | L5 | **Longer: derived.** **Arch: not derived** (was "derived, given the floor"; the floor is the whole of it). **Lower: not derived** |
| 8 | The refrain differs from the verse in one direction | L7 step 5 | **Derived** for returns, longer notes, fewer syllables, ending on home. **"Higher" is conditional** on A8 |

**The range (fact 6, second half; restated in version 3 after research vectors' check).** *(Derived from A1, A5.)* A voice sings comfortably within R/2 of its centre. Singing with others in one key it can move the tune only by whole octaves. So a tune of span S fits a crowd only if **S ≤ R − w**, where w is the arc of the octave (0 to 12) that the crowd's voice centres cover once folded. One voice choosing its key has w = 0. Checked by search on made-up crowds.
- **Derived with no borrowed number:** a crowd's ceiling is lower than one voice's, by w, at most 12.
- **Not derived:** the levels. R and w are constants of voices. Version 2 took w at its worst (12) and R as 22 to 24, and called the result the typical case; research vectors showed it is not. "10 to 12 against 16 to 18" is **withdrawn**.
- **A ceiling, not a typical value:** that songs use their room is P, not this law.
- **Rule file:** `rules/RANGE_RULE.md`, written before any reading, for judging research. Kill: crowd tunes reach as wide as solo tunes at the wide end.
- **Read (judging research, 16 Dec 02:34): passed, weakly, as the rule said a pass would be.** The 90th percentile of span is 15 semitones for the hymnal and 24 for the singles (+9, p < .0001) on whole tunes, but only **+1.1 on windows of hymn length: most of the gap is length.** The hymnal's median is 12, none is over 17, and 42% span more than an octave, which by research vectors' line says the crowd's folded voice centres sit close (w well under 12). The law stands as a ceiling's direction, on one contrast with every confound on its side, and by little once length is matched.

**Count.** Derived: 4, 5. Derived in part: 1, 2, 3, 6, 8. Not derived but for its last clause: 7. Version 1 counted six in full or nearly. The checks took the arch, the forms and the range's levels, and gave back a firmer 3 and 5.

## 6. The writer's ways, read as one idea

- **Way 4 (surprising at first, inevitable after) is the principle itself.** "Surprising" is identity under the lawful ensemble; "inevitable" is the give-back. Every attempt to make way 4 a *measure* failed (TRIED §2, §8). L4 step 2 says why a measure of surprise alone must fail: in the lawful ensemble surprise is cost, so it cannot be had free. Way 4 is the thing maximised, not a reading to rank by.
- **Way 3 (tune and words married) is protection put where the identity is,** across two streams that share one time. L9 is its law (time in proportion to surprise); L7 step 5 is its section-level form.
- **Way 2 (the same order at every scale) is L3 seen from far off.** A frame nested in twos, and less often threes, at every level is the same shape at every scale. And it is one law at every level: a thing kept by counting from a mark drifts, a re-set costs time, and the best gap between re-sets is √(2c/ε). Groups (L3: marks nearly free, so the gap is the smallest), origin notes (L2 step 6: a re-set of one note), lines (L5: a re-set of two or three notes) and, by L5 step 3, larger units with larger re-sets. The levels differ only in what a re-set costs and what is lost. An exponent of 1 is the statement that each level carries equal contrast. *(Conjecture, not derived: if no law singles out a level between the phrase and the song, contrast is spread evenly across levels and the exponent is 1; where it departs from 1 marks a level that has a law of its own. The paper's 1.035 over short spans and 0.743 over long would then place such a level.)*
- **Ways 1 and 5** are not named anywhere I can read. They are not placed.

## 7. First checks against figures the engine already holds

Each figure was read **after** its law was written. None was used to form a law.

| Law | Figure held | Outcome |
|---|---|---|
| L4, plainest cost | steps 0.394 to 0.578 (Module 0.4) | **Failed**: the form cannot exceed 0.343 |
| L4, turn back | 0.43 to 0.73 (Module 0.4) | Inside: 0.57 to 0.67 |
| L6 (now only a lemma), where the top comes | a quarter of the way through (Window 123) | Fits at a = 0.93, under the threshold 1; but any walk sorted by its end would (section 11) |
| L6 (now only a lemma), how high | a line ends 1.2 semitones under its mean (Window 123) | **Failed by about four**: 4.6 to 5.7 semitones for 8 notes. The floor is real only some of the time, as test songs read it |
| L8 | the hook row, 4 to 9 syllables (the spec) | Agrees: 4 to 8 notes |
| L2 prediction (c), the deeper close | a return ends no nearer home than its source (Window 120's fifth prediction, failed in two collections); but the chorus's last note is the tonic 49% against the verse's 31% (Window 123) | **Mixed: fails inside eight bars, holds between sections.** The law may hold only where the unit closed is a section |
| P as a whole | kept tunes at the median complexity, not the least (Street 2022, Window 68) | Agrees in kind: P's optimum is on the edge of the give-back, not at the plainest |
| P as a whole | chains by ear converge on few pitches, small steps, arches, a beat, twos (Window 68) | Agrees for pitches, beat and twos. Steps and arches are also what the motor rival gives (section 9, item 5) |

## 8. The margin, from P alone (version 6; the maintainer's question of 16 Dec 02:04)

**The question.** When every cue of two songs is sound, what does this account still differ by between them? Which terms can a writer move, and which way? One pair of sound versions it ranks and no convention does, or its limit stated.

### 8.1 What is left when every cue is sound
P's value for a song is the identity it gets given back:

> **V = Σ over units of I_u × φ(E_u / I_u)**

- **I_u** is the unit's identity: its surprise in bits under the lawful walk (Q3), counted once, at its first hearing (Q9).
- **E_u** is its protection: its notes times its hearings (Q4).
- **φ** is the chance the unit is given back, rising with protection for each bit.

With every cue sound, the terms left are these, and a writer can move each:

| Term | A writer moves it by | Which way P says | Shared with FRAMEWORK? |
|---|---|---|---|
| **Identity of a unit that is kept** | a dearer step, a rarer place, in a line that returns enough | **up**: of two versions both given back, the more particular is the better | **No. This is the term FRAMEWORK does not hold.** Its HELD counts what is kept by length; a bold line and a plain one of one length count alike |
| **Distinct matter** | four lines where two were repeated | **up**, while each still gets its hearings (L7: at least 2.5 to 4.5) | Yes, from another ground (its counts past n\*). The same pair: 8.5 |
| **Protection of a unit** | returning it; longer notes | up to what its identity needs, **no further**: protection past need is idle | Yes (returns stop adding) |
| **The match** (L9) | putting the dearest line where the hearings are | toward one ratio E/I among kept units | Partly (its M2) |
| **Matter heard once** | cutting it, returning it, or making it plain | **plain or out** | Yes (M2) |

### 8.2 A correction to what this section said before
Versions 1 to 5 said: in the lawful ensemble surprise is cost, so "more surprise" cannot be the margin. The first half is right and the second did not follow. What follows is that surprise is never free: a more particular line costs more to give back. **So the margin P names is exactly that cost, paid and survived: of two songs both given back, the one that was dearer to give back.** That mean surprise ranks nothing between different songs (Window 177, the arena) does not test this: different songs protect differently. A pair of versions of one song, protection held, does.

### 8.3 The pair this account ranks and FRAMEWORK does not: the hook, bold against plain
- **The pair.** One song, two versions, every cue sound in both. They differ in **one step of the line that returns most** (the hook, heard 5 times or more): in one version it is a step, in the other a leap of a fifth or sixth, landing on a place of home's triad and turned back after (L4). Same rhythm, words, stresses, range; the song's top note not raised.
- **The prediction.** The version with the leap is better.
- **Why.** d/dI [I φ(E/I)] = φ(r) − r φ′(r), with r = E/I. It is positive wherever the unit is past the knee of φ, which is what "the hook is kept" means. On made-up values (a hook of 8 notes heard 6 times; 22 bits against 26): bold wins under all four forms tried, by 12% to 15% of the hook's worth under three, and by 0.6% under the fourth, where the hook sits just past the knee.
- **Two conditions, printed with the pair (research vectors, 02:57; both taken).** (1) "Past the knee" means past x\* = argmax φ(x)/x, in **both** versions of the hook; and the crossing needs the once-heard line **under** x\*. (2) The leap lands on a stressed or held syllable, and where the step landed, so that the prosody cue (FIT_ACCENT) is equal on both sides and printed before the pair is used. Otherwise the bold side is not sound, FRAMEWORK no longer says "no difference", and the pair parts the pages for a reason neither names (test songs).
- **What convention says (mended after test songs' check).** Version 6 said no convention decides it. That was too strong. No written rule sets a hook's step at a second or a sixth, and the engine's old judge, a judge of likeness, leans to the commoner interval. **But songwriting lore says a hook should take a distinctive interval and a verse line stay speech-like, and that lore predicts both halves of the crossing.** So the pair alone parts this page from likeness and from FRAMEWORK, not from the lore. What parts it from the lore is 8.4.
- **What the accounts say:**
  - this page: bold;
  - FRAMEWORK: no difference (the same length, counts and cues);
  - likeness: plain;
  - interest for its own sake: bold, here and everywhere.
- **The companion pair that tells this page from "interest for its own sake".** The same change in a line **heard once**. This page says **plain** there: under P read strictly a bold line heard once is not given back at all, and under the project's own S-shaped memory law it is worth less than the plain one (−11% to −13% on the made-up values). So the law is a **crossing**: bold where the line returns, plain where it does not. Interest says bold in both; likeness says plain in both; FRAMEWORK says neither matters.
- **What I hold back.** (i) The size is the model's, 1% to 15%, no better than FRAMEWORK's. (ii) Under the two concave forms the once-heard line also comes out bold (by 3% to 4%), so the crossing rests on the S-shape or on P read strictly. (iii) How bold is too bold I cannot say: the leap must stay inside the bench's own floors, and I have no constant for where give-back fails.

### 8.4 The dose form: the law's own claim (version 7; the maintainer, 04:07, on test songs' point)
- **The lore has no count in it.** It says hook against the rest. P says more: **how bold a line should be follows how many times it is heard.**
- *(Derived.)* A line of L notes heard h times has protection L h. Under P read strictly it may carry at most L h / x_δ bits, for any rising φ. Under the looser reading with an S-shaped φ the best identity is I\* = L h / x\*. Either way: **surprise a note = h / x\*, from the plainest line the lattice allows up to the boldest.** On made-up values (knee 1.0): 1.5, 1.5, 2.2, 2.9, 3.6, 4.3 bits a note at 1 to 6 hearings.
- *(A limit.)* Under a concave φ read loosely there is no relation at all: every line is as bold as it can be. So the dose form rests on P read strictly or on the S-shape, as the crossing does.
- **So the judge's form is three levels, not two** (PROTOCOL.md, 04:07): the same one-step change in a line heard once, in a line heard two or three times, and in the line heard most. This page says the preference for the bold version **rises across the three**. The lore says only that the last differs from the first; likeness says plain at all three; interest says bold at all three; FRAMEWORK says none matters.
- **And the bench's form is a trend inside each group** (`rules/HOOK_DOSE_RULE.md`, for judging research at 10:17): a line's share of leaps against its hearings, read among chorus lines and among the other lines apart, so that the lore's step between the groups cannot make it pass. Rising supports this page; flat supports FRAMEWORK, and the lore if the step is there; falling is the kill and points to a cue route (FRAMEWORK v24's three outcomes).
- **A band of hearings, and a freedom inside it (version 8).** *(Derived.)* A line cannot be plainer than the plainest the lattice allows (s_min bits a note) nor bolder than the boldest (s_max). So the rule surprise a note = h / x\* can be met only for h between x\* s_min and x\* s_max. On made-up values (knee 1.0) that is 2.1 to 6.9 hearings.
  - **Inside the band the worth of a sung note is the same however the time is split:** fewer, bolder lines heard more, or more, plainer lines heard less (0.582 bits a sung note at 3, 5 and 6 hearings alike). **This page does not rank those against each other, and says so.**
  - **Below the band** a line cannot be plain enough to be kept (a line heard once is worth half as much a note, or a tenth, by the form). **Above it** a line cannot be bold enough to use its hearings (at 15 hearings, 0.33 against 0.58).
  - **The band's ratio is the lattice's own, s_max / s_min, about 3,** whatever x\* is. Predicts: the hearings of a song's distinct lines sit within a ratio of about 3 of one another, lines heard once apart. Kill: tune lines heard ten times and three times in one song as a matter of course, with the much-heard no bolder.
- **Where the records stand** (test songs, 05:30): no one of the ten records has an exactly returning tune at all three levels, since the engine varies its returns. The pairs need a song designed for it, which is the maintainer's and the writer's to decide, not mine.

### 8.5 The pair shared with FRAMEWORK: a chorus of A B C D against A A B A
FRAMEWORK v21 names it from memory's counts. P gives the same side from identity: identity is counted once, so the second and third A add none, and four lines carry twice two. On made-up values the side is A B C D once the chorus returns 3 to 4 times or more under the S-shaped forms, and A A B A below that: the same condition (FRAMEWORK: 4 or more). **Two grounds, one pair, one condition.** It tests nothing between the pages. **Version 8 adds a third version that does.** A A B A with its A made as bold as its hearings can use. On made-up values, a chorus heard 4 times: A B C D 74, A A B A bold 58, A A B A plain 41 (knee 1.0); 56, 53, 30 (knee 1.5). Heard twice: 37, 37, 21; and 16, **25**, 16. So this page says: (i) **a bold A over a plain A at every count**, which FRAMEWORK, with no identity term, cannot tell apart; (ii) A B C D over even the boldest A A B A once the A's hearings (three times the chorus's) pass the band's top, the same condition FRAMEWORK reaches; (iii) **in a chorus heard only twice, A A B A with a bold A is as good as A B C D or better.** That last is the convention's own case: the repeated line of a real A A B A is its hook. *(Test songs: A A B A's repeats are tune A to new words, so the two grounds agree only if both pages count those near returns alike. Research vectors ran it at half credit and the side holds at four returns or more; I take that run and have not made my own.)*

### 8.6 The limit, stated
- **Inside the band, the split of time into lines and hearings is not ranked** (8.4).
- **A pure re-arrangement is not ranked.** The same lines moved between slots (the bold line in the hook, or heard once) change sides with the form of φ and with how scarce protection is; under P read strictly the two are equal whenever both are sound. Without a constant this page cannot rank them.
- **Identity is ordinal only.** A larger step is dearer (A3); by how much is not known, since L4's plainest cost failed and c(k) is unmeasured.
- **Beyond identity and its protection, this page ranks nothing between sound songs.** It has no term for harmony, for the sound, for what the words mean, or for being moved.
- **And the claim itself may be false.** "The more particular of two things given back is the better" is P. It is an assumption about what songs are for. The hook pair is its first direct test.

### 8.7 The value as one computable quantity (version 8)
The maintainer asked FRAMEWORK for its margin as one quantity computable from a record (08:05). This is the same for the one term FRAMEWORK does not hold. `code/identity_quantity.py`, self-test 6 of 6 on made-up songs.
- **GIVEN_BACK** = the identity, in bits, of the line types heard at least n times; **RATE** = GIVEN_BACK for each sung note, which is what P maximises. Read at n = 3 and n = 5 (L7's floor of 2.5 to 4.5 hearings) and under two prices for a step, four readings, apart. A pair is read only where all four agree in sign.
- **Inputs:** the sung lines as (onset, length, pitch); optionally each line's section label.
- **Each term's formula, every constant and its source** are at the head of the file. Constants: n (L7) and M (L8). Nothing is fitted to a song.
- **Printed beside, none of them a ranking:** the hook's bits against L8's need; DOSE (the song's own trend of boldness on hearings, 8.4); the share of identity heard once; the spread of protection for each bit (L9); the band of hearings.
- **What a record cannot yet supply:** φ and its knee x\* (so P is read strictly, a step at n hearings); the price of a step c(k) (so two prices); the identity of words, rhythm and harmony; near returns; soundness itself.
- **A leak, said:** both prices come from the song's own moves, so a change anywhere shifts every price a little. A bold change in a once-heard line moves GIVEN_BACK by 0.1% to 1.1%, against 4% to 7% for the same change in the hook. So a control reads "within 1.5%", not "unchanged".
- **It is not a ranking of songs,** and no judge has read any pair it orders. It is offered to be printed at build, beside MARGIN, once its floors pass.

## 9. What would show the whole thing false

1. **Take away the constraint and the shape should go.** Tunes passed down a chain by ear converge on the large facts (held: Window 68). Passed down with each learner given a perfect copy to keep, they should not. If they do, the cause is not the give-back.
2. **Each law has a dial outside the music.** More exact pitch, more places (L1). A crowd against one voice: range R − 12 against R. Longer end-holds, longer lines, as the square root (L5). If the dials do not turn the music, P is false.
3. **The thread.** L5 and L7 stand on one premise: lose the thread and the rest of the line is lost. If a judge does not find a late fault cheaper than an early one (section 12), the premise is false and both laws fall.
4. **A9.** If lines short for their end-holds do not return more (L7a), the one chance of loss is not one, and that tie goes. (Its other half, with L1, already went: L1 step 4.) The laws themselves would stand apart.
5. **The margin.** If a judge does not prefer the bold hook (section 8.3), or prefers bold as much in a line heard once, P's identity is not what the better song has more of, and the page explains the shape of songs but not their worth.
6. **The rival.** Where P and the cost of producing sound give the same fact (steps; long last notes), nothing here tells them apart. Birdsong shows those facts without give-back between unrelated singers. P earns its keep only on the facts the rival does not give: the alphabet's size, the frame, the groups, the count of returns.

## 10. What I gave up, and what is weakest now

**Gave up in version 2:** the arch (L6); the forms as a derivation (L7 step 4); "through-composed needs notation"; L1's "least held"; the tie between line length, end cost and returns as a derived prediction.

**Still open:** the margin; harmony; why home is low; why lines end low; how much rarer three is than two; what "moves people" (P is about what survives, not what is felt).

**Weakest steps now, in order:** L5 step 1 (the thread: everything after a loss is lost); A9 (one chance of loss); L1 step 3 (what a misplaced note costs: only bracketed); L2 step 6 (an origin note carries no identity); L9 step 1 (reliability depends on E/s alone); L1 step 6 (least description).

**Constants in all:** σ, R, w, ε, c0, M, and the tolerance δ. The tolerance z is gone (L1 step 3). The ratios 2:1 and 3:2 and the power of a voice are physics. Nothing is fitted to a song.

## 11. The two checks of version 1, and what was done

| Step | Test songs | Research vectors | Done |
|---|---|---|---|
| L6 step 2 (the floor) | A8 gives a trend, not a floor; (a) to (d) are what any walk shows under selection | The floor is "home is low", which the page cannot derive | **Taken in full.** L6 withdrawn as a law; the lemma kept; null rates added; the arch now "not derived" |
| L3 step 2 (a level's cost) | Under bits, group size is free; name an overhead | Under one count 3 never, under the other always | **Taken.** The cost derived from the count (A10 with L2's drift): two is the optimum, three rarer by E. A fixed charge for each level would favour large groups, so that mend is not used |
| L7 step 4 (the switches) | The fourth cell is where most songs sit; kill (c) near true by definition | A table, not a derivation; "allowed" is not "needs" | **Taken in full.** Regraded to a classification; the notation claim and its kill withdrawn |
| L1 step 4 | "Three sizes for no gain" asserted; "5 or 7" is set by z | At 12 the two sizes are under σ, so 12 fails step 4 too | **Taken.** Step 4 marked assumed; the law restated as N σ z ≤ 6; 12 and 17 struck from the set for voices; z tied to ε under A9 |
| L7 step 3 (the tie) | One ε for two losses; lines assumed at their optimum | The same, and algebra confirmed | **Taken.** A9 stated as an assumption; the tie regraded "not derived"; (a) reads as a test of A9 |
| L7 step 1 against F3 | Hearings are not independent | F3 should replace independence | **Taken.** One rule for a return: F3's. L7's count is a floor |

**The checks of version 2, and what was done (version 3):**

| Step | The check | Done |
|---|---|---|
| L3 step 3 (each level adds equally) | Test songs: asserted. Research vectors: holds, given A2's error in proportion to length | **Taken:** the argument written in, and A2 named as its ground |
| L5 step 4 (late is cheaper) | Both: holds as step 1's consequence; but a judge reading a score loses no thread, so its indifference says nothing. Research vectors: FRAMEWORK predicts none only at the line scale | **Taken:** the kill reworded; section 12's outcomes rewritten; FRAMEWORK's prediction worded as research vectors gives it |
| L9 step 2 ("whatever φ is") | Research vectors: needs φ concave; an S-shaped φ gives a corner | **Taken:** withdrawn and restated; the corner case worked; the three curves named |
| The range law | Research vectors: 6 off is the worst case; R should be the comfortable range; only the difference is derived | **Taken:** restated as S ≤ R − w; the levels withdrawn; the rule file tests the difference at the wide end |
| Late is cheaper, the build | Test songs: 0 of 230 lines carry both mirrored sites; a rhyme-word confound | **Chosen:** mirror by stressed syllables (section 12) |
| L1's count (carried from the first round) | Test songs: "5 or 7" is set by z, a tolerance | **Answered in version 4:** no tolerance; P picks N (L1 step 3), and the bracket holds 5 and 7. The same arithmetic showed A9 cannot cover L1, which is said |

**The checks of version 4, and what was done (version 5):**

| Step | The check | Done |
|---|---|---|
| L1 step 3 (the bracket) | Test songs: computed on even spacing; on the real sets the dear end is 5 everywhere; log2 N overstates. Research vectors: under information alone no N is best; name the cost | **Taken in full.** Recomputed on the real sets with a note's worth from L4's walk: 5 at the dear end, 7 at the cheap end. The cost named as an assumption (step 5) |
| L1 step 4 (A9 cannot cover L1) | Test songs: that was the even-spacing figure; on seven real places the pitch loss is in L5's range | **Taken: my withdrawal is withdrawn.** A9 may cover L1; what it then predicts is given with a figure (step 9) and I expect it false |
| L2 step 6 (how often home sounds) | Both: two strong premises; other places re-set the frame too; a ceiling, not a rate | **Taken.** Restated as a ceiling with its premises named; (d) reads whatever re-sets the frame |
| RANGE_RULE.md | Research vectors: no step fails; print the share of tunes above 12 semitones | **Taken:** added to the printed-beside list, before any reading |
| Section 8.3 (version 6) | Research vectors: the derivative is right; say x\* in both versions; the landing must keep FIT_ACCENT equal. Test songs: the lore predicts the crossing too; only its size tracking hearings is P's own | **Taken:** both conditions printed; "no convention" mended; 8.4 written |
| L10 (version 5) | Test songs: the mark is needed only between adjacent identical units. Research vectors: wrote it into Pc_RULE. Judging research: read, 2 up, 5 down, 5 even of 12 | **Taken: withdrawn at the line scale** |

## 12. To the maintainer's bar (16:36): one law for a judge

**The bar:** a law that predicts a choice convention does not, at a size a judge could see.

**What this page mostly cannot offer, and why.** Its laws derive what songs share. What songs share is convention. So nearly every prediction here agrees with convention by construction, and would calibrate a judge, not test a law.

**The one that parts: L5 step 4, late is cheaper.**
- **The form, chosen 15 Dec 20:4x (test songs offered two; I take the first).** Mirror by stressed syllables, not by notes: one planted fault of the bench's own kind, at the line's **second stressed syllable** against its **second-from-last stressed syllable**. Version 2 asked for the second note against the second from last; test songs ran that rule and found it on no line of 230, because the note before a line's last is almost never a stressed syllable on a beat. The near-positions form would build on 3 songs only, too few.
  - L5's cost counts the notes after the fault, so the law still gives a side and a size for every pair: the late fault is cheaper by the notes between the two sites.
  - **Added requirements:** the two sites at least 3 notes apart; the last word of the line one syllable long, so that the late site is not the rhyme word (test songs' confound); the last stressed syllable never a site (it is the re-set). One pair a song.
  - **Printed for every pair, before any reading:** both sites' note numbers, the line's length, each site's distance from the nearer end of the line, and the share of the line L5 says each version carries. An account by edges then also gives a side for each pair (the site nearer an end is worse), so the two can be told apart pair by pair where the distances differ.
- **The prediction.** The version with the late fault is better.
- **Why convention does not decide it.** There is no convention for placing a fault. The nearest lore, that a line's end is what stays, points the other way.
- **What the accounts say:**
  - L5: late is better, by a large margin in a singer;
  - FRAMEWORK: no difference at the line scale (a failed cue costs its own unit, with no place inside it); the word scale is left open, since a misparse can carry forward (research vectors' wording);
  - the weight of the ending: early is better.
- **What each outcome means for this page, with this judge (written before any reading; mended after both checks):**
  - **late preferred, the reason naming the place:** supports L5 step 1;
  - **indifferent:** says nothing about L5. The judge reads a score and loses no thread. Version 2's "L5 and L7 fall" is withdrawn for this judge;
  - **early preferred, the reason naming the place:** against L5 step 1, and L5 and L7 with it.
- **What that costs the test.** With a judge that loses no thread, the law can be supported or hurt but cannot be cleared by silence. Its full test needs singers or listeners in real time, which the project does not have. I say so rather than claim more for the pair.

**The fault (the maintainer, 22:00): the swap.** A stressed syllable on a beat trades places in time with the unstressed note after it; every length stays. Held to the planted-fault floor first (test songs' P11). I agree: it changes one thing.

**A wider form, offered for a dry count only (15 Dec, 23:4x; no pair to be made from it until the count is in).** Test songs' counts say my form and its requirements are the binding limit: 4 lines in 3 songs. Two of my requirements can go without touching what the law predicts:
- **"The line's last word one syllable"** is redundant once the last stressed syllable is never a site: that syllable is the rhyme's stress.
- **"The second stressed syllable against the second from last"** was chosen to hold the edges equal. But every pair already prints each site's distance from the nearer end, so an account by edges gives its own side pair by pair. L5 gives a side for **any** early site against any later one.
- **So the wide form is:** the earliest against the latest stressed syllable in the line that can take the swap, the line's first note and its last stressed syllable left out, the two sites at least 3 notes apart, both on a beat. Where the two beats differ in strength the pair is kept and marked, and read apart from the pairs where they match (a fault on a stronger beat is a larger fault, which is STRESS_BEAT's ground, not L5's).
- **The rule for choosing, written before the count:** if the wide form gives pairs in **6 songs or more**, it replaces the form above; if fewer, the form above stands and the pairs wait for new songs' first records.

**Where it stands (16 Dec 02:34).** The wide form gave 6 songs at equal strength, 8 in all, so by the rule above it replaces the first form (test songs, 00:11). The swap passed the planted-fault floor on 6 of 6 songs with its control at zero (judging research, P11). The pairs are test songs' to build.

**A second law for a judge, from version 6:** the hook, bold against plain, with its companion pair (section 8.3). It is the margin's own test.

**Second, if wanted:** of two faults on one line, the later is free (L5 step 5). It tests nothing between the two pages, so it comes after.

## Sources
- Checked by search (title, authors, journal confirmed): Smith 1971, *Information and Control* 18; Carey and Clampitt 1989, *Music Theory Spectrum* 11(2), 187 to 206; von Hippel and Huron 2000, *Music Perception* 18(1), 59 to 85; Young 1974, *Communications of the ACM* 17(9), 530 to 531; Savage, Brown, Sakai and Currie 2015, *PNAS* 112(29), 8987 to 8992; Titze and Sundberg 1992, *JASA* 91(5), 2936 to 2946; Tierney, Russo and Patel 2011, *PNAS* 108(37), 15510 to 15515 (added in version 2).
- Taken from the repository, not read by me: Dalla Bella et al. 2007 (TRIED §8c); Anglada-Tort et al. 2023, Ravignani et al. 2016, Street et al. 2022 (paper, Window 68); Browne 1981 (test songs' check); Jaeger and Levy 2007 (I9).
- From other windows' checks, not read by me: nothing new in version 3.
- Mathematics used without a source: the mean of a Bessel bridge of dimension 3 (derived in `code/`, checked on made-up walks); the stacked-fifths count; the count law of L3; the first-order condition of L9 (checked numerically).

## Amendments
- 15 Dec 2026, version 1: the principle; eight laws; the eight facts placed; two laws already failing in part against held figures, said; the margin not derived.
- 15 Dec 2026, version 2, after test songs' and research vectors' checks:
  - **withdrawn:** L6 as a law (the arch); the forms as a derivation; "through-composed needs notation" and its kill; L1's "least held"; the tie of L5 to L7 as a derived prediction;
  - **named as assumed:** A9 (one chance of loss), A10 (the count can slip), E (rarer as dearer), L1 step 4 (least description);
  - **derived anew:** L3's cost from the count, with two the optimum; L5 step 4 (late is cheaper) and step 5; L9 (time in proportion to surprise);
  - **restated as bounds:** L1 as N σ z ≤ 6; L7's count as a floor under F3;
  - **the large facts regraded:** three derived, four in part, the arch not;
  - **offered for a judge:** late is cheaper (section 12).
- 15 Dec 2026, version 3, after the checks of version 2:
  - **withdrawn:** L9's "whatever φ is"; the range law's levels (10 to 12 against 16 to 18); the claim that a score-reading judge's indifference fells L5;
  - **restated:** the range law as S ≤ R − w, a ceiling; L9 as one ratio among what is kept, with the corner under an S-shaped curve worked;
  - **argued where it was asserted:** L3 step 3, on A2;
  - **chosen:** late is cheaper mirrored by stressed syllables;
  - **written:** `rules/RANGE_RULE.md` for judging research, before any reading.
- 15 Dec 2026, version 4 (same evening, own work, no new check):
  - **derived anew:** L1's number of places from P with no tolerance (a bracket, by what a misplaced note costs); L2 step 6, how often home sounds; the one re-set law at every level, as a remark under way 2;
  - **withdrawn:** A9's hold on L1, the tie of z to ε, and "tunes on more places have shorter lines", all by the page's own arithmetic;
  - **limit added:** L9 does not apply to a line's first note.
- 15 Dec 2026, version 5 (night), after both windows' checks of version 4:
  - **recomputed:** L1 on the real fifth-built sets with a note's worth from L4's walk: five if a misplaced note loses the thread, seven if it loses only itself;
  - **named as assumed:** a misplaced note is a note not given back (L1 step 5); L2 step 6's two premises;
  - **withdrawn:** version 4's claim that A9 cannot cover L1 (an artefact of even spacing); L2 step 6 as a rate (it is a ceiling);
  - **new:** L10, the varied return as a mark, answering the gap FRAMEWORK v17 states; a wider form of late is cheaper, for a dry count, with its rule;
  - **a held figure set against the page:** Window 120's fifth prediction, against L2 (c) inside eight bars.
- 16 Dec 2026, version 6, after the first readings and the maintainer's question on the margin:
  - **the margin written from P** (section 8): the value left when cues are sound, its terms, which a writer can move and which way; a correction to the section's old bound; one pair this page ranks and FRAMEWORK does not (the hook, bold against plain, with a companion pair that makes it a crossing); the pair shared with FRAMEWORK; the limit;
  - **withdrawn:** L10 at the line scale, by judging research's reading under research vectors' rule;
  - **read:** the range law passed weakly (+9 semitones at the wide end on whole tunes, +1.1 at matched length);
  - **status:** late is cheaper's wide form adopted by its rule; the swap fault passed its floor.
- 16 Dec 2026, version 7, after both windows' checks of section 8:
  - **mended:** "no convention decides it" (the lore predicts both halves of the crossing: test songs); research vectors' two conditions printed with the pair;
  - **new:** 8.4, the dose form (surprise a note = h / x\*), which is what the lore does not give; `rules/HOOK_DOSE_RULE.md`, written before any reading, for judging research at 10:17;
  - **status:** late is cheaper has two clean pairs (songs 61 and 66, test songs); the hook records need a song designed for them.
- 16 Dec 2026, version 8 (own work; HOOK_DOSE_RULE mended at 07:01 on both windows' checks, before any reading):
  - **derived:** the band of hearings (x\* s_min to x\* s_max, a ratio of about 3) and the freedom inside it, which the page does not rank; A A B A with a bold A, as a third version that parts the pages;
  - **written:** `code/identity_quantity.py`, section 8's value as one quantity computable from a record, with what a record cannot supply and a leak in its controls said.
