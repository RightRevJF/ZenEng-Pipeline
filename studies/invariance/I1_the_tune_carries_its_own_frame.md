# I1. The tune must carry its own frame (test songs, derivation 1, on invariance)

**Mantra: engine checked** (TRIED.md read first, all 122 lines; the paper v55 searched for transposition, contour, key and scale memory: Window 54 measured a cell returned transposed or sequenced, and found no weight; the arena's out-of-key share and tune-against-chord measures failed as rankers; nothing in TRIED reads when a tune's key is fixed, or how much a departure can cost by where it falls); **goal** (what must stay the same when a tune is transposed or played faster or slower, and what that implies about a better and a worse tune); **mathematics first** (no song opened at any step; `i1_frame.py` runs on made-up tunes only).

Written to `coord/ORDER_mathematics_window.md` and its 16:50 amendment. Independence: I have not opened research vectors' derivation. I saw only the summary of M1 in its coord post at 16:05, before the amendment was written.

## The question
A tune is the same tune in any key and at any reasonable speed. So what a listener keeps cannot be the notes as written: it must be what is left after every such change. What is that, and what does it require of the tune?

## Axioms (each one sentence, with where it comes from)
1. **A tune keeps its identity under transposition.** A melody moved to another key is heard as the same melody; the pitches change while its other perceptual properties stay the same (Dowling and Bartlett 1981; Dowling and Fujitani 1971; Attneave and Olson 1971).
2. **A tune keeps its identity under a change of speed, within a band.** Familiar tunes are identified from about 0.8 to 6.0 notes a second, and not outside that band (Andrews, Dowling, Bartlett and Halpern 1998, after Warren et al. 1991).
3. **Octave equivalence:** the unit of a tune's frame is the pitch class. The probe-tone profiles were measured with octave-ambiguous Shepard tones (Krumhansl and Kessler 1982).
4. **Tonal melodies are stored as scale steps on a moving tonic, and are kept better than melodies without a tonic.** Dowling 1978's two components are contour and scale: the contour picks its pitches out of an internal scale whose "do" moves to the tonic of whatever key it is in. Tonal novel melodies are recognised after transposition better than atonal ones, at short and long delays (Dowling 1986; Dowling 1991; Dowling, Kwak and Andrews 1995).
5. **The tonic is inferred from the notes' distribution.** Listeners' sense of key follows how well the duration-weighted pitch classes heard so far fit the probe-tone profiles (Krumhansl and Kessler 1982: 24 profiles, values below). Dynamic models built this way matched listeners' concurrent probe-tone ratings (Toiviainen and Krumhansl 2003).
6. **The invariant code is not all that is kept.** Listeners also keep some absolute key and tempo of a familiar recording: a pop song is sung within about 2 semitones of the record (Levitin 1994; Halpern 1989; Schellenberg, Stalinski and Marks 2014). I1 concerns only the invariant part, the song's own share. This agrees with the arena's finding that much of lasting love belongs to the record and performer (TRIED §4).

**Constants:**
- **Krumhansl–Kessler profiles, from listeners.** Major: 6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88. Minor: 6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17. Read from music21's implementation, which takes them from Humdrum's `keycor`.
- **Two constants are stated, not read:**
  - The leaky memory's half-life of 6 s, for the secondary reading only. The decay constant of such models is critical and rarely discussed (Martorell, Toiviainen and Gómez 2012). The primary reading needs none.
  - The use of a profile, normalised, as the probability of a scale degree (step 7). This is a modelling choice, not listener data about probabilities.

## Steps
1. **What must be invariant.** By axioms 1 to 3, the code that carries a tune's identity is unchanged by the group G = (pitch-class shift by k) × (time scaled by a). (Definition from the axioms.)
2. **Invariance needs a frame, and the frame must come from the tune.** Axiom 4's code writes each note as its pitch class minus a tonic φ.
   - Such a code is G-invariant exactly when φ is **equivariant**: φ(x shifted by k) = φ(x) + k. (If φ moved by k' ≠ k, every scale step would change by k − k'.)
   - No reference outside the tune can supply φ: any fixed reference breaks invariance under shifts.
   - **So the tonic must be computed from the tune's own notes.** The tune carries its own frame or it has none.
3. **The listener's estimate is equivariant, and can be wrong or undecided.** By axiom 5 the estimate is the key whose profile best fits the histogram h of the notes so far.
   - Shifting every note by k rotates h by k, and the best key with it, so the estimate is equivariant, as step 2 requires.
   - Write M_i for the margin after note i: the declared key's fit minus the best rival's.
   - Where M_i > 0 the listener's frame is the tune's. Where M_i ≤ 0 it is another key, or none.
4. **What is lost while the frame is missing.** By axiom 4, a note heard while M ≤ 0 cannot be written as a scale step of the tune's key.
   - It is held in the frame-free code (contour, rough intervals), which is the weaker store for transposed recognition.
   - A note heard after the frame is lost again is written in a wrong frame, so a returning phrase's scale steps no longer match its first hearing.
5. **The bound (a floor).** For a tune to be kept in the scale code, every declared key region must **lock**: some note L has M_L > 0.
   - After the lock, the margin must not fall to zero or below, except where a change of key is declared.
   - **FLIPS = 0 outside declared turns, and L exists in every region.**
