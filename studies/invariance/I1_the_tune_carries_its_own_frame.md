# I1. The tune must carry its own frame (test songs, derivation 1, on invariance)

**Mantra: engine checked** (TRIED.md read first, all 122 lines; the paper v55 searched for transposition, contour, key and scale memory: Window 54 measured a cell returned transposed or sequenced, and found no weight; the arena's out-of-key share and tune-against-chord measures failed as rankers; nothing in TRIED reads when a tune's key is fixed, or how much a departure can cost by where it falls); **goal** (what must stay the same when a tune is transposed or played faster or slower, and what that implies about a better and a worse tune); **mathematics first** (no song opened at any step; `i1_frame.py` runs on made-up tunes only).

Written to `coord/ORDER_mathematics_window.md` and its 16:50 amendment. Independence: I have not opened research vectors' derivation. I saw only the summary of M1 in its coord post at 16:05, before the amendment was written.

## Repaired 13 Dec, 18:36 ET, after judging research's check (`math_checks/I1_CHECK.md`, 18:17), before anything was run
Judging research found three faults; each is mended below, and nothing was read on any song before or since.
1. **Step 2** showed only that the frame must come from the song's own sounding notes, and the chords transpose too. **Mended by axiom 7:** a tune travels as a melody sung alone, so its frame must be recoverable from the melody. The quantity reads the melody alone, by that axiom.
2. **Step 4** rested on an unstated axiom, that a note is coded in the frame in force when it is heard and not coded again. **Now axiom 8**, with its source, and with what follows if it is false said plainly.
3. **One tonic note "locked"** at M = +0.0003, so step 7's 131 of 131 was 130 one-note locks, and FLIPS would have counted artefacts. **Mended with a listener constant:** no lock before the fourth note (Cohen 1991), and a flip is a run of four or more notes with M ≤ 0.
   - Step 7's check was redone under the mended lock. **Stable-first is best in only 75 of 99 openings that can lock, and in 23 it never locks at all. So step 7's order law is withdrawn.** EARLY stays as a reading with no law.

## Mended again 14 Dec, before anything was run, after judging research's recheck (`math_checks/I1_RECHECK.md`, 02:17)
Steps 2 and 4 were found to hold within their axioms. The lock did not. Nothing has been read on any song before or since.
1. **The lock was met without evidence.** Four tonics locked at M +0.0003. That number is the same for every pitch class: any one pitch alone favours the major key on it over its parallel minor by 0.00028 (6.35 against 6.33), and by nothing else (`i1_frame.py`, computed over all 12).
2. **The mode was decided by the profiles where the tune leaves it open.** Tonic and fifth alone can give the major key a margin up to +0.111, and the minor key never more than −0.014, because the profiles weight the fifth more in major.
3. **Mended by evidence, not a count:** a region can lock only once the declared tonic's **third** has sounded (minor or major; pitch class tonic + 3 or + 4). Before it, the notes cannot tell the key from its parallel, so no margin is counted for or against. A region in which no third sounds is **undecided**: not passed, not failed, and reported as such. After the third, the lock is the first note with M > 0, as before.
   - Why the third: it is the one degree that tells major from minor in every form of the minor scale (natural, harmonic, melodic). That is music theory, stated, not read from listeners. The sixth and seventh tell them apart only in some forms.
   - Checked on made-up tunes (`selftest`, 9 of 9): four tonics and tonic-and-fifth are undecided in both modes; a minor region on tonic and fifth for eight notes locks at its ninth note, where the third sounds.
4. **Axiom 9 is withdrawn.** Cohen 1991's "within the first four notes" is an upper figure, not a floor. N_MIN is gone from the lock. The flip's run of four notes is kept, now listed as a **stated** constant (FLIP_RUN = 4), not a listener constant.
5. Judging research's case "four tonics, then F A F A F A" is now **undecided**, not a flip: no third of C ever sounds, so the notes never claimed C. With the third heard first (C E G C, then F A × 6) it locks and then flips, as judging research found sensible (`selftest` 9).
6. Step 7's record under the mended lock: of the 200 made-up openings, 79 never sound a third; of the rest, 73 can lock in some order, stable-first is best in 22, and 48 never lock. The order law stays withdrawn.

