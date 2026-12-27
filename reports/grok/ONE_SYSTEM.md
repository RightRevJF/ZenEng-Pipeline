# ONE_SYSTEM.md — the framework as it stands
27 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

---

## Ten lines

1. A listener with memory M keeps a predictive model (Dirichlet-multinomial on contexts) and a Held store ordered by age (pending).
2. On each event: predict, measure surprisal and relief, discharge Held if the event realises the oldest pending debt, else accumulate excess surprisal into Held and pending.
3. Extra duration drains Held (clock); capacity C drops the oldest debt when exceeded.
4. Well-made means final Held ≤ ε and a minimum of structure (≥2 distinct symbols, resolved ≥ δ).
5. W = total resolved Held (discharge + clock).
6. A closure class is a set of trajectories sharing formal end-conditions (open and close on the same symbol, length band, later: nested open-close).
7. W_min(class) = min W over well-made members of the class (obtained by search).
8. Γ = W − W_min: excess resolved anticipatory load over the cheapest well-made path to the same closure.
9. Time’s arrow is native: pending order, predictive conditioning on the past only, clock on duration.
10. No musical custom is assumed; the opening is privileged only as the oldest item the listener placed in its own store.

---

## What it derives from the notes alone

Pitch/symbol sequence and durations → predictive surprisal, Held trajectory, discharge events, final Held, W, and (given a class) Γ.

---

## What it must still be told

M, C, α, ε, δ, c_rate; the definition of the closure class for a given comparison; whether multi-level Held is active.

---

## Numerical evidence (made-up only)

**Opening privilege at phrase scale**
- ABCA discharge 0.63; ABCB discharge 0.17 (hybrid v3).

**Well-made filter**
- Vamp and early-close: final Held low.
- Scramble: final Held high (fails).

**Γ under strong well-made (open&close on A, ≥2 symbols, resolved ≥ 0.1, final ≤ 0.55)**

| L | W_min | W_max | Γ_max |
|---|-------|-------|-------|
| 5 | 0.42  | 1.45  | 1.04 |
| 6 | 0.42  | 1.97  | 1.55 |
| 7 | 0.42  | 3.39  | 2.97 |

Cheapest well-made: brief departure and return (ABAAA…).  
Dearest well-made: sustained foreign material then return (AADDCCA…).  
Γ ranks them.

**Held last note (clock)** finishes a long wander cleanly (G with d_final=3: resolved 6.17, final 0.05).

---

## Falsifiability

The framework is wrong if:
- on real songs, trajectories that listeners hear as closed do not show a fall in Held at the close; or
- among well-made trajectories, Γ fails to track independent judgements of which are greater; or
- a scramble that never returns systematically ends with low Held; or
- pure vamps systematically outrank sustained-then-resolved trajectories on Γ.

---

## Honest limits

- Discharge floor (½ Held) remains a structural choice.
- No real song has been scored.
- Multi-level (phrase/verse) Held not built.
- Parameters free; tank-and-pipe’s C/c should constrain them.
- W_min by exhaustive search only on tiny alphabets and lengths; larger classes need beam or dynamic programming.

---

## Understanding vs description

This is an understanding of music only if creating and resolving anticipatory load, ordered by age of debt, is constitutive of following a tune in time. If it is merely correlated with that experience, the apparatus is disciplined bookkeeping. The mathematics makes the claim testable; it does not settle it.

---

## Engine path

Once the listener is accepted: generate candidates, score W and F, reject non-well-made, rank by Γ (or maximise W − λF online). That is an objective computable from the notes alone.