6. **The budget: a departure is affordable by where it falls, not by what it is.**
   - A note j whose pitch class fits a rival key better than the declared one lowers the margin by some ΔM_j. It costs the frame iff ΔM_j ≥ M_{j−1}.
   - Under the cumulative histogram, one note's weight is a shrinking share of h as the region goes on, so the same departure tends to cost less later (not in every case: its cost also depends on which rival it favours).
   - **So the same note is fatal before the margin has grown and harmless after.** The law forbids a departure by its position against the margin, not by its pitch.
7. **The order: frame first, figure after.** Let d_i = −log₂ q(pc_i) be note i's identity bits, with q the declared key's profile normalised to sum 1: what the note says beyond the frame, under step 7's stated choice.
   - What the listener keeps of a region's opening is Σ_{i≥L} d_i + ρ Σ_{i<L} d_i, with ρ < 1 (axiom 4; ρ's value is not needed).
   - Under the cumulative histogram, the margin after a prefix depends only on which notes it holds, not their order. So keeping the most means choosing which notes form the locking prefix, and putting the rest after it.
   - **Checked numerically, not proved** (`i1_frame.py exchange`): 200 made-up six-note diatonic openings in C major, equal lengths.
     - 131 can lock in some order; 69 cannot lock in any order.
     - In **131 of 131**, putting the most stable notes first reaches the least identity spent before the lock that any order reaches.
   - **The law:** the stable notes buy the frame first; the identity is spent after it. EARLY, the share of a region's identity bits spent before its lock, measures departure from that order.
8. **Tempo.** Under the cumulative histogram every reading is unchanged by scaling time (axiom 2 holds for the code).
   - Under a leaky memory with its half-life in seconds, invariance breaks. At a slower tempo the early notes fade before the lock, so the lock comes later in notes.
   - That agrees in direction with axiom 2's slow limit. **It is not derived in size, and it is not claimed.**

**Not carried through:** the time frame. By the same steps the beat and metre must be computed from the tune: tempo invariance makes the beat period equivariant under scaling, as step 2 does for pitch. A bound and budget for metre follow in form, but they need a metre-induction model with listener constants that I have not yet sourced. It is left as I1b, not claimed here.

## The quantity (exact enough to code; coded in `i1_frame.py`)
- **Input:** a tune is a list of (midi, duration) and the record's declared key regions (first note, tonic, mode).
- **Per note:** h_i is the duration-weighted pitch-class histogram of the region so far (primary: cumulative; secondary: leaky, half-life 6 s, onsets in seconds). r_k(i) is the Pearson correlation of h_i with key k's profile, over the 24 keys. M_i = r_F(i) − max over k ≠ F of r_k(i), with F the declared key.
- **Per region:**
  - L = the first note with M > 0 (None if none).
  - FLIPS = the notes after L with M ≤ 0.
  - EARLY = Σ_{i<L} d_i / Σ d_i.
- **By construction:** shifting the tune and its declared key together leaves every M unchanged. Scaling all durations leaves the cumulative M unchanged. Both are checked in `selftest` (6 of 6, made-up tunes).

## What it predicts, and why this law and no other
**1. A floor:** FLIPS = 0 outside declared turns, and a lock in every region.
- This follows from steps 2 to 5: invariance forces a self-made frame, and the scale code needs it held.

**2. A budget:** a departure's harm depends on the margin before it.
- This follows from step 6. It is what separates I1 from "out-of-key notes are bad", which the arena already failed (TRIED §4–5).

**3. An order:** stable notes before the lock, identity after it (low EARLY).
- This follows from step 7.

**It is a floor, plainly.** Sound songs should all pass it. The derivation gives no reason that a great song locks faster or flips less than a good one, and EARLY is graded without a claim that it ranks.

## What would show it false
1. **On our seven songs** (verification of a prediction written now, no song read yet): all seven should show FLIPS = 0 outside their declared turns, on the primary reading.
   - **Kill:** flips in 4 or more of 7. Then the floor, or axiom 5's model of the listener's key, is false as computed.
2. **B2 probes (built by test songs when judging research asks, with a prediction file first):**
   - **EARLY_DEPARTURE:** in each song's first region, the pitch of the second note is replaced by the declared tonic's tritone (same octave, rhythm and words kept). **Predicted:** L moves later, or the region never locks, on 7 of 7.
   - **LATE_DEPARTURE (the control the law says does not matter):** the same replacement on the note where the first region's margin is largest after its 16th note. **Predicted:** no new flip on 7 of 7.
   - **Kill:** L moves on fewer than 5 of 7, or the late control flips on more than 2 of 7. Then position does not matter, and the budget (step 6) is false.
   - A whole-song transposition with its declared key moved leaves every reading identical. That is a check of the code, not a test.
3. **P1, the writer's own choices:** where the two sides differ in FLIPS or in L at the named place, the kept side has fewer flips or the earlier lock, in more pairs than not.
   - **Kill:** wrong on most.
   - If no pair differs, P1 cannot read I1, and that is no pass.