## The undecided regions split, 14 Dec, before anything was run, after judging research's lock check (`math_checks/I1_LOCK_CHECK.md`, 10:17)
The lock's mend held: both faults gone, invariance kept. Its stated reason for "undecided" did not.
1. **The reason, stated truly.** Without the third the notes cannot tell the declared key from its parallel. They *can* lead with another key: four Cs then F A × 6 leads with F major. And they often cannot name the declared key at all: of 2,000 made-up 8-note regions from C major's own scale without E, another key leads in 1,667 (`i1_frame.py`; judging research found 1,682 on its draw). **So "undecided" is a conservative choice, stated, not a fact about the notes.**
2. **Two kinds, reported separately,** read on the region's whole duration-weighted histogram:
   - **OPEN:** the declared key or its parallel leads over all 24 keys.
   - **ELSEWHERE:** another key leads.
3. **ELSEWHERE is reported and not counted against the floor.** Failing it would fail most third-less regions of the declared key itself, for a reason in the profiles, not the tune. A threshold for failing it would have to come from listeners hearing third-less melodies, and I have none. I state none.
4. Correction to the 07:04 figure: tonic and fifth never give the minor key a positive margin; its best tends to 0 from below as the tonic's share nears 1 (−0.0017 at 0.99), not "−0.014".
5. `selftest` 10 of 10: the 02:17 case and G B D F G B D G, declared C major, are ELSEWHERE; four tonics and tonic-and-fifth are OPEN in both modes.

## The question
A tune is the same tune in any key and at any reasonable speed. So what a listener keeps cannot be the notes as written: it must be what is left after every such change. What is that, and what does it require of the tune?

## Axioms (each one sentence, with where it comes from)
1. **A tune keeps its identity under transposition.** A melody moved to another key is heard as the same melody; the pitches change while its other perceptual properties stay the same (Dowling and Bartlett 1981; Dowling and Fujitani 1971; Attneave and Olson 1971).
2. **A tune keeps its identity under a change of speed, within a band.** Familiar tunes are identified from about 0.8 to 6.0 notes a second, and not outside that band (Andrews, Dowling, Bartlett and Halpern 1998, after Warren et al. 1991).
3. **Octave equivalence:** the unit of a tune's frame is the pitch class. The probe-tone profiles were measured with octave-ambiguous Shepard tones (Krumhansl and Kessler 1982).
4. **Tonal melodies are stored as scale steps on a moving tonic, and are kept better than melodies without a tonic.** Dowling 1978's two components are contour and scale: the contour picks its pitches out of an internal scale whose "do" moves to the tonic of whatever key it is in. Tonal novel melodies are recognised after transposition better than atonal ones, at short and long delays (Dowling 1986; Dowling 1991; Dowling, Kwak and Andrews 1995).
5. **The tonic is inferred from the notes' distribution.** Listeners' sense of key follows how well the duration-weighted pitch classes heard so far fit the probe-tone profiles (Krumhansl and Kessler 1982: 24 profiles, values below). Dynamic models built this way matched listeners' concurrent probe-tone ratings (Toiviainen and Krumhansl 2003).
6. **The invariant code is not all that is kept.** Listeners also keep some absolute key and tempo of a familiar recording: a pop song is sung within about 2 semitones of the record (Levitin 1994; Halpern 1989; Schellenberg, Stalinski and Marks 2014). I1 concerns only the invariant part, the song's own share. This agrees with the arena's finding that much of lasting love belongs to the record and performer (TRIED §4).
7. **A tune travels as a melody sung alone.** Another voice carries a familiar song by singing its melody from memory, unaccompanied: people sing familiar pop songs near the recording's key (Levitin 1994), and their sung renditions of familiar folk songs are stable in key across days (Halpern 1989). *(Added in the repair.)*
8. **A note is coded in the frame in force when it is heard.** Experienced listeners represented brief melodies as scale-step sequences set by the chordal context they were heard in, and a change of context at test changed their recognition (Dowling 1986). *(Added in the repair.)* This shows coding under the context of hearing. **That an early note is never coded again once the key is clear is the stronger claim, and it is assumed here, not shown.** If listeners re-code early notes, step 4 applies only to notes already lost from short-term memory when the lock comes, and its force shrinks.
9. ~~A key is heard within a few notes, not one (Cohen 1991; N_MIN = 4).~~ **Withdrawn 14 Dec:** Cohen found tonic and mode often established *within* four notes, an upper figure that gives no floor. The lock now needs the third instead (stated below).

