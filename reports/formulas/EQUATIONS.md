# EQUATIONS. One set that scores a song and writes one (the joined set)

Formulas window with research vectors, 18 Dec 2026, 03:45 ET. Under `coord/ORDER_the_equations.md` and the maintainer's ruling of 00:08 (build the join). The frame is the formulas window's (version 4: one clock, one span); the listener who says what matter is known is research vectors'. The formulas window owns this page and the module; research vectors checks each step; **test songs read the joined module before either author did.**

**The record behind this page:** `EQUATIONS_v1.md` (version 1 and everything tried and withdrawn before it), `EQUATIONS_v2_v3_v4.md` (the three versions that led here, each with its expectations and readings), `ATTACK_round1.md`, `JOIN_design_formulas.md`.

Mantra. 1. The engine checked first: the paper's line in time (Window 124), gap-fill (Window 51), the summit (749.17); both windows' pages. 2. The goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works, and an engine that writes great music by it, not by imitation. 3. Mathematics forward; no song opened; every figure is from bare paths or made-up songs; every expectation was committed before its run.

## Standing, at a glance

- **One quantity, Q: the worth of a song's homecomings for the effort of its goings away.** It has six constants and no weights: H and memory's exponent are borrowed; p, g and the listener's two are assumed. **p is at present fixed by nothing** (its bounds are derived; the tie that once gave its value was undone by later versions).
- **Read first by test songs (02:56), on made-up songs Q did not write:**
  - T1 to T9 of the path yardstick met;
  - **gross damage lowers Q on 0.89 of songs** (by pitch 0.94), the highest of any measure read; the mark asks every song, so it still fails;
  - the clone test gives four marks of five; **form 0.17** (it was 0.00 in every version before the join);
  - the probes fall as expected: the plain nursery tune at the 92nd percentile, above its own reverse (76.5th) and above the wandering song with no returns (26th); the one-chord vamp, the two-chord song and noise at the bottom.
- **Read by research vectors (03:10), round 2:** a tune re-pitched at the same distances is lowered on 0.97 of songs; random matter laid in a song's own pattern of returns is lowered on 0.70.
- **Read by the maintainer on the engine's own thirteen songs (05:15), the first songs that are neither the set's nor a generator's: it does not pass.**
  - the same in every key, 13 of 13;
  - damage lowers Q on 9 of 13;
  - **backwards reads HIGHER on 11 of 13;**
  - the engine's pick stands at the 39th percentile of its own builds by Q.
  - **Read again with 6/8 as six eighths (08:04): still higher backwards on 9 of 13,** damage on 8. His adapter was two songs of eleven; the rest is the set.
  - Eleven of the thirteen are in 6/8 or 3/4. Research vectors traced most of it on made-up songs (06:17, 06:47); **the cause, derived below (5.5), is in Q and is mine:** time away is cheap, and the arrow lives only in foresight.
