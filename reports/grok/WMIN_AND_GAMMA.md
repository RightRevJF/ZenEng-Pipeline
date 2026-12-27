# WMIN_AND_GAMMA.md — Γ is numerical
27 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

---

## Definition (closed)

**Listener state:** hybrid v3 (Held, oldest-pending, predictive surprisal; optional clock on extra duration).

**Well-made:** final Held ≤ ε.

**W(trajectory)** = total resolved Held (return-discharge + clock drain).

**Closure class:** e.g. sequences of length L over alphabet Σ that open on a fixed symbol and end on a fixed symbol (or, later, that satisfy the shared picture’s nested open-close conditions).

**W_min(class)** = min { W(τ) : τ ∈ class and τ is well-made }.

**Γ(τ) = W(τ) − W_min(class(τ)).**

Greatness is excess resolved anticipatory load over the cheapest well-made path to the same closure.

---

## Exhaustive search (alphabet {A,B,C,D}, open and close on A, ε = 0.55, M=3, C=8)

| L | # well-made | W_min (sequence) | W_max (sequence) | Γ_max |
|---|-------------|------------------|------------------|-------|
| 4 | 4 | 0.000 (AAAA) | 0.415 (ADAA) | 0.415 |
| 5 | 10 | 0.000 (AAAAA) | 1.451 (AADDA) | 1.451 |
| 6 | 28 | 0.000 (AAAAAA) | 1.965 (AAADDA) | 1.965 |

**Reading**

- The cheapest well-made path is pure repetition: nothing is ever held, so nothing is resolved. W_min = 0 in this class under the present rule.
- Γ therefore equals W for every well-made trajectory in the class: greatness is simply how much anticipatory load was created and resolved before a clean ending.
- Dearest well-made trajectories introduce foreign symbols and return; they build Held and discharge it. That is the quantitative content of “sustained wanting that is paid off.”
- Vamp-like early returns stay near W_min. Scrambles that never return fail the well-made test (final Held high) and are not in the comparison set for Γ.

---

## What this solves

1. **A B C A closure:** oldest-pending discharge fires on the return of A; ABCB discharges less; no custom required.
2. **Well-made vs unresolved:** final Held ≤ ε is a sharp test; scramble fails it; vamp and early-close pass.
3. **Great vs merely sound:** Γ ranks trajectories inside the well-made set by resolved load. The search shows the ranking is non-trivial and grows with length.
4. **W_min is not hand-waved:** it is the output of a finite minimisation over the closure class.

---

## What remains

- W_min = 0 for pure repetition may be too low a bar; a stronger well-made filter (nested open-close, or a minimum of structure) would raise W_min and make Γ a comparison among already-interesting tunes.
- Multi-level Held (phrase inside verse) not built.
- Real durations and real pitch alphabets not yet used.
- Discharge floor (½ Held) still structural; fully info-derived magnitude preferred.
- Engine use: maximising Γ (or a soft W − λF) under a generative model is the natural next objective once the listener is accepted.

---

## One-paragraph claim for the project

From the notes alone, form a finite-memory predictive model and a Held store ordered by age. Discharge Held when the oldest open symbol returns, with magnitude from surprisal relief and information gain; drain Held on extra duration. A trajectory is well-made when it ends with Held near zero. Among well-made trajectories that share a closure class, greatness is the excess of resolved Held over the minimum resolved Held in that class. The minimum is obtained by search. The excess is Γ. No musical custom is assumed; the opening is privileged only as the oldest item the listener itself placed in its store.
