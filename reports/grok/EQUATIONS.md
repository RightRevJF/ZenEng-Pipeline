# EQUATIONS.md — Grok mathematics window
**First complete set** (18 Dec 2026, morning ET).  
Mathematics: discrete calculus of variations / optimal control.

**Mantra check:** Engine checked via BRIEF.md (arc, summit, stress-on-beat, line-end holds, returns already held as design, not derived law). Goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it. Mathematics first: principle and functional written before any concrete song is examined.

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

The song possesses a distinguished **home** \(h \in X\): the tonal centre, the principal meter, and the formal resting place. Home is part of the object; it is not derived later.

The trajectory begins and ends in a neighbourhood of home. Intermediate points may leave home. The whole path is what is judged and what is written.

(This object already includes every stream named in the order: tune, harmony, bass, rhythm, and the stresses of the words.)

---

## 2. What is maximised — ONE quantity

Define the single scalar functional

\[
J[s] = \sum_{t=1}^{N} L(x_t, x_{t-1}, t; h) + \Phi(x_N; h).
\]

**Metric on the configuration space.**  
Equip \(X\) with a product metric \(d = d_P + d_H + d_R + d_W\) in which:
- \(d_P\) is a consonance distance on scale degrees (smaller for intervals that are more consonant relative to the current centre),
- \(d_H\) measures harmonic distance of the current chord from the home chord (and from the local tonal implication),
- \(d_R\) penalises departure from the metric lattice (phase error and duration irregularity),
- \(d_W\) is zero when stress aligns with strong beat and positive otherwise.

Let \(\delta_t = d(x_t, h)\) be the distance of the current state from home.

**Prediction kernel.**  
A short-horizon kernel \(K\) of length \(\tau\) bars (fixed, see §8) produces, from the recent history, an expected next state \(\hat{x}_t\). The instantaneous surprise is
\[
S_t = d(x_t, \hat{x}_t).
\]

**Running density.**  
\[
L(x_t, x_{t-1}, t; h) = w(\tau_t)\, \Bigl( \alpha\, (\delta_{t-1} - \delta_t)_+ - \beta\, S_t + \gamma\, R_t \Bigr)
\]
where
- \((\delta_{t-1} - \delta_t)_+\) is the positive part (resolution payoff when distance to home falls),
- \(S_t\) is the surprise cost,
- \(R_t\) is a small local rhythmic/stress alignment reward (already constrained hard by the limits),
- \(w(\tau_t)\) with \(\tau_t = t/N\) is a strictly increasing function of relative time (explicitly asymmetric under time reversal),
- \(\alpha, \beta, \gamma > 0\) are fixed relative scales, not free weights tuned to songs (see §8).

**Terminal payoff.**  
\[
\Phi(x_N; h) = -\lambda\, \delta_N + \mu\, D_{\text{discharged}}
\]
where \(D_{\text{discharged}}\) is the total positive resolution accumulated along the path (the “debt paid”). Final distance to home is therefore costly; total discharged debt is rewarding.

**The single quantity is \(J[s]\).**  All notions of tension, expectation, arc and return-worth are consequences of maximising this functional, not separate hand-weighted terms.

---

## 3. The limits

Hard constraints defining the admissible set \(\mathcal{A}\):

- Vocal/instrumental range and tessitura (fixed interval relative to a comfortable centre).
- Rhythmic feasibility (minimal temporal grain, meter, no unsingable overlaps).
- Perceptual short-term memory (prediction kernel horizon fixed; paths requiring arbitrary long-range memory without intermediate reinforcement are excluded or heavily penalised inside \(L\)).
- Formal and textual: lyric stresses given; strong-beat / stressed-syllable alignment within the existing engine tolerance (stress-on-beat and line-end holds become hard limits).
- Start and end states lie inside a prescribed ball around home.
- Length \(N\) between fixed lower and upper bounds consistent with holdable song forms.

These are floors, not part of the maximised quantity.

---

## 4. How it is solved — the solution IS the song

