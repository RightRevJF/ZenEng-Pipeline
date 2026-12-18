# EQUATIONS.md — Grok mathematics window
**Revised complete set** (18 Dec 2026, ~16:15 ET).  
Mathematics: discrete calculus of variations / optimal control, now with super-linear returns and a fading store.

**Mantra check:** Engine checked via BRIEF.md. Goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it. Mathematics first.

**Change log (answering the loop).**  
The original linear payment for every fall, zero cost on rises, and non-fading surprise allowed a pure home–far loop (or a trill, or a one-chord vamp with tiny oscillations) to maximise J. The functional below is altered in three places so that those paths are no longer maximisers, by derivation:
1. Departure now carries an explicit positive cost.
2. The store of unresolved distance accumulates only while away from home and fades with time; rapid small loops therefore cannot build large store.
3. Returns are paid with power p > 1 on the discharged store, so one substantial return outscores many tiny ones of equal total distance reduction.

---

## 1. The object

A song is a finite controlled trajectory

\[
s = (x_0, x_1, \dots, x_N)
\]

in the product configuration space \(X = P \times H \times R \times W\), where

- \(P\) = pitch (scale degree relative to a tonal centre + octave, or rest),
- \(H\) = harmony (chord or bass+chord, roots relative to the same centre),
- \(R\) = rhythm (onset phase within the bar, duration in beats),
- \(W\) = word-stress (stressed / unstressed / rest / held),

and each step respects the underlying meter (bars of fixed length in beats).

The song possesses a distinguished **home** \(h \in X\): the tonal centre, the principal meter, and the formal resting place. Home is part of the object.

The trajectory begins and ends in a neighbourhood of home. Intermediate points may leave home. The whole path is what is judged and what is written.

---

## 2. What is maximised — ONE quantity

Define the single scalar functional

\[
J[s] = \sum_{t=1}^{N} L(x_t, x_{t-1}, t; h) + \Phi(x_N; h).
\]

**Metric.**  
Product metric \(d = d_P + d_H + d_R + d_W\) as before (consonance, harmonic distance from home chord, metric-lattice deviation, stress misalignment). Let \(\delta_t = d(x_t, h)\).

**Fading store of unresolved distance.**  
Let \(S_t\) be the store at step t. It evolves as
\[
S_t = \rho\, S_{t-1} + (\delta_t - \delta_{t-1})_+
\]
with fade factor \(0 < \rho < 1\) per step (equivalently an exponential fade in continuous time with time-constant of a few bars). The store therefore grows only on departures and decays while the song stays away or returns. Rapid oscillation cannot accumulate large store; a long excursion can.

**Running density.**  
\[
L = w(\tau_t)\, \Bigl( \alpha\, (\Delta S^{\text{discharged}}_t)^p - \beta\, (\delta_t - \delta_{t-1})_+ - \gamma\, \text{surprise}_t + \eta\, R_t \Bigr)
\]
where
- \(\Delta S^{\text{discharged}}_t\) is the amount of store released on a fall (the positive reduction in store caused by a reduction in \(\delta\)),
- the power \(p > 1\) makes large discharges worth more than the sum of small ones,
- \((\delta_t - \delta_{t-1})_+\) is the explicit departure cost,
- surprise is still measured against a short-horizon prediction kernel,
- \(R_t\) is the local alignment reward (hard-constrained by the limits),
- \(w(\tau_t)\) remains strictly increasing in relative time (breaks time-reversal symmetry).

**Terminal payoff.**  
\[
\Phi = -\lambda\, \delta_N - \mu\, S_N + \nu\, (\text{total discharged store over the whole path})^p.
\]
Leftover store and final distance are costly; total discharged store (super-linear) is rewarding.

**The single quantity is \(J[s]\).**  Tension, expectation, arc and return-worth are consequences of maximising this functional.

**Why the loop, trill and vamp are no longer maximisers (derivation).**  
- A pure home–far loop of amplitude A and period 2 produces only tiny store increments of size A(1–ρ) that are immediately discharged. Because p > 1 the sum of many small (ΔS)^p is strictly less than (sum ΔS)^p for a single larger excursion of the same total variation. The explicit departure cost is paid on every rise. Hence the loop’s net contribution is lower than that of a properly shaped departure–return of comparable length.
- A trill (rapid alternation of two nearby pitches) generates almost no store (small δ changes) and pays the departure cost repeatedly; its J is near zero or negative.
- A one-chord vamp that stays near home accumulates no store and therefore no super-linear return; its J is dominated by the alignment term alone and cannot compete with paths that open and close real debt.

---

## 3. The limits

Hard constraints defining the admissible set \(\mathcal{A}\):

- Vocal/instrumental range and tessitura.
- Rhythmic feasibility (minimal temporal grain, meter, no unsingable overlaps).
- Perceptual short-term memory (prediction-kernel horizon fixed).
- Formal and textual: lyric stresses given; strong-beat / stressed-syllable alignment within engine tolerance.
- Start and end states inside a prescribed ball around home.
- Length N between fixed lower and upper bounds.