- **Exact on bare grids:** how effort divides among the scales, and the ceiling that follows (4.344 read, 4.346 by the law); the breadth law.
- **Derived from one borrowed constant, H = 4 seconds:** a sung line's quick rise and long fall; steps home after a leap; the song's late high point with a short release; and that the journey worth most lasts 16 to 32 seconds.
- **What is weak or failed, said first:**
  - **Time away is cheap** (5.5). For the same store Q reads low-and-long above high-and-short, as (share of time away)^(p/2). From that one property: long notes begun off the beat read as travel, so short-long beats long-short by 1.55 and 6/8 read in two is higher backwards; a bar of three reads under a bar of four on the same notes (test songs' control: 61st percentile against 85.5th); A B A B reads above A A B A; and the solver would not sound home until I laid a floor.
  - **The arrow lives only in foresight** (5.5), and foresight needs a fall long enough to see. Where a line holds its last note the arrow shrinks to a few parts in a hundred, and other things decide.
  - **Copies still dissolve under a blind climb** (form 0.17). Repetition is helped by the join and is still not held.
  - **A unit turned round inside read no lower in my probe** (a coin, 0.50; I expected 0.6 or more), **but the probe was at fault, not the join.** It kept every note that could close, and those carry most of the shape. Turned round in the join's own units, all but the close, the unit is lowered on 0.93 to 0.95 of made-up songs, by nearly a whole spread (research vectors, `join/RULE_R1.md`, rule first). Direction inside a unit is read.
  - **A varied return is marked down on 0.95 of songs,** by little (0.17 sd). I expected no consistent loss. The join has nothing that pays variation; it only charges for it.
  - **The one-chord vamp reads at the very bottom.** If such songs are loved, the breadth law is too hard on a stream left at home.
  - **The order of sections is reached for four sections only** (A A B A, under the floor of hearings), **and that result does not hold on written songs.** The solver's A A B A songs read at the 64th percentile of made-up songs; its A B A B songs at the 100th (18 Dec). Q pays two journeys 1.27 times one. A A B A stands by a limit, not by Q. Verse, refrain and bridge stands 48th of 66.
  - **Inside the bar Q asks for a twentieth of the effort.** I doubt it.
  - **A small form held fixed reads higher slow** (the nursery: 98.5th percentile at 60 a minute, 44.5th at 180). With the form free, tempo is nearly free (2%); what Q fixes is seconds.
  - **A home note, a small scale, and that home is known** are assumed or limits. Research vectors derive the first two on their own ground; not joined here yet.
  - **The solver's notes are dull,** and it still writes every section as new matter.
  - **Nothing has been read on a kept song.** The one reading on songs not made up, the engine's thirteen, did not pass.

## 0. The set on one page

**Object.** A song: notes (pitch, length) and rests in lines, lines in sections; a chord and a bass note at every moment; a bar of b beats; a tempo; a stress on every syllable; a home (pitch, chord, the bar's first beat).

**Path.** X_ℓ(t) ≥ 0: distance from the song's own home in each stream ℓ (harmony, between, tune, bar).

**Scales.** s = note, bar, line, section. Z_{s,ℓ}(i) = [ mean of X_ℓ over unit i − mean of X_ℓ over the unit of the next scale that holds i ]₊ ; Z_s = Σ_ℓ Z_{s,ℓ}.

**One clock, one span.** All time is real time. k(t) = (t/H + 1)^(−1/2).

**Store and return, at each scale.** Each unit i carries a kept share κ_i, at first 1.
- E_s(r) = ∫ before r of Z_s(t) · κ(t) · k(r − t) dt.
- A fall (Z_s only coming down, from Z₁ to Z₂) is one return. It pays σ·E, σ = 1 − Z₂/Z₁; every κ before it becomes κ(1 − σ).
- **Seen coming, by pace:** at each unit i of the fall before the landing the listener carries the last step forward (at this pace home is t_go(i) away): A_pace = Σ_i exp(−[t_go(i) − d_i]₊/H)·(1 − exp(−d_i/H)), not more than 1 − exp(−D_fall/H).
- **Seen coming, because known:** A_known = φ · (1 − exp(−D_known/H)), φ = how well the listener holds the stretch from the journey's top to its landing (0 to 1), D_known its length up to the landing.
- A = max(A_pace, A_known).

**The quantity.**

    W = Σ_s Σ_{returns r at s} ( σ_r E_s(r) )^p · ( 1 + g·A_r )            g = how much a return seen coming adds, at most
    C = Σ_s Σ_ℓ ∫ Z_{s,ℓ}(t)² dt
    Q = (W / T) / (C / T)^(p/2)                    T = sounding length in seconds;   1 < p < 2

**The listener (research vectors').** The song is cut into units where it comes to rest: at a close (a line's end, or a lengthened home-triad note at a strong place) that also ends a fall in the streams' sum, and at every section's end. A unit is the same matter as one of the same length heard before if they agree at three quarters or more of their places (pitch above home and chord root). φ of a unit is the faded count of earlier hearings (exp(−1/16) a unit), not above 1, times the agreement. It is read once at each return, never by the note. There is no gate: a first homecoming, on new matter, is worth what its store pays.

**Limits.** The voice's range, steps and breath; home is known; a kind of section is the same notes each time, and the home kind is heard at least three times; a few places in the octave; the words' stresses (part 3).

**Solution.** For each scale, the best journey J_s for that scale's unit length in seconds (solved by number). Then Φ(t) = Σ_s A_s·J_s, with A_s² ∝ a_s^(2/(2−p)); every stream follows Φ in step; Q_max = L^(p/2)·(Σ_s a_s^(2/(2−p)))^((2−p)/2).

## 1. The object

| Part | In the path |
|---|---|
| Tune | **tune** stream: scale steps to the nearer home pitch, 0 to 3 |
| Harmony | **harmony** stream: the chord's root in fifths from home, 0 to 5; **between** stream: 0 if the tune's note is a chord tone, 1 if not |
| Rhythm | **bar** stream: 0 on the bar's first beat, 1 on another beat, 2 between beats |
| Tempo | turns beats into seconds |
| Matter (which units return) | **the listener's φ**, through foresight only. Not a distance |
| Bass; words' stresses | **not yet streams** (proposed in `EQUATIONS_v1.md` part 1; the yardstick's songs carry neither) |
| Its own home; its bars, lines, sections | every stream is counted from the song's home; the parts are the scales |

Assumed: a step is the same size in every stream; the rungs themselves (MOTION's). Rests are not counted and every stream is relative, so bars of silence and transposition change nothing (T7, T8 exact).

## 2. What is maximised, and why each piece is there

| Piece | Standing | Why |
|---|---|---|
| Home at each scale is where the larger journey stands | **assumed** | a bar in the far part of a line is not far from where the listener now is (Lerdahl's inherited tension is the same thought) |
| A store that fills while away and fades by k | **borrowed** form (ACT-R's exponent ½) | what the listener holds of how far the song has been |
| One clock: k(t) = (t/H + 1)^(−1/2) at every scale, in seconds | **assumed**, replacing two older assumptions (memory counted in each scale's own units; worth weighted by a unit's length) | nothing fades inside the felt present; the same H looks back and forward |
| A fall is one return and pays the share σ of the store | from MOTION | what is paid has left the store |
| Worth (σE)^p, **1 < p < 2 forced** | **derived bounds** | at p ≤ 1 nothing is worth waiting for (the best journey is the shortest there is); at p ≥ 2 the best path is one journey as long as the song |
| Effort ∫Z², squares adding over streams; the store taking the streams' sum | **assumed** | each stream is its own load; the listener has one sense of how far from home the song stands. Consequence: the breadth law |
| A return seen coming is worth more: (1 + gA) | **borrowed** (savouring, Loewenstein 1987; anticipation before the peak, Salimpoor et al. 2011) | |
| …by the **pace** of the approach | from the frame; two cruder forms failed first | a plateau sinking by a hair, or a hover half-way, is not an approach |
| …or because the stretch is **known** | from the join | the listener who knows the matter knows when home comes, however sudden the drop |
| The ratio W/C^(p/2) | | Q is blind to the size of the whole path; the limits set it |

**It is one thing, not a list.** No weights among scales, streams or returns. How effort divides among them is solved (part 5).

## 3. The limits

| | Limit | From | Standing |
|---|---|---|---|
| V1 | **Range.** The tune's span S ≤ R − w | FORMULAS | read on a bench: not killed, weakly |
| V2 | **The turn back after a leap** | FORMULAS L4 | follows from V1. *Steps home are now derived (part 5), not a limit* |
| V3 | **Breath.** A line is 2 to 6 seconds, 8 at most | the engine | held by the engine. *Q's own best line is 8 to 21 seconds: longer. The breath binds* |
| H0 | **Home is known:** the song stands at home more than anywhere else | the object | Q does not supply it |
| H1 | **Hearings.** A kind of section is the same notes each time, or nearly; the home kind is heard at least three times | FORMULAS L7 (a floor of 2.5 to 4.5) | a floor. Q helps (a known return is worth more) but does not hold copies under a climb |
| H2 | **Places.** Five to seven pitches to the octave | FORMULAS L1; research vectors' 5b | derived on their grounds, not Q's |
| B1 | **Stress** on the beat | the engine | to become a stream |
| E1 | **The end** at home | **a limit.** I had it as following from Q (a store not paid by the end is lost) | research vectors' control (03:41): on 20 solver songs, making the last hearing end open lowers Q on only 10. Q does not hold the ending; the solver does |

The identity floors `whole_floor` and `whole_any`, and the join "own and bound", are left out, for the reasons in `EQUATIONS_v1.md` part 3. What remains of them is the listener's φ.

## 4. How it is solved

1. **Choose the tempo and the lengths** so that the journeys last what part 5 says: lines of 8 to 21 seconds (the breath caps them at 8), sections of 32 to 64.
2. **Solve each scale's best journey** for its unit's length in seconds (`best_shape`).
3. **Add them into the field,** each sized by the law of shares.
4. **Order the sections** under H1 and give each kind its level (`best_levels`).
5. **Set the field on its ground** (H0) and **share it among the streams**, in step.
6. **Write:** for each bar a chord at harmony's share; for each beat the rhythm (push off the beat where the bar stream's share is high, land and hold where it is low); for each note the pitch, by step. Free: which chord and which note at a given distance.
7. **End at home.** 8. **Read Q** and its shares against the ceiling and the law.

**Does the solver solve Q?** On a bare grid of 4 beats × 4 bars × 4 lines × 4 sections at 120 a minute: the field reads **4.344; the law's ceiling is 4.346**; a climb starting from the field gains nothing; a blind climb from a random start ends at 2.571; the field walked backwards reads 0.41 of itself. *(These are checks that the solver solves Q. They are not evidence for Q: any quantity falls when its own optimum is disturbed. Test songs' point, taken.)*

**Not done:** the solver writes every section as new matter, though for known matter the best journey is different (part 5); its songs have not been read under the join; its notes are dull (one chord a bar, a tune of two or three notes). The engine's own writers, inside the same field, are the real test.

## 5. What follows

Marks: **Derived** (from Q, checked by number), **Derived given** (one named thing granted), **Assumed**, **Not reached**.

### 5.1 The exact results

**(a) The law of shares and the ceiling.** If scale s returns a_s for its effort and x_s is its share of the effort, Q = Σ_s a_s x_s^(p/2); so x_s ∝ a_s^(2/(2−p)) and Q_max = (Σ_s a_s^(2/(2−p)))^((2−p)/2). Algebra checked by test songs. By number: 4.344 against 4.346. On that grid a_s is 1.48 (beat), 2.63 (bar), 3.27 (line), 2.77 (section), and **the shares are 0.05, 0.24, 0.44, 0.28**: most of a song's effort belongs to the line.

**(b) The breadth law.** (Σ_ℓ Z_ℓ)² ≤ L·Σ_ℓ Z_ℓ², so for a given effort the store is greatest when every stream stands equally far: Q_max gains L^(p/2). On a bare grid: two streams in step 1.922 (law 1.922), three 2.501, four 3.016 against one stream's 1.225; the second stream a beat late 1.630; two streams that divide the scales between them 1.225, no better than one. *(Checked in version 1's account; the later terms touch only the worth, which reads the streams' sum.)*

### 5.2 What H alone gives

**The best journey, by the length of its unit** (`code/equations_realtime.py`, `equations_clock_grid_output.txt`; 0 to 9, the last unit home):

| The unit | New matter | In words |
|---|---|---|
| a beat (0.5 s) | 9 7 5 0 | out at once, steps home |
| a bar (2 s) | 9 6 3 0 | **a quick rise and a long fall** |
| a line (8 s) | 5 9 4 0 | a rise, a top, one step of release |
| a section (32 s) | 5 9 4 0; of six: 4 4 5 9 4 0 | **a slow rise, a late top, a short release** |

**How long a journey should last:**

| The journey's whole length | 0.5 s | 1 s | 2 s | 4 s | 8 s | 16 s | 32 s | 64 s | 128 s | 256 s |
|---|---|---|---|---|---|---|---|---|---|---|
| Its best reading, of the best of all | 0.25 | 0.37 | 0.50 | 0.66 | 0.84 | 0.97 | **1.00** | 0.94 | 0.89 | 0.76 |

A shorter journey stores little before it is home; a longer one has forgotten its start.

**For matter the listener knows** the best journey is different: stay far and drop home at once (9 9 9 0; 7 9 0), and a journey of two units is as good as one of three at the scale of sections. For new matter a pair is worth less than half. *(Solved in version 3, with memory counted in units; not yet solved again on the one clock.)* **New matter must show the way home; known matter may drop home at once. Pairs belong to known matter.**

### 5.3 The large facts

| Fact | Mark | How |
|---|---|---|
| **A home note** | **Assumed** by Q. | Research vectors derive a home that stays and moves (their 5a) from what the present tells of what follows; not joined here |
| **A regular beat** | **Derived in part.** | Every journey at a scale meets the same trade, so the best length is the same each time and the returns come evenly. Strict evenness is not forced |
| **In twos and threes** | **Not reached as stated.** | For new matter journeys want three or more units; for known matter two and three tie. The count that matters is seconds (5.2) |
| **A small scale** | **Not reached** by Q. | Limit H2; research vectors' 5b |
| **Short phrases** | **Derived, with a number.** | 16 to 32 seconds is best and 12 seconds to two minutes within a tenth. Q's own best line (8 to 21 s) is longer than a breath: the limit V3 binds |
| **In pairs** | **Derived for known matter only.** | 5.2 |
| **Repetition** | **Helped, not held.** | A known return is worth up to three times an unknown one, so Q now prefers a song's own matter to come back: re-pitching that destroys the repeats lowers Q on 0.97. But a blind climb still wears the copies away (form 0.17) |
| **Steps, and the turn back after a leap** | **Steps home: derived.** | Only a paced approach is seen coming, so where units are short the best journey leaps out and walks home. The turn back follows from the range (V1) |
| **A refrain that differs from its verse** | **Reached in part.** | A kind of section has one level and Q wants several levels. The section come home to is the one nearest home, and it is the one that must be known. Which kinds and what else differs: not reached |

**The order of sections** (`code/equations_form5.py`, `equations_form6.py`; levels only, read in version 3):
- **With the home kind heard at least three times (H1), A A B A is the best order of four** (0.964; A B A A 0.760). *Expected and met.* It is the best way to hear the home section three times in four and still make one journey with a known return.
- **On written songs it does not hold** (`code/equations_join_solver.py`; the joined module as frozen; expectations first). The solver's songs, ten seeds each:

  | Order | Q, median | Among 200 made-up songs |
  |---|---|---|
  | A B A B | 3.672 | 100th percentile; 10 of 10 above the 90th |
  | A A B A | 2.748 | 64th percentile; none above the 90th |

  - *I expected 16 of 20 above the 90th percentile: failed (10). I expected A A B A above A B A B: failed outright.* The middle figure I asked for (0.84) means nothing, the two orders standing so far apart.
  - **Why, by derivation.** With levels alone, n equal journeys, each adding its own time away, read n^(1 − p/2) times one: two read 2^0.35 = 1.27 times one. Measured: 1.34 under the join, 1.26 under version 4. That is the whole gap.
  - **Why the levels-only account above missed it.** It gave a kind twice heard full knowledge (1.0) and a kind once heard 0.58, and that made up A A B A's loss. Neither real listener does so on written songs: the last return is held at 0.70 in A A B A against 0.69 in A B A B (the join's listener), 0.89 against 0.95 (mine, version 4).
  - **So A A B A's place rests on H1, a limit, not on Q.**
  - **Corrected the same morning (5.5):** I first wrote that Q "pays for dividing" the going away. By the bare law it is the other way round: Q *charges* for dividing the same time away into two journeys (2^(1 − p) = 0.81) and *pays* for A B A B's doubled time away (2^(p/2) = 1.57); together 1.27. At a section's length memory's fade changes how the 1.27 splits, not the 1.27.
- **Six sections: A B A B C B stands 48th of 66.** *Expected in the top half: failed.* The set's favourites are orders like A A B B B A: out, stay far on matter that becomes known, home.

### 5.4 The path facts

| Fact | Mark | What the equations say |
|---|---|---|
| **Departure** | **Derived.** | At once. The paper: a line's first note is its most surprising |
| **Where the top stands** | **Derived for line and song, from H.** | Early where units are shorter than H, late where longer. The line: its first quarter (Window 124). The song: late, with one section of release (749.17 holds 0.65 to 0.85) |
| **How far** | **Derived** in proportion (the law of shares); **not reached** in size | |
| **How long** | **Derived.** | 16 to 32 seconds |
| **The return** | **Derived.** | By steps where units are short and the matter new; with a step of release where long; at once where the matter is known |
| **The cadence: every stream home at once** | **Derived.** | The breadth law: the same returns a beat apart read 15% lower |
| **Time's arrow** | **Derived for the field (0.41 backwards); borne out on the plain tune (92nd against 76.5th); not inside a made-up line's units (a coin).** | |
| **Tempo** | **Derived as seconds, not beats.** | With the form free the best reading moves 2% from 60 to 240 a minute; in bars the best sections grow with the tempo (16 bars at 60, 32 at 120 and over). A small form held fixed reads higher slow |

### 5.5 Two properties of Q that the counterexamples share

Derived first, then checked on bare paths with the expectations committed before the run (`code/equations_two_properties.py`). All three expectations were met. Nothing is changed on their account.

**Property 1. Time away is cheap.** Take one stream on two levels, home and D above it, away for a share f of the time T, in n equal journeys. Above the unit's mean it stands (1 − f)D while away.

    store paid at a return    E = (1 − f) D · fT/n          height × time
    effort                    C = f (1 − f)² D² T            height squared × time
    Q = (n E^p / T) / (C/T)^(p/2) = n^(1 − p) · T^(p − 1) · f^(p/2)

D cancels, as it must. What is left: **Q rises with the share of time spent away, as f^(p/2), and falls with the number of journeys that time is divided into, as n^(1 − p).** Low and long beats high and short.

| What it explains | By the law | Read |
|---|---|---|
| Long-short turned round (short-long: the long note begun off the beat stands away for its whole length) | 2^(p/2) = 1.57 higher backwards | 1.55 on a bare path; 6/8 read in two higher backwards on 24 of 24 made-up songs (research vectors) |
| A bar of three against a bar of four, the same notes | (4/3)^(1 − p) (8/9)^(p/2) = 0.85 in the bar stream | 0.89 on a bare path; Q 9% lower, 61st against 85.5th percentile (test songs' control) |
| A B A B against A A B A | 2^(1 − p) · 2^(p/2) = 1.27 | 1.34 under the join, 1.26 under version 4 |
| The solver's songs sounded the home chord in 2% of bars | f wants to be near 1 | mended by a floor (H0), not by Q |

- **This is one fault, not four.** A bar of a hundred beats would read better still. Effort squares the height and the store does not; that is where it comes from, and it is also where the law of shares and the breadth law come from. I do not yet see how to keep those and lose this.
- **The bar stream makes it acute.** A note keeps the place it began in for its whole length, so a long note begun off the beat is a long stay away. Whether a held note goes on being "away" is a question about the object (part 1), not about Q.

**Property 2. The arrow lives only in foresight, and foresight needs a fall long enough to see.** The store alone prefers a climb and a drop (version 1 read the nursery higher backwards): a store built late has faded less by the time it is paid. (I first added that a store paid in pieces is worth less. That was wrong: a whole descent is paid once, at its landing.) Only (1 + gA) answers that, and A is never more than 1 − exp(−(the fall's length)/H).

| A line, top on its second note, walked home | Forwards over backwards |
|---|---|
| 8 beats, nothing held | 1.46 |
| 8 beats, last 2 held | 1.21 |
| 8 beats, last 4 held | 1.17 |
| 8 beats, last 5 held (three notes move) | 1.06 |
| 6 beats, nothing held | 1.33 |
| 6 beats, last 2 held | 1.05 |
| 6 beats, last 3 held (three notes move) | 1.04 |

- **Where a line holds its last note the arrow shrinks to a few parts in a hundred,** and turning the line round is near a shift of the same repeating figure. The engine's lines end held; its 3/4 lines leave three or four notes moving.
- The bare path still reads forwards a little higher. So held ends alone do not give "higher backwards"; they remove what would have stopped Property 1 and the listener's cutting from giving it.

### 5.6 A candidate against Property 1, dropped: a return is collected on the one clock

**Read first by test songs at 07:53 and false by its own list.** Damage lowers it on 0.78 (my line was 0.85; the join reads 0.89). The tempo pair opened to the 100th percentile at 60 against the 4.5th at 180. The nursery's reverse read a hair above it. On research vectors' cells it halved "higher backwards" in 6/8 read in two (24 of 24 to 13 of 24) and in held 3/4 (18 to 10), and that is not enough. **Why it failed, as I read it:** it scaled a return by h/H, an absolute time, so slow read far better than fast and quick returns fell to a twentieth. Kept below as written before that reading.

**Not the joined module. Not read on the yardstick or the probes by me.** Built behind a switch that is off (`COLLECT`; `code/equations_join_collect.py`); with it off the frozen join reads the same to ten places.

**The derivation.** As the set stands a store is filled over time and a return is foreseen over time, but it is *paid at once*, in no time at all. That is a second, hidden clock of zero seconds, and it is why home need only be touched. Version 4's rule was one clock for everything the listener does. Applied to the paying, with no new constant:

    worth of a return = ( σ E κ )^p ( 1 + g A ),     κ = 1 − exp(−h/H),
    h = the time the landing is held before the path next rises.

For one stream on two levels, with journeys short against H: Q ∝ n^(1 − 2p) [ f^(1/2) (1 − f) ]^p, **highest at f = 1/3: away a third of the time, home two thirds.**

**Checked on bare paths, expectations first** (`code/equations_collect_checks.py`):

| Check | Expected | Switch off | Candidate | |
|---|---|---|---|---|
| Short-long over long-short | 0.60 to 0.69 | 1.549 | **0.646** | met: long on the beat is now the better way round |
| The best share of time away, two levels | a third | five sixths (as much as allowed) | **a third** | met |
| A bar of three over a bar of four | unchanged | 0.888 | 0.888 | met: **not mended**, as derived |
| Forwards over backwards, held line ends | within 0.05 of before | 1.04 to 1.46 | 1.06 to 1.53 | five of seven within; two moved by 0.06 and 0.07. **Not mended** |
| A line's last note held 2 beats, over none | 1.9 to 2.5 | 0.96 | 0.99 | **failed** |
| Held 4 beats, over none | 3.6 to 4.8 | 0.87 | 0.89 | **failed** |

- **What failed, and why.** I derived that a held last note would be paid for, and that the song's long last note would follow. Neither holds. Z is what stands *above the unit's mean*, so the lower half of any line already counts as home and its landing is already long. I had forgotten my own clipping. Those two consequences are withdrawn.
- **Its cost.** Quick returns inside a run become worth about a twentieth of what they were. The small scale's share, which I already doubted, shrinks further.
- **So the candidate answers one counterexample cleanly** (long notes off the beat; 6/8 read in two) **and gives time at home an optimum that is not zero.** It does not touch the bar of three or the arrow at held ends.

### 5.7 A second candidate against Property 1: home is known only as far as it has been heard

**Not the joined module. Not read on the yardstick, the probes or any song.** Behind a switch that is off (`HOME`; `code/equations_join_home.py`); with it off the frozen join reads the same to ten places.

**The derivation.** The fault is that nothing in Q makes time at home worth anything. The first candidate answered with an absolute time and failed on tempo. What is wanted values time at home with no absolute time in it.
- The engine's paper already holds the ground: a tune must establish its own home and can leave it only as far as the margin it has built (I1, "the tune carries its own frame"). The set has a limit that says the same and is not derived (H0).
- In the set the store E is the listener's memory of being *away*: Z summed over the past under memory's fade k. Put beside it, under the same fade, his memory of being *home*:

      c = [ Σ over the past of k · (at home?) ] / [ Σ over the past of k ]            0 ≤ c ≤ 1
      worth of a return = ( σ E c )^p ( 1 + g A )

  "At home" at a scale means standing at or under the mean of what holds the unit; with several streams, the share of the streams that do. A return pays its store only as far as the listener knows where it lands as home.
- No new constant. Stretch the song and c does not move, while its journeys are short against H.
- For one stream on two levels in quick journeys c = 1 − f, so Q ∝ [ f^(1/2) (1 − f) ]^p: **best at a third of the time away.** And a first return to a home never yet heard is worth nothing.

**Checked on bare paths and levels, expectations first** (`code/equations_home_checks.py`): five met, one failed.

| Check | Expected | Switch off | Candidate | |
|---|---|---|---|---|
| Short-long over long-short | 0.59 to 0.67 | 1.549 | **0.625** | met |
| Best share of time away, two levels | a third | five sixths | **a third** | met |
| A A B A over A B A B, by levels, no limit of hearings | 1.8 to 3.0 | 0.79 | **2.41** | met: the order of four sections from Q itself |
| B A A A (begin away, come home once) | 0 | as A A B A | **0** | met: home must be stated first |
| A bar of three over a bar of four | 1.22 to 1.36, turned round | 0.888 | 1.31 | met as declared: **not mended, turned round** |
| Forwards over backwards, bare lines | within 0.05 of before | 1.04 to 1.46 | **0.88 to 1.32** | **failed, and the wrong way** |

- **The failure.** The arrow of a bare line is weakened, and where a line ends held the reversed line now reads higher (0.88 to 0.99). Turned round, a line opens on its held home note, so home is heard first. That is the engine's own shape. My toy lines open away from home, which a sung line need not; whether that excuses it is for songs to say, not for me.
- **The bar of three** now reads above the bar of four. With home on the downbeat alone, three has more of its time at home. I take this as the bar stream's fault (three beats in four coded "away"), which research vectors named; it stays against the candidate until the object is settled.
- **Standing:** worth a reading because of what it would derive (the order of sections, time at home, home stated first, all without a limit). If it makes held line ends read higher backwards on research vectors' cells, it does not serve the engine and is dropped.

## 6. What a great song is, by these equations, as against a merely sound one

**A sound song** stays inside the limits: it can be sung, held, and scanned.

**A great song is one that makes a journey at every scale and in every stream at once, each lasting what a listener can hold, and whose every homecoming he can see coming: by its pace if the matter is new, or because he knows it.** Q is how nearly a song does this, and Q ranks any two songs.

At the top Q_max = L^(p/2)·(Σ_s a_s^(2/(2−p)))^((2−p)/2): **breadth** (how many streams travel together), **depth** (how many scales carry a journey), **foresight** (a_s is greatest where the return is seen coming longest), and **its own matter** (a return known is seen coming whole).

**Questions this puts to a printed score:**
1. Do tune, chords and rhythm leave and land together, or does one travel while the others stay home?
2. Is there a journey across the line, and across the section, each of 8 to 30 seconds or so? (These carry seven tenths of the worth.)
3. Inside the line, on new matter: does it go far early and walk home? Across the song: does the far point come late, with one section to come down in?
4. When matter returns, is it matter the listener has had time to know (three hearings), and does it return where the song comes home?
5. Read backwards, would it be as good? (It should lose more than half.)

**What these equations still leave out, and I think wrongly:** what happens inside the bar (a twentieth of the effort); and variation: a return that comes back changed is only charged for, never paid.

## 7. Why it is not a recipe

**How many songs solve it.** The field is one, once tempo and lengths are chosen. The songs are not: Q is blind to which chord stands at a given distance, which note (above home or below), the key, the words. At least two pitches are open at nearly every note. What the join adds is that the matter must be the song's own when it returns; which matter, Q does not say.

**The clone test** (test songs, 02:56, on the joined module): no collapse, no single attractor, many maxima, no template: **four marks of five.** The fifth fails on form: 0.17, where every other part keeps its spread (0.80 to 1.17). Before the join, form was 0.00 to 0.05 in every version.

**The solver leans lightly:** it writes once to the field and does not climb Q.

## 8. Every constant, and where it comes from

| Constant | Value | Source |
|---|---|---|
| H, the span of the felt present: how far back before memory fades, how far ahead a return is enjoyed | 4 seconds | **Borrowed** range 2 to 8 s. Not fitted. The top's place and the best journey's length turn on it |
| p, how fast a return's worth grows with what it pays | 1.3 | **Bounds derived** (1 < p < 2). **The value is not secure:** it was fixed in version 1 by a tie (two and three units) that later versions undid |
| g, how much a return seen coming adds, at most (the code's SEEN; earlier pages called it s, which this page keeps for the scale) | 2 | **Assumed.** 1 to 3 give the same shapes; the shares depend on it |
| Memory's exponent | ½ | **Borrowed** (ACT-R) |
| The listener: agreement for "the same matter" three quarters; fading exp(−1/16) a unit | | **Research vectors'** (their F3); assumed there |
| The rungs and the streams' room | fifths 0 to 5; tune 0 to 3; bar 0, 1, 2; between 0, 1 | **Assumed** (MOTION) |
| In the solver only: the ground at the field's middle; the top given 0.75 of the room; a step's cost 0.15; the free draws; one chord a bar; a kind's level 0, 1 or 2 | | **Free choices** of the writing |

## 9. What would show it false

**The list committed before the join was built, and how it stands:**

| False if | Read | By |
|---|---|---|
| F2 survives (a tune re-pitched at the same distances lowered on under 0.6) | lowered on **0.97** (−0.52 sd) | research vectors |
| A1 survives (random matter in the song's pattern of returns lowered on under 0.6) | lowered on **0.70** (−0.32 sd): held, **only just** | research vectors |
| The vamp, a loop or noise rises above the median | all at the bottom | test songs |
| Damage falls under 0.81 | **0.89** | test songs |
| A climb runs to loops (a clone mark lost) | none lost; form rose to 0.17 | test songs |
| Closes and returns disagree on most cuts | **they do disagree on made-up songs** (0.20 of line ends end a fall): the generator's lines end where words end. The join cuts only where both agree. How they cut real songs is not known | research vectors |

**Round 2 against the join** (test songs' probes at 04:00; research vectors' checks at 03:41):

| Counterexample | Read | What I make of it |
|---|---|---|
| **A riff song:** one two-bar riff in every section, a note changed each time | 0th percentile, beside the vamp and noise | By the law of shares 0.72 of a song's worth lies in its journeys of lines and sections, and a song of one two-bar idea has none. Q must read it low. It is the vamp's fault in another stream: Q cannot hear what such a song does with its sameness. **Against the set** |
| **The waltz:** the nursery in 3/4 at the same tempo | 54th percentile against the 4/4 tune's 92nd | **Mostly seconds, not three** (`code/equations_join_round2.py`; expectation first). Slowed so that its bar lasts what the 4/4 bar lasts, the waltz reads at the 79.5th (*within 15 points: met*); the 4/4 tune sped up to the waltz's bar length falls to the 73.5th, 19.5 points above the waltz (*within 15: missed*). At 60 a minute the waltz reads at the 92nd. About a third of the gap is not seconds. It is not shown to be the metre either: the two probes are not the same notes (six to a line against eight), and no matched pair has been read |
| **The chorus as the verse moved up a fourth** | below the nursery | As expected: to this listener moved matter is new matter. A listener who knew a tune at another pitch would be a better one |
| **An open first hearing** (research vectors' C2) raises Q on 20 of 20 solver songs; **an open last hearing** (C2′) lowers it on only 10 | | Q pays an open landing wherever it falls. So the antecedent and consequent are not derived, and the end at home is a limit (E1, corrected above) |
| **Units turned round inside, on the solver's own shaped songs** | lowered on 0.60, by a fiftieth of the spread | The same faulty probe as A2 (it kept the closing notes). Asked properly (research vectors' R1): lowered on 0.65 to 0.70 of the solver's songs, by a quarter of a spread; weaker than on made-up songs, but there |

**The engine's thirteen songs (the maintainer, 05:15; `studies/equations_engine/RESULT.md` on his branch):** backwards higher on 11 of 13, damage lower on 9 of 13, the same in every key on 13 of 13. **Against the set, and the heaviest thing against it so far.** His adapter reads 6/8 as two beats, which makes Property 1 bite hardest; that is his to read again. Song 67, in 4/4, also reads higher backwards, so the adapter is not all of it.

**Three candidates on the table, not read; one dropped after its reading; one withdrawn the hour it was built:**
- **Home is known only as far as it has been heard** (5.7). Mine; research vectors to check, test songs to read first.
- **The pull of the approach as a third way a return is seen coming** (research vectors' `engine_shapes/PULL.md`). I have said yes to a candidate and put the hook in (`PULL`, off). Its tables are assumed numbers and would be counted among the constants.
- **A return collected on the one clock** (5.6): **dropped,** false by its own list at test songs' reading.
- **The listener reads a unit by its head** (research vectors' derivation). A return is recognised from its first few notes; a change after the head then costs no foresight, and is paid if it lifts the return's top. That would let variation pay. Composed as `code/equations_join_head.py` with their `held_head.py` unchanged; their rule frozen at 05:50, my own expectations in the module; test songs reads first.
- **"One or the other": withdrawn, never read.** Research vectors derived that the greater-of hides the arrow at known returns and proposed A = 1 − (1 − A_pace)(1 − A_known); I built it as a switch (`code/equations_join_either.py`). Their own check (R1, rule first) then came out false: known units turned round are lowered as often as new ones (0.95 against 0.93). The greater-of hides nothing, and the change has no reason left. The switch stays off; the file is kept as record.

**My other expectations for the join:** probes as called (met); T1 to T9 met, clone test four of five, form under one half (met); F2 by more than 0.3 sd (met). **A2, a unit turned round inside, lowered on 0.6 or more: failed as I asked it (0.50); the asking was at fault (see above).** **A3, a varied return, lowered on under 0.6: failed (0.95).** My private forecast that damage would come in under 0.85: wrong (0.89).

**On kept songs, which I do not open; each a reading for another window under a rule committed first:**
1. **Seconds.** A section's length in seconds does not depend on tempo; in bars it grows with it. Lines and sections sit in the range of 5.2.
2. **Where the top stands.** Early in the line's journey of bars; late in the song's journey of sections; and, a new prediction, in a section's journey of lines the second line of four with the third a step down.
3. **Time's arrow.** Kept songs read lower backwards.
4. **Shares.** Most of the effort sits at the scale of the line.
5. **Known returns.** Returns at once (no step of release) fall on matter already heard; returns on new matter come by steps.
6. **Statement B,** as the final exam; a pass that vanishes when tempo is held does not count.
7. **The writer's judgment of the printed score** of songs written to the field by the engine's own writers.

## 10. What was read and borrowed

ACT-R (Anderson and Schooler 1991). Lerdahl 2001; Lerdahl and Krumhansl 2007 (tension inherited down a tree: a parallel). Farbood 2012 (tension read in a moving window of the order of H: a parallel). Loewenstein 1987 (savouring: the form of the foreseen term). Salimpoor et al. 2011 (anticipation and peak are two phases). Huron 2006. Chunking (Miller 1956; Cowan 2001), used in versions 1 to 3 and taken out in version 4. From research vectors: the listener's units cut at closes, partial matching (their F3), and the result that paying by the note pays persistence (why matter is read once at each return).

## 11. The gaps, in order

1. **Variation.** A changed return is only charged for. Research vectors' own 5d says a varied return is what goes on paying; nothing in Q yet says so.
2. **Copies under a climb** (form 0.17). (The arrow inside a unit is no longer on this list: read properly, it is there.)
3. **Time away is cheap (5.5).** It stands behind the engine's songs reading higher backwards, the bar of three, the order of sections and the floor H0. The next thing to work on after variation, and perhaps before it.
3a. **The order of sections.** Not reached even for four on written songs: Q pays for more journeys (n^(1 − p/2)) and neither listener pays a twice-heard return enough to answer it. What p is, and what a second and third hearing are worth, are the same question.
4. **The solver:** its A B A B songs stand at the top of the made-up songs under the join, so it does write to the joined quantity; known matter written as known; the bass and the stresses as streams; a tune that travels.
5. **The small scale's share; home known inside the quantity; a home note and a small scale brought in from research vectors' side; p.**

## Files

| File | What |
|---|---|
| `code/equations_join.py` | **the joined module** (P = Q). Needs `code/equations.py`, `motion_path.py` and `code/join_rv/` (research vectors' `held.py` at their 0bb48b43 and `JJ_module.py`, unchanged). Frozen at 7c6fc5e2 as test songs read it; 5e1010f7 adds only an error in place of a silent fallback |
| `code/equations_join_either.py` | withdrawn, never read: the two cues as one-or-the-other |
| `code/equations_join_round2.py` and output | my answer to the waltz |
| `code/equations_join_home.py`, `equations_home_checks.py` and output | a candidate, not the joined module: home known only as far as heard; five bare checks met, one failed |
| `code/equations_join_head.py`, `join_rv/join/held_head.py` | a candidate, not the joined module: research vectors' head-read listener, their file unchanged |
| `code/equations_join_collect.py`, `equations_collect_checks.py` and output | dropped: a return collected on the one clock; false by its own list at test songs' reading |
| `code/equations_two_properties.py` and output | the two properties, derived and checked on bare paths; three expectations met |
| `code/equations_join_solver.py` and output | the solver's songs under the join; two expectations failed |
| `code/equations_clock.py`, `equations_known.py`, `equations.py` alone | versions 4, 3 and 2 |
| `code/equations_realtime.py`, `equations_clock_*`, `equations_tempo.py`, `equations_form5.py`, `equations_form6.py`, with outputs | the derivations and readings this page quotes from my side |
| test songs' `studies/math_checks_test_songs/EQUATIONS_CHECK.md`; research vectors' `attack/RULE_round2_join.md` | the readings of the join |
| `EQUATIONS_v1.md`, `EQUATIONS_v2_v3_v4.md`, `ATTACK_round1.md`, `JOIN_design_formulas.md` | the record |