The configuration space is discrete and finite. The problem is therefore a finite-horizon optimal-control problem on a graph.

**Constructive solution:**

1. Fix home \(h\), meter, length bounds and the lyric stress sequence.
2. Build the directed graph of admissible states and legal single-step moves (the same moves used later by the clone-test yardstick).
3. Solve the discrete Bellman equation by dynamic programming (or by beam search / A* with admissible heuristic):
   \[
   V_t(x) = \max_{x'\text{ admissible}} \Bigl\{ L(x', x, t; h) + V_{t+1}(x') \Bigr\}, \qquad V_N = \Phi.
   \]
4. Any maximising trajectory \(s^*\) is a song. Multiplicity of optima is intentional.

The equations themselves generate the notes; no post-hoc ranking of finished songs is required for writing.

---

## 5. What follows by derivation (large facts of music)

All claims below are derived from the form of \(J\) and the Bellman equation. Assumptions are marked; nothing is asserted without a derivation path.

### 5.1 Existence of a home / tonal centre
**Derived.**  The metric \(d\) and the terminal payoff \(\Phi\) are defined relative to a distinguished point \(h\). If no such point exists, every distance-to-home term vanishes, \(J\) collapses to a pure surprise functional, and the terminal condition becomes vacuous. The existence of home is therefore required by the very definition of the quantity being maximised. (Assumption: the configuration space admits at least one distinguished point that can serve as centre; this is part of the object, not an empirical claim about songs.)

### 5.2 Regular beat / meter
**Derived.**  The phase component of \(R\) and the prediction kernel \(K\) are defined on a periodic lattice. On an irregular grid the kernel’s predictions become less accurate, raising average surprise \(S_t\) for any given path. Because surprise enters \(L\) with a negative sign, the value function is strictly higher when expectancy can be formed on a regular meter. Hence optimal trajectories prefer (and the equations select for) a regular beat.

### 5.3 Small scale / limited pitch alphabet
**Derived.**  The entropy of the prediction kernel grows with the size of the active pitch set. Larger alphabets increase average surprise cost for the same amount of resolution payoff. Unless compensated by correspondingly larger resolution terms (which the metric bounds prevent), the net contribution to \(J\) falls. Optimal trajectories therefore concentrate on a small active set relative to the full chromatic possibilities. (Assumption: the consonance metric is such that resolution payoff saturates; this is true of any bounded metric.)

### 5.4 Phrases in pairs / antecedent–consequent
**Derived.**  Consider a local segment that has just reduced distance-to-home (a local closure). The prediction kernel now assigns high probability to continuation near that closed state. An exact local repeat therefore yields only small additional resolution payoff while still incurring whatever residual surprise remains. A varied but related continuation, by contrast, generates a controlled increase in surprise (or a modest re-opening of distance-to-home) that can be discharged later. Because the temporal weight \(w(\tau)\) is strictly increasing, the later discharge is more valuable than an immediate exact repeat. The Bellman recursion therefore prefers, after local closure, a related answer-phrase over pure repetition or pure non-closing continuation. This is the origin of antecedent–consequent / call–response pairing as an optimal strategy under the functional.

### 5.5 Repetition, return, and the worth of return
**Derived.**  Early departure from home carries low weight \(w\) (cheap). Late resolution carries high weight. The cumulative discharged-debt term in \(\Phi\) and the weighted positive-part terms in \(L\) therefore reward paths that leave and later return. Exact or varied return of earlier material increases \(J\) precisely when it produces resolution at a high-\(w\) moment. This is a derived preference for return, not an imposed count of repeats. The “worth” of a return is exactly its contribution to the weighted sum of positive distance reductions.

### 5.6 Short phrases and the turn back
**Derived.**  The prediction kernel has finite support of length \(\tau\) bars. Any excursion whose length substantially exceeds \(\tau\) forces the kernel to issue high-entropy predictions; average surprise cost therefore rises faster than the bounded resolution payoff can offset. The Bellman value of continuing the excursion therefore falls relative to the value of turning back toward home (or toward a temporary local centre that the kernel can still track). Optimal trajectories consequently favour relatively short phrases that themselves contain a departure and a return. No particular melodic contour (arch, valley, etc.) is imposed; only the pressure toward bounded phrase length and internal turn-back follows from the finite horizon of expectancy.

(Assumptions throughout §5: the metric is bounded and positive-definite away from home; the prediction kernel is a proper probability kernel with finite support; \(w\) is strictly increasing. All are stated in the construction of \(J\) and do not rely on song data.)

---

## 6. What a great song is, as against a merely sound one

A merely sound song lies in \(\mathcal{A}\) and attains a positive but moderate value of \(J\).  
A great song attains a markedly higher value of \(J\) by realising a larger net discharge of controlled surprise under the temporal asymmetry: deeper or more precisely timed debts paid at higher-weighted moments, while still obeying every hard limit.

Because \(J\) is a single scalar, the distinction is quantitative and intrinsic. It is not empty and does not say “nothing ranks.”

---

## 7. Why it is not a recipe that makes every song alike

\(J\) is maximised over a high-dimensional discrete space. Level sets near the maximum are large. The legal moves of the clone test remain available inside \(\mathcal{A}\). Because the prediction kernel and metric are local, small changes can open new high-value corridors. Different initial segments or different lyric stress patterns therefore steer the optimiser into different basins. The set of near-optimal songs is not a single point.

(Quantitative check: the clone test of WHOLE_SONG_YARDSTICK.md and the extended path clone test must be passed.)

---

## 8. Every constant and its source

- Consonance metric components: classical interval rankings / simple integer-ratio distances (source: standard psychoacoustic and music-theoretic rankings, not song corpora).
- Prediction-kernel horizon \(\tau\): 2–4 bars (source: known limits of auditory short-term / echoic memory).
- Temporal weight \(w(\tau)\): strictly increasing (linear or mild sigmoid); the functional form is chosen only to break time-reversal symmetry (source: path yardstick demonstration that any symmetric weight fails the reverse-order test).
- Relative scales \(\alpha,\beta,\gamma,\lambda,\mu\): fixed once by dimensional consistency and by the requirement that resolution and surprise are comparable in magnitude; not fitted to any song.
- Vocal range bounds: standard human singing ranges (voice pedagogy).
- Stress-alignment tolerance: existing engine floor values already validated on real vs. damaged copies (BRIEF).

No constant is fitted to kept songs, TheSession.org, or McBride et al. 2024 data.

---

## 9. What would show it false

- Clone test (or path-extended clone test) collapses diversity of high-\(J\) songs below the stated marks.
- Gross damage (pitch + rhythm + harmony scrambled) fails to lower \(J\) on every tested song.
- Transposition or leading/trailing silence changes \(J\) beyond numerical tolerance.
- The large facts of §5 cannot be derived from the Bellman equation without additional ad-hoc assumptions that themselves require song data.
- An engine solving the equations produces songs that, from the printed score alone, the writer judges systematically poorer than songs from the existing non-variational engine under the same design constraints.
- After the functional forms are frozen: a plainly great song (writer’s judgement of the notes) scores low on \(J\), or a plainly dull song scores high.

---

## Interface note for yardsticks

A minimal callable form of \(J\) can be exposed as a pure function that accepts a song record (pitch sequence, chord sequence, rhythm grid, stress sequence, home) and returns the scalar value. The same function is used both for scoring existing trajectories and as the objective inside the dynamic-programming / beam-search writer. No song data are required to define or to call it. Implementation details belong in a later engineering step; the mathematics is complete without them.

---

**Status (18 Dec ~08:15 ET).**  
**First complete set delivered.** All nine parts required by ORDER_the_equations.md are present and consistent. Derivations for the large facts are explicit. Functional forms are concrete. Constants are sourced independently of song corpora. The set is ready for the maintainer’s mapping and for the counter-example round later today.
