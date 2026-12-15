**Mantra: engine checked (section 1: Luthier v56 Module 0.4, Windows 51, 68, 123, 177 to 179; TRIED.md; FRAMEWORK v5; the arena; I2; I9; THEORY_information_in_time); goal (a mathematical framework by which we can know for certain, from the notes alone, that the music works, and an engine that writes great music by it; this page serves it by asking what a song is the solution to, before asking which song is better); mathematics first (every law below was derived before any figure from a song was set beside it; section 7 says which figures were then read, and where the laws failed them).**

# FORMULAS. What a song is the solution to

*The formulas window's one document. Version 1, 15 Dec 2026. No song was opened. The arithmetic is in `code/formulas_v1.py`, its output in `code/formulas_v1_output.txt`.*

## 0. The answer, in one paragraph

**A song is the most particular thing that can still be given back.** It is the solution to this problem: make a sound that is itself and no other (it carries identity), and that other people can take in by ear, hold with nothing written down, and sing back together while it sounds (it survives the give-back). Identity pulls toward the strange. The give-back pulls toward the plain. The shape of music is what the second pull forces on anything that wants the first. Written as an extremum:

> **maximise I(x), the song's identity, subject to: every part of x is given back with chance at least 1 − δ, by a voice and a memory with stated limits, among several singers at once.**

Eight laws follow from the constraint alone (section 4). They give the large facts of music (section 5): six in full or nearly, two in part, with what is not derived said plainly. The margin between two sound songs is **not derived** in this version (section 8).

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

**The principle (P), also assumed:** songs are solutions of the extremum in section 0. Nothing here proves that. The eight large facts are its first test, as the order requires.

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
| **Q8** | Start height | a_u = (first pitch − last pitch) / (σ_u √L_u), σ_u the root-mean-square step in the unit |
| **Q9** | Identity | I = Σ s_i over first hearings only. A return adds none |

## 4. The laws

Each law: the statement; what is assumed and what is derived; its constants; the steps; what it predicts that could be false.