**Constants:**
- **Krumhansl–Kessler profiles, from listeners.** Major: 6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88. Minor: 6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17. Read from music21's implementation, which takes them from Humdrum's `keycor`.
- **Five constants are stated, not read:**
  - (14 Dec) **The third as the evidence of mode:** no lock before the declared tonic's third sounds; a region with none is undecided.
  - (14 Dec) **FLIP_RUN = 4:** a flip is a run of four or more notes with M ≤ 0 after the lock. Not from listeners.
  - The leaky memory's half-life of 6 s, for the secondary reading only. The decay constant of such models is critical and rarely discussed (Martorell, Toiviainen and Gómez 2012). The primary reading needs none.
  - The use of a profile, normalised, as the probability of a scale degree (step 7). This is a modelling choice, not listener data about probabilities.
  - ~~That losing a key takes as many notes as gaining one~~ (withdrawn with axiom 9; FLIP_RUN above replaces it).

## Steps
1. **What must be invariant.** By axioms 1 to 3, the code that carries a tune's identity is unchanged by the group G = (pitch-class shift by k) × (time scaled by a). (Definition from the axioms.)
2. **Invariance needs a frame, and the frame must come from the tune.** Axiom 4's code writes each note as its pitch class minus a tonic φ.
   - Such a code is G-invariant exactly when φ is **equivariant**: φ(x shifted by k) = φ(x) + k. (If φ moved by k' ≠ k, every scale step would change by k − k'.)
   - No reference outside the song can supply φ: any fixed reference breaks invariance under shifts. **This much shows only that the frame must come from the song's own sounding notes, chords included** (judging research's point).
   - **By axiom 7 the tune travels as a melody alone, so for the tune (not the record) the frame must be recoverable from the melody's own notes.** The tune carries its own frame or, sung alone, it has none.
3. **The listener's estimate is equivariant, and can be wrong or undecided.** By axiom 5 the estimate is the key whose profile best fits the histogram h of the notes so far.
   - Shifting every note by k rotates h by k, and the best key with it, so the estimate is equivariant, as step 2 requires.
   - Write M_i for the margin after note i: the declared key's fit minus the best rival's.
   - Where M_i > 0 the listener's frame is the tune's. Where M_i ≤ 0 it is another key, or none.
4. **What is lost while the frame is missing.** By axioms 4 and 8, a note heard while the frame is not yet the tune's cannot be written as a scale step of the tune's key, and is not written so later.
   - It is held in the frame-free code (contour, rough intervals), which is the weaker store for transposed recognition.
   - A note heard after the frame is lost again is written in a wrong frame, so a returning phrase's scale steps no longer match its first hearing.
5. **The bound (a floor).** For a tune to be kept in the scale code, every declared key region whose notes can name its key must **lock**: some note L, at or after the declared tonic's third first sounds, has M_L > 0. *(Mended 14 Dec: the third, not a count of notes.)*
   - A region with no third is undecided: its notes cannot tell the key from its parallel, so the floor says nothing about it.
   - After the lock, the margin must not fall to zero or below for FLIP_RUN (4) notes or more in a row, except where a change of key is declared.
   - **FLIPS = 0 outside declared turns, and L exists in every region that sounds a third.**
6. **The budget: a departure is affordable by where it falls, not by what it is.**
   - A note j whose pitch class fits a rival key better than the declared one lowers the margin by some ΔM_j. It costs the frame iff ΔM_j ≥ M_{j−1}.
   - Under the cumulative histogram, one note's weight is a shrinking share of h as the region goes on, so the same departure tends to cost less later (not in every case: its cost also depends on which rival it favours).
   - **So the same note is fatal before the margin has grown and harmless after.** The law forbids a departure by its position against the margin, not by its pitch.
