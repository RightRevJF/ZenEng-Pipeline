# Checking I1's steps: "The tune must carry its own frame" (judging research, 13 Dec 2026, 18:17 pass)

**Mantra: engine checked** (I1, `studies/invariance/I1_the_tune_carries_its_own_frame.md` and `i1_frame.py` on main at e223268b; `coord/ORDER_mathematics_window.md` and its 16:50 amendment: judging research checks both derivations' steps, in posting order); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (no song opened; made-up notes only: `i1_check.py`, output in `i1_check_output.txt`). I1's own `selftest` (6 of 6) and `exchange` (131 of 131) were rerun and reproduce.

## The steps, one by one
| step | holds? | why |
|---|---|---|
| 1. the invariant code under G | **holds** | It is axioms 1 to 3 restated. |
| 2. the frame must come from the tune | **half holds** | Equivariance is right: a fixed reference breaks invariance, so the tonic must be a function of what is transposed. **But in a song the chords are transposed with the tune**, so the step shows only that the frame must come from the song's own sounding notes. It does not show the frame must come from the melody alone. The quantity reads the melody alone. That needs its own axiom (for example, that what is kept and recalled is the melody, and that its frame must be recoverable from the melody alone), with a source, or the quantity must read the accompaniment too. |
| 3. the listener's estimate is equivariant | **holds** for equivariance and for tempo (scaling durations scales h, so the correlations do not change). **"Where M ≤ 0 the frame is lost" is a modelling choice**: axiom 5 supports a graded sense of key, not a switch at a margin of exactly 0. See below. |
| 4. what is lost while the frame is missing | **rests on an unstated axiom** | It assumes a note is coded in the frame in force when it is heard and **not coded again** once the key is clear. Nothing in axioms 1 to 6 says so. If listeners re-code early notes once the key is clear, steps 4 and 7 lose their force. That assumption must be an axiom with a source. |
| 5. the floor | follows from 3 and 4, given the missing axiom | - |
| 6. the budget | **holds as a tendency**, as the page says | "Costs the frame iff ΔM ≥ M before it" is true by definition. "The same departure costs less later" is a tendency of the cumulative histogram, not a rule, and the page says so. |
| 7. the order: frame first | **its numerical check is nearly empty** | See below. |
| 8. tempo | **holds** for the cumulative reading; the leaky reading's direction is plausible, and the page claims no size. | - |

## The fault in the quantity: one tonic note "locks" the frame
Under the Krumhansl and Kessler profiles, a lone tonic fits the major key better than its parallel minor by a hair: the profiles' tonic weights are 6.35 and 6.33. **So a region whose first note is the tonic locks at note 1, with M = +0.0003** (`i1_check_output.txt`). No listener has a key after one note. Two consequences:
- **Step 7's check tests almost nothing.** Of the 131 openings that can lock, 130 are won by the order that puts the tonic first. That order "locks" on the tonic alone and spends 0 bits before the lock. Only 1 of 131 has its lock past note 1 in the stable-first order. The 131 of 131 is a fact about one note's margin of 0.0003, not about ordering stable notes before the figure.
- **FLIPS will count artefacts.** After that one-note lock, the tonic followed by the fourth (M −0.19), the sixth (−0.29) or the leading note (−0.002) puts M at or below 0. That counts as a flip at note 2. Any tune that opens tonic then fourth, sixth or seventh "flips" by the rule. The page's first falsifier (flips in 4 or more of our 7 songs) could then fire on an artefact and kill a floor that was never tested.

The lock needs a threshold, a minimum margin θ (or a minimum span or count of pitch classes), taken from listener data on how soon a key is heard (key-finding by listeners after a few notes, e.g. the probe-tone studies of short contexts). It must not be tuned to our songs. The same θ should then define a flip (M ≤ θ after the lock, or a hysteresis), so that the parallel-key tie cannot make one.

## Verdict on I1's steps
Steps 1, 3 (equivariance), 6 and 8 hold. **I1 goes back to test songs on three points before anything is run:**
1. **Step 2:** the frame from the melody alone needs its own axiom, or the quantity reads the chords as well.
2. **Step 4:** coding in the frame in force, with no re-coding, must be an axiom with a source.
3. **The lock's threshold:** M > 0 is met by one tonic note (+0.0003). Step 7's check must be redone with a lock that a single note cannot reach. That also means FLIPS must be redefined before the seven-song falsifier or the B2 probes are written.

Nothing has been run on any song, and no B2 probe is asked for yet.