### L1. The alphabet: a finite set of places, 5 or 7 to the octave
**Statement.** N ≤ N_max = 12 / (2zσ), and N is one of 2, 3, 5, 7, 12, 17.
**Steps.**
1. *(Derived from A4.)* A memory that keeps finite bits a note cannot keep a pitch as a free value. A sung pitch must be one of a finite set of places. (Independently, Smith 1971: on a noisy channel with a bounded range, the best input uses finitely many values.)
2. *(Derived from A1, A5.)* Two places nearer than 2zσ are mistaken for each other more than the tolerance allows (z = 1.96 for 1 in 20). On the octave, 12 semitones round, that leaves room for 12 / (2zσ) places.
3. *(Assumed, A7.)* The places are reached by the one interval voices can set exactly, the fifth, folded into the octave.
4. *(Derived from L2, by least description.)* If all steps between neighbours are one size, every place is like every other and no origin can be found from the tune (L2 needs one). Two sizes is the least unevenness that marks a place. Three is more to learn for no gain. Stacked fifths have exactly two step sizes only at N = 2, 3, 5, 7, 12, 17 (computed; these are Carey and Clampitt's well-formed scales, 1989).
5. So: σ from 0.26 to 0.44 semitones gives **7**; 0.44 to 0.61 gives **5**; 0.61 to 1.02 gives 3; 12 needs σ under 0.26.
6. *(A limit of step 2.)* The count is for places evenly spread. Stacked fifths are not: at 7, two pairs of places sit a half step apart, nearer than the count allows. Those are the weak places (prediction b).
**Constants.** σ, borrowed: 0.3 to 0.9 semitones for occasional singers (Dalla Bella et al. 2007, as cited in TRIED §8c; I have not read it). z is a tolerance, not a constant of nature.
**Predicts.** (a) More exact voices or instruments, more places: N ∝ 1/σ. Crowds and children sing on 3 to 5. Twelve belongs to instruments and training. (b) In a seven-place tune, the two places with a half-step neighbour are the least sung and the least held, because they are the least safe.
**Kill.** Untrained crowds singing freely on twelve or more places; or (b) not so.

### L2. The frame: a place code with one origin, in pitch and in time alike
**Statement.** A tune is coded as places against an origin that is sounded again and again; a rhythm as places against a pulse that never stops. The origin is the most protected place, and units end on it.
**Steps.**
1. *(Derived from A1.)* Sing by interval alone and the errors add: after n notes the place is off by σ_I √n. It is off by half a step (d/2) after n* = (d / 2σ_I)² notes. With d = 2 semitones and σ_I = 0.5, n* = 4 notes. An interval code is lost within one phrase.
2. *(Derived.)* So each note must be coded as a place against something held, and the error then does not add. The thing held is the frame.
3. *(Derived, with the tune free to start on any pitch.)* The frame's origin must be findable from the tune itself. It is marked two ways: by the lattice's unevenness (L1 step 4), and by getting the most time. Everything is decoded against it, so losing it costs the most, so it is protected the most.
4. *(Derived.)* Staying on the origin carries no identity. Leaving it does. Returning to it re-sets the frame. **Leave and return is the unit of the code.**
5. *(Derived from A2, A6: the same law in time.)* Intervals of time sung from memory drift apart as √n between any two singers. To sing together one must know the next onset before it comes. The only time frame that can be predicted at every distance from one number is a steady pulse. **The beat is to time what the home note is to pitch.**
**Constants.** None for the form.
**Predicts.** (a) The home note has the greatest total sounding time and ends the most units. (b) The last pitches of lines are far less varied than their first pitches (an end is pinned, a start is free). (c) The deeper the unit a line closes, the more often it ends on the origin.
**Kill.** A sung tradition, by ear and together, with no steady pulse and no place returned to; or (b) not so.

### L3. Groups of two and three, at every level
**Statement.** The frame is nested, and each level groups the one below in twos or threes. Larger groups are built from them (4 = 2·2, 5 = 2+3, 7 = 2+2+3).
**Steps.**
1. *(Derived from L2.)* A bare pulse makes every beat alike. A singer joining cannot tell where in the larger pattern they are. So some beats are marked, at a larger period; and those marks are alike in their turn, so again. A hierarchy.
2. *(Assumed: the cost of a level grows with its group size g.)* To span N units takes ln N / ln g levels.
3. *(Derived.)* Total cost ∝ g / ln g if a level costs its g places: 3 is cheapest (2.731), 2 and 4 tie (2.885), 5 costs 3.107, 7 costs 3.597. If a level costs its g − 1 distinctions: 2 is cheapest (1.443), then 3 (1.820), then 4 (2.164). **Under either count the two cheapest primes are 2 and 3.**
**Constants.** None.
**Predicts.** The same rule from beats to bars to phrases to sections: phrases in pairs, sections of two or four phrases.
**Not derived.** Which of 2 and 3 comes first. It turns on the cost's form, which I have not derived. Music prefers 2.
**Kill.** A tradition whose basic group, not built from smaller ones, is 5 or more.

### L4. Steps, and the turn back
**Statement.** P0(k) ∝ exp(−λ c(k)): the most varied walk a given mean cost allows. And, apart from that, inside any bounded range a leap is followed by a move back, by an amount that depends only on where it lands.
**Steps.**
1. *(Derived from P and A3.)* To carry the most identity at a given mean cost, choose steps with the greatest entropy at that cost. That is the exponential family above. Dear steps are rare in exact proportion to their cost.
2. *(Derived.)* So I = λ Σ c(k_i) + N log2 Z. **Surprise is cost.** In this ensemble a tune cannot have more surprise without paying more. (Used in section 8.)
3. *(Derived from the range R alone; no cost needed.)* A walk shut in a range has a middle. A leap up lands, more often than not, above the middle; from there most of the room is below. Computed exactly for a walk on 10 to 15 places: after an upward move of 3 or more, the next move that changes pitch is back **0.57 to 0.62** of the time; **0.61 to 0.65** if it landed above the middle; **0.49** if it landed at or below. For three notes drawn at random from any one spread the figure is exactly 2/3.
**Constants.** λ, one per tune (its own mean step). None borrowed.
**Predicts.** (a) The turn back belongs to where the leap lands, not to the leap: a leap that lands at or under the tune's middle is not turned back more than half the time. (von Hippel and Huron 2000 argued this from tessitura; here it is a consequence of R.) (b) The cost function read off a body of tunes, c(k) = −ln p(k) / λ, must match the cost of intervals measured directly on voices.
**Already failed in its plainest form.** If cost is plain distance and a repeated note is free, then p(k) ∝ q^|k| and the share of steps can never exceed **0.343**. The paper's Module 0.4 holds steps at 0.394 to 0.578. **So that form is false,** by a figure the engine already held. I do not re-form it to pass. What stands is the general law, with c to be measured, and one thing the failure shows: **a repeated note is not free.**
**Kill.** (a) not so; or (b) the two costs disagree.

### L5. The phrase: how long, and how it ends
**Statement.** L* = √(2c / ε). And the end cost of a unit grows by equal amounts each time the unit closed doubles: c = c0 ln(S / c0).
**Steps.**
1. *(Assumed, A4.)* Each note loses the thread with chance ε. Once lost, the rest of the phrase is lost. A phrase end re-sets the singer (L2), at a cost of c note-slots that carry nothing new.
2. *(Derived.)* The share of the time that carries is U(L) = (1 − ε)(1 − (1 − ε)^L) / (ε (L + c)). Its maximum is at L* ≈ √(2c / ε). (The same balance as the best interval between saves on a machine that can fail: Young 1974.) Exact maxima are in the output; for c of 2 to 3 slots and ε of 0.03 to 0.08, **L* is 6 to 13 notes.**
3. *(Derived.)* Let a re-set fail with chance e^(−c/c0), and a failed re-set lose the whole unit of size S. The best c minimises c + S e^(−c/c0): c = c0 ln(S / c0). Each doubling of S adds c0 ln 2.
**Constants.** ε and c0, borrowed in principle; but c is read from the notes (Q5), so the law ties two things that can both be read.
**Predicts.** (a) Across tunes, lines are longer where line-ends are held longer, as the square root: a slope of one half on logarithmic axes. (b) The hold at an end rises by equal steps from line to pair to section to song. FRAMEWORK's P-a says only "larger at section ends"; this says by how much.
**Kill.** No relation between line length and end cost, or a slope far from one half; or holds that do not rise with depth.

### L6. The shape of a phrase
**Statement.** The mean height of a phrase above its last note, at the fraction t of its length, is
**H(t) = s √(2/π) exp(−m² / 2s²) + (m + s²/m) erf(m / s√2), with m = a(1 − t), s² = t(1 − t),**
in units of σ√L, where a is the start height (Q8). With a = 0 it is the half-ellipse **√(8t(1 − t)/π)**.
**Steps.**
1. *(Derived from L2.)* A phrase ends on a held place: its end is pinned. Its start is free.
2. *(Assumed: the end is the floor.)* The phrase does not go under its last note. This is the weak step; A8 (breath running down) is the ground offered for it.
3. *(Derived.)* A walk of small steps (L4) from a start a above its end, ending on its end and never going under it, is a known object (a Bessel bridge of dimension 3). Its mean is H(t). Checked against made-up walks: 0.800 against 0.798 at the middle for a = 0, and within 0.01 at four points for a = 0.86.
4. *(Derived.)* Near the start H = a + t(1/a − a). **The phrase rises above its start, and is an arch, exactly when a < 1:** when it starts less than one spread (σ√L) above where it ends. For a ≥ 1 it only falls. The top is at t = 0.50 for a = 0, at 0.45 for a = 0.5, at 0.38 for a = 0.75, at 0.28 for a = 0.9.
5. *(Derived.)* Without the floor the mean is a straight line from start to end: no arch at all (checked on made-up walks: flat).
**Constants.** None. One number per phrase, a, read from its own notes.
**Predicts.** (a) Arch and falling line are one family, sorted by a, with the change at a = 1. (b) The higher the start above the end, the earlier the top; never, on average, after the middle unless the phrase ends above its start. (c) Phrases that do not end near their lowest note show no arch on average. (d) Phrases that end on their highest note show a valley.
**Kill.** Any of (a) to (d) not so.

### L7. Hearings: why songs repeat, and the three forms
**Statement.** A unit must be heard n = ln δ / ln(1 − r) times inside the song, with r = (1 − ε)^L the chance one hearing keeps it whole. So the song holds at most T/n of new matter. Tied to L5, exactly: **r ln(1/r) / (1 − r) = L / (L + c).** The chance one hearing keeps a line whole is fixed by the share of the line that is not its end.
**Steps.**
1. *(Derived from A4.)* One hearing keeps a unit of L notes whole with chance r = (1 − ε)^L. After n hearings it is kept with chance 1 − (1 − r)^n.
2. *(Derived from P.)* To be given back with chance 1 − δ within the song, each unit returns n times. For r of 0.4 to 0.6 and δ of 0.1, **n is 2.5 to 4.5.**
3. *(Derived by joining L5.)* At its best length, dU/dL = 0. Writing r = (1 − ε)^L, that condition is r ln(1/r) / (1 − r) = L / (L + c), in which ε no longer appears. (To first order, r ≈ e^(−2c/L).) So r, and with it n, follow from L and c alone. A line of 8 notes with an end cost of 2 has r = 0.65 and needs 2.2 hearings; a line of 5 with an end cost of 3 has r = 0.42 and needs 4.3. Checked against the brute-force best length: r 0.66 against 0.65; 0.67 against 0.67.
4. *(Derived, with two switches assumed.)* Words are a second stream on the same time. Switch one: is there more to tell than can be said n times over (a story)? Switch two: is there a part every voice is to give back (a crowd)?
   - no story, a crowd: everything returns, words and tune. **A chant or round.**
   - a story, no crowd: the tune returns n times so it can be followed; the words are new each time. **Verses only.**
   - both: a part where words and tune both return (the refrain) and a part where the tune returns with new words (the verse). **Verse and refrain.**
   - neither constraint binding, that is, with something written down: nothing need return. **Through-composed music needs notation.**
5. *(Derived for three of four marks; one conditional.)* The refrain is the part every voice gives back and the part that holds the song's identity (L8). So against the verse it has: **more returns** (by definition); **longer notes and fewer syllables a beat** (untrained voices need more time a note for the same accuracy, A1 and A3); **its end on the origin more often** (it closes a deeper unit, L2c and L5). And **higher**: only if what matters most is given the most power, and power rises with pitch (A8). That last is conditional on A8.
**Constants.** δ, a tolerance. ε has dropped out.
**Predicts.** (a) **Lines that are short for their end-holds return more often** (step 3). This is the page's sharpest new claim: it ties three readings, L, c and n, with nothing fitted. (b) The four marks of the refrain go together. (c) Traditions without notation have no through-composed songs.
**Not derived.** How returns should be spaced. That is M1's ground (research vectors), not re-derived here.
**Kill.** (a) no relation, or the reverse; (c) a through-composed song tradition passed on by ear alone.

### L8. The size of what makes a song itself
**Statement.** n_core = log2 M / h notes.
**Steps.**
1. *(Derived.)* To be one song among M a listener could confuse it with, a part must carry log2 M bits.
2. *(Derived from L4.)* A lawful tune carries h bits a note: 2.3 to 3.1 from L4's ensemble at mean steps of 0.8 to 1.5 places; the paper's own reading is 2.8 mid-line (Window 123).
3. So for M from a thousand to ten million songs, **n_core is 4 to 8 notes** (3.6, 5.9, 8.3 at h = 2.8).
**Constants.** M, borrowed, but only its logarithm matters.
**Predicts.** A part of 4 to 8 notes is enough to be the song; nothing longer is needed for identity, so everything else may be plain. One line can hold it (L5: 6 to 13 notes).
**What this is not.** It is not the small fixed core (T2, killed): it claims no split of notes into pinned and free. It is a size, from counting.

## 5. The eight large facts

| | Fact | From | Status |
|---|---|---|---|
| 1 | Songs repeat, in sections; verses change words, a refrain does not | L7 | **Derived**, given the two switches (a story; a crowd). The number of returns derived (2.5 to 4.5). Their spacing **not derived** |
| 2 | Mostly steps; a leap is turned back | L4 | **Turn back: derived** from the range alone, with figures. **Steps: derived as a form** (rarer as dearer); the plainest cost **failed** against Module 0.4; the cost itself not derived |
| 3 | Phrases short, and in pairs | L5, L3, L7 | **Short: derived as a law** (√(2c/ε)); 6 to 13 notes with borrowed ε. **Pairs: derived in part**: twos and threes yes; why two before three, **not derived** |
| 4 | A home note, left and returned to | L2 | **Derived**, with no constant |
| 5 | A regular beat, in twos and threes | L2, L3 | **Derived**, with no constant |
| 6 | Five to seven pitches to the octave; a range of an octave and a half | L1; range below | **Derived** with one borrowed constant each (σ; R) |
| 7 | Phrases arch, and end lower and longer than they begin | L6, L5 | **Arch: derived**, given the floor (assumed). **Longer: derived** (L5). **Lower: not derived**; A8 assumes it. P adds only: ends pinned, starts free |
| 8 | The refrain differs from the verse in one direction | L7 step 5 | **Derived** for returns, longer notes, fewer syllables, ending on home. **"Higher" is conditional** on A8 |

**The range (fact 6, second half).** *(Derived from A1, A5.)* A voice of range R can move a tune only by whole octaves to fit itself, so a tune sits up to 6 semitones off a voice's centre. A tune every voice can sing spans at most R − 12; the middle voice, 3 off, can sing R − 6; one voice choosing its own key, R. With R of 22 to 24 semitones: **10 to 12 for all, 16 to 18 for the middle voice.** Predicts: songs for crowds span about an octave; solo songs are wider. Kill: no difference.

**Count.** Derived in full: 4, 5, 6. Derived with a part missing: 1, 2, 3, 7, 8. Not one of the eight is left wholly underived; five carry an honest hole.

## 6. The writer's ways, read as one idea

- **Way 4 (surprising at first, inevitable after) is the principle itself.** "Surprising" is identity under the lawful ensemble; "inevitable" is the give-back. Every attempt to make way 4 a *measure* failed (TRIED §2, §8). L4 step 2 says why a measure of surprise alone must fail: in the lawful ensemble surprise is cost, so it cannot be had free. Way 4 is the thing maximised, not a reading to rank by.
- **Way 3 (tune and words married) is protection put where the identity is,** across two streams that share one time. L7 step 5 is its section-level form.
- **Way 2 (the same order at every scale) is L3 seen from far off.** A frame nested in twos and threes at every level is the same shape at every scale. An exponent of 1 is the statement that each level carries equal contrast. *(Conjecture, not derived: if no law singles out a level between the phrase and the song, contrast is spread evenly across levels and the exponent is 1; where it departs from 1 marks a level that has a law of its own. The paper's 1.035 over short spans and 0.743 over long would then place such a level.)*
- **Ways 1 and 5** are not named anywhere I can read. They are not placed.

## 7. First checks against figures the engine already holds

Each figure was read **after** its law was written. None was used to form a law.

| Law | Figure held | Outcome |
|---|---|---|
| L4, plainest cost | steps 0.394 to 0.578 (Module 0.4) | **Failed**: the form cannot exceed 0.343 |
| L4, turn back | 0.43 to 0.73 (Module 0.4) | Inside: 0.57 to 0.67 |
| L6, where the top comes | a quarter of the way through (Window 123) | Fits at a = 0.93, under the threshold 1 |
| L6, how high | a line ends 1.2 semitones under its mean (Window 123) | **Failed by about four**: the law gives 4.6 to 5.7 semitones for 8 notes. The floor is too hard, and L6's walk has no range though L4 says it must |
| L8 | the hook row, 4 to 9 syllables (the spec) | Agrees: 4 to 8 notes |
| P as a whole | kept tunes at the median complexity, not the least (Street 2022, Window 68) | Agrees in kind: P's optimum is on the edge of the give-back, not at the plainest |
| P as a whole | chains by ear converge on few pitches, small steps, arches, a beat, twos (Window 68) | Agrees: that is the constraint acting alone |

## 8. The margin: not derived

The order's rule is that the margin comes last. It has not come. Three things can be said.

1. **A bound, derived (L4 step 2).** Among lawful tunes of the same length and mean cost, identity is the same. "More surprise" is not the margin and cannot be. This agrees with what the project found by trial (mean surprise ranks nothing: Window 177; the arena).
2. **Where the laws leave room** *(conjecture C1)*: in where the surprise sits against where the protection sits. A surprising note given too little time is lost; a plain note given too much wastes the song. The quantity would be the identity that gets through, **D = Σ s_i over notes with E_i ≥ β s_i**, per beat, with an interior optimum at E_i ∝ s_i. It overlaps the maintainer's law 2 (V1: mostly ties), I5 and way 3; it differs in counting returns as protection and in charging waste as well as loss. It is listed, not claimed.
3. **What I will not claim:** that the song's identifying bits sit in one unit. That is T2's ground, and T2 is dead.

Next version: derive C1 from P with its constant, or strike it.

## 9. What would show the whole thing false

1. **Take away the constraint and the shape should go.** Tunes passed down a chain by ear converge on the large facts (held: Window 68). Passed down with each learner given a perfect copy to keep, they should not. If they do, the cause is not the give-back.
2. **Each law has a dial outside the music.** More exact pitch, more places (L1). A crowd against one voice: range R − 12 against R; refrain against none (L7). Longer end-holds, longer lines, as the square root (L5). A phrase not ending at its floor, no arch (L6). If the dials do not turn the music, P is false.
3. **Two laws must share one cause.** The share of a line that is its end (L5) fixes how often the line must return (L7), with nothing fitted. If lines short for their end-holds do not return more, the two laws do not share a cause.
4. **The facts should weaken where nothing is given back by ear:** music written for trained readers or for machines. If they hold there as strongly, the cause is in the ear alone.

## 10. What I gave up, and what I ask the checkers to try first

**Gave up or left open:** the margin; harmony (nothing here speaks of chords); why two before three; why home is low; the spacing of returns; what "moves people" (P is about what survives, not what is felt, and I do not pretend otherwise).

**Weakest steps, in order:** L6 step 2 (the floor: already failing on height); L3 step 2 (the cost of a level); L7 step 4 (the two switches are assumed, so the forms are derived only given them); L1 step 4 (least description is an argument, not a theorem); L7 step 5's "higher".

**Constants in all:** σ, R, ε, c0, M, and the tolerances δ and z. The ratios 2:1 and 3:2 and the power of a voice are physics. Nothing is fitted to a song.

## Sources
- Checked this turn (title, authors, journal confirmed by search): Smith 1971, *Information and Control* 18; Carey and Clampitt 1989, *Music Theory Spectrum* 11(2), 187 to 206; von Hippel and Huron 2000, *Music Perception* 18(1), 59 to 85; Young 1974, *Communications of the ACM* 17(9), 530 to 531; Savage, Brown, Sakai and Currie 2015, *PNAS* 112(29), 8987 to 8992; Titze and Sundberg 1992, *JASA* 91(5), 2936 to 2946.
- Taken from the repository, not read by me: Dalla Bella et al. 2007 (TRIED §8c); Anglada-Tort et al. 2023, Ravignani et al. 2016, Street et al. 2022 (paper, Window 68).
- Mathematics used without a source: the mean of a Bessel bridge of dimension 3 (derived in `code/`, checked on made-up walks); the stacked-fifths count (computed).

## Amendments
- 15 Dec 2026, version 1: the principle; eight laws; the eight facts placed; two laws already failing in part against held figures, said; the margin not derived.