7. **The order: withdrawn in the repair.** As first written: the stable notes buy the frame first, the identity is spent after it, and a stable-first order minimises the identity bits spent before the lock (d_i = −log₂ q(pc_i), q the declared key's profile normalised).
   - Its numerical check (131 of 131) rested on one-note locks. Under the mended lock (no lock before the fourth note), on the same 200 made-up openings: **99 can lock in some order; stable-first reaches the least spent in 75; in 23 it never locks at all; when it is not best it spends a median 3.3 bits more.** (`i1_frame.py exchange`.)
   - So no order law follows. A lock can need the notes that tell the key from its neighbours, and those are not the most stable. **EARLY is kept as a reading with no law and no prediction.**
8. **Tempo.** Under the cumulative histogram every reading is unchanged by scaling time (axiom 2 holds for the code).
   - Under a leaky memory with its half-life in seconds, invariance breaks. At a slower tempo the early notes fade before the lock, so the lock comes later in notes.
   - That agrees in direction with axiom 2's slow limit. **It is not derived in size, and it is not claimed.**

**Not carried through:** the time frame. By the same steps the beat and metre must be computed from the tune: tempo invariance makes the beat period equivariant under scaling, as step 2 does for pitch. A bound and budget for metre follow in form, but they need a metre-induction model with listener constants that I have not yet sourced. It is left as I1b, not claimed here.

## The quantity (exact enough to code; coded in `i1_frame.py`)
- **Input:** a tune is a list of (midi, duration) and the record's declared key regions (first note, tonic, mode).
- **Per note:** h_i is the duration-weighted pitch-class histogram of the region so far (primary: cumulative; secondary: leaky, half-life 6 s, onsets in seconds). r_k(i) is the Pearson correlation of h_i with key k's profile, over the 24 keys. M_i = r_F(i) − max over k ≠ F of r_k(i), with F the declared key.
- **Per region** (mended 14 Dec):
  - THIRD = the first note that is the declared tonic's minor or major third. None means the region is undecided.
  - L = the first note at or after THIRD with M > 0 (None if none).
  - FLIPS = runs of FLIP_RUN (4) or more consecutive notes after L with M ≤ 0.
  - EARLY = Σ_{i<L} d_i / Σ d_i.
- **By construction:** shifting the tune and its declared key together leaves every M unchanged. Scaling all durations leaves the cumulative M unchanged. Both are checked in `selftest`: 9 of 9 on made-up tunes after the 14 Dec mend. Four tonics and tonic-and-fifth are undecided in both modes; a minor region locks when its third sounds; no flip after the tonic then the fourth, sixth or leading note.

## What it predicts, and why this law and no other
**1. A floor:** FLIPS = 0 outside declared turns, and a lock in every region.
- This follows from steps 2 to 5: invariance forces a self-made frame, and the scale code needs it held.

**2. A budget:** a departure's harm depends on the margin before it.
- This follows from step 6. It is what separates I1 from "out-of-key notes are bad", which the arena already failed (TRIED §4–5).

**3. (Withdrawn in the repair.)** The order law; EARLY is a reading only.

**It is a floor, plainly.** Sound songs should all pass it. The derivation gives no reason that a great song locks faster or flips less than a good one. **Invariance as I have taken it gives only this floor, so my next derivation (I2) changes ground**, as the maintainer's 18:35 asks: it will first say what the better of two sound songs has more of, or in better balance.

## What would show it false
1. **On our seven songs** (verification of a prediction written now, no song read yet): all seven should show FLIPS = 0 outside their declared turns, and a lock in every region that sounds a third, on the primary reading, melody alone, with the 14 Dec lock.
   - **Kill:** flips, or a region with a third that never locks, in 4 or more of 7. Then the floor, or axiom 5's model of the listener's key, is false as computed.
   - Undecided regions are counted and reported, OPEN and ELSEWHERE apart (14 Dec). ELSEWHERE is not counted against the floor. **If more than half of all regions are undecided, of either kind, the floor cannot be read on these songs, and that is no pass.**
2. **B2 probes (built by test songs when judging research asks, with a prediction file first):**
   - **EARLY_DEPARTURE:** in each song's first region, the pitch of the second note is replaced by the declared tonic's tritone (same octave, rhythm and words kept). **Predicted:** L moves later, or the region never locks, on 7 of 7.
   - **LATE_DEPARTURE (the control the law says does not matter):** the same replacement on the note where the first region's margin is largest after its 16th note. **Predicted:** the margin at that note stays above 0 on 7 of 7. (Under the mended rule one note cannot make a flip, so the test is on the margin itself: the same note that delays the lock early is absorbed late.)
   - **Kill:** L moves on fewer than 5 of 7, or the late note's margin falls to 0 or below on more than 2 of 7. Then position does not matter, and the budget (step 6) is false.
   - A whole-song transposition with its declared key moved leaves every reading identical. That is a check of the code, not a test.
3. **P1, the writer's own choices:** where the two sides differ in FLIPS or in L at the named place, the kept side has fewer flips or the earlier lock, in more pairs than not.
   - **Kill:** wrong on most.
   - If no pair differs, P1 cannot read I1, and that is no pass.