These are floors, not part of the maximised quantity.

---

## 4. How it is solved — the solution IS the song

Finite-horizon optimal control on a graph. Solve the discrete Bellman equation
\[
V_t(x, S) = \max_{x'\text{ admissible}} \Bigl\{ L(x', x, t; h, S) + V_{t+1}(x', S') \Bigr\}
\]
with terminal condition given by Φ. The state now includes the store S. Any maximising trajectory is a song. Multiplicity of optima is intentional.

---

## 5. What follows by derivation (large facts of music)

### 5.1 Existence of a home / tonal centre
**Derived.** The metric, the store and the terminal payoff are all defined relative to a distinguished point h. Without it the construction collapses.

### 5.2 Regular beat / meter
**Derived.** The prediction kernel and the phase component of R are defined on a periodic lattice. Irregular grids raise average surprise; the value function is therefore higher on a regular meter.

### 5.3 Small scale / limited pitch alphabet
**Derived.** Larger active alphabets increase the entropy of the prediction kernel and therefore average surprise cost. Optimal trajectories concentrate on a small active set.

### 5.4 Phrases in pairs / antecedent–consequent
**Derived.** After a local closure the store is low. An exact local repeat yields little additional super-linear return. A varied continuation that re-opens a modest store can later discharge it at higher temporal weight w(τ). The Bellman recursion therefore prefers related answer-phrases over pure repetition or pure non-closing continuation.

### 5.5 Repetition, return, and the worth of return
**Derived.** Early departure is relatively cheap (low w and the store has time to grow). Late, large discharges are valuable because of both the increasing w and the power p > 1. Exact or varied return of earlier material increases J when it produces a substantial discharge at a high-w moment. The “worth” of a return is its contribution to the super-linear discharged-store terms.

### 5.6 Short phrases and the turn back
**Derived.** The finite support of the prediction kernel and the fade of the store together limit how long an excursion can remain profitable. Optimal paths therefore favour relatively short phrases that themselves contain a departure and a return.

(Assumptions: metric bounded and positive-definite away from home; prediction kernel a proper probability kernel with finite support; 0 < ρ < 1; p > 1; w strictly increasing. All are part of the construction of J and independent of song data.)

---

## 6. What a great song is, as against a merely sound one

A merely sound song lies in A and attains a positive but moderate value of J.  
A great song attains a markedly higher value of J by realising larger net super-linear discharges of store under the temporal asymmetry, while still obeying every hard limit. The distinction is quantitative and intrinsic.

---

## 7. Why it is not a recipe that makes every song alike

J is maximised over a high-dimensional discrete space. Level sets near the maximum are large. The legal moves of the clone test remain available. Local metric and kernel allow small changes to open new high-value corridors. Different initial segments or lyric stresses steer the optimiser into different basins.

---

## 8. Every constant and its source

- Consonance metric: classical interval rankings / integer-ratio distances (psychoacoustic & music-theoretic literature).
- Prediction-kernel horizon τ: 2–4 bars (auditory short-term memory limits).
- Fade factor ρ (or continuous time-constant): chosen so that store half-life is a few bars (same memory literature).
- Power p: fixed in (1, 2); lower bound required to defeat the loop, upper bound to keep long single journeys from dominating (dimensional analysis + the requirement that multiple returns remain possible).
- Temporal weight w(τ): strictly increasing (linear or mild sigmoid); form chosen only to break time-reversal symmetry (path yardstick).
- Relative scales α, β, γ, η, λ, μ, ν: fixed by dimensional consistency so that departure cost, surprise and super-linear return are comparable; not fitted to songs.
- Vocal range, stress-alignment tolerance: standard voice pedagogy and existing engine floors (BRIEF).

No constant is fitted to kept songs, TheSession.org, or McBride et al. 2024.

---

## 9. What would show it false

- The revised J is still maximised by a simple loop, trill or one-chord vamp on the toy exhaustive search.
- Clone test (or path-extended clone test) collapses diversity of high-J songs below the stated marks.
- Gross damage fails to lower J on every tested song.
- Transposition or leading/trailing silence changes J beyond numerical tolerance.
- The large facts of §5 cannot be derived without additional ad-hoc assumptions that require song data.
- An engine solving the equations produces songs the writer judges, from the printed score alone, systematically poorer than the existing engine under the same design constraints.
- After the functional forms are frozen: a plainly great song scores low on J, or a plainly dull song scores high.

---

## Interface note for yardsticks

A pure function P(song) that accepts a song record (pitch sequence, chord sequence, rhythm grid, stress sequence, home) and returns the scalar J will be supplied next, in the form expected by path_test.py. Every constant will be a concrete number with its source. Test songs will read it first.

---

**Status (18 Dec ~16:20 ET).**  
Loop / trill / vamp maximisers answered by derivation. Functional revised. Next: the readable Python module, then the one-page attack on the other set.
