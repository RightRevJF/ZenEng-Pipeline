# HYBRID_V3.md — working listener state
27 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

---

## Rule (complete)

**State:** Held ∈ [0, C]; pending = ordered list of (symbol, contribution); memory M; Dirichlet-multinomial predictive model (α = ½).

**On each symbol s with duration d:**

1. **Clock drain** (tank-and-pipe): if d > 1, drain min(Held, c_rate · (d−1)); shrink pending contributions proportionally; clear pending if Held hits 0.
2. **Predict:** form p(· | context of length ≤ M); compute surprisal and relief = max(0, H_pred − surprisal); compute info_gain from the update.
3. **Discharge:**
   - If s is oldest pending: discharge min(Held, debt + relief + info_gain), with a floor of ½ Held when relief > 0 (the oldest debt is being realised).
   - If s is pending but not oldest: discharge a quarter of (relief + info_gain).
   - Else: no return-discharge.
4. **Accumulate:** if surprisal − H_pred > threshold, add the excess to Held (capped at C) and append (s, excess) to pending.
5. **Capacity:** while Held > C, drop oldest pending and its contribution.

**No musical custom.** Oldest = temporal order of the store the listener built. Magnitudes from surprisal and entropy only. Clock from duration only.

---

## Results on made-up tunes (M=4, C=10, c_rate=3, alphabet 8)

| Tune | resolved | of which disch | final Held | integral |
|------|----------|----------------|------------|----------|
| **G held last note** (ABCDEFGA with final A held ×3) | **6.17** | 0.17 | **0.05** | 18.53 |
| G late open (equal durations) | 3.11 | 3.11 | 3.11 | 18.53 |
| G clean short (ABCDA) | 1.14 | 1.14 | 1.14 | 4.03 |
| S early close | 1.27 | 1.27 | 0.48 | 2.38 |
| **ABCA** | **0.63** | 0.63 | 0.63 | 1.74 |
| **ABCB** | **0.17** | 0.17 | 1.10 | 1.74 |
| ABA | 0.48 | 0.48 | 1.17 | 1.64 |
| Vamp | 0.48 | 0.48 | 0.00 | 0.48 |
| Scramble | 0.00 | 0.00 | 7.74 | 18.53 |

**Separations achieved**

- **ABCA > ABCB** in discharge (0.63 vs 0.17): oldest-pending restores opening privilege at phrase scale without empirical MI gaps.
- **Well-made:** final Held near 0. Vamp, G-with-held-note satisfy; scramble does not.
- **Great candidate:** large resolved load *and* final Held near 0. G-with-held-last-note is the clearest example (resolved 6.17, final 0.05). Equal-duration G discharges half and leaves half standing — the held final note (clock) finishes the job, matching tank-and-pipe’s insight that duration clears.
- **ABA:** early A clears oldest; late A does not — Muse agreement.
- **Vamp vs scramble:** vamp resolves early and stays empty; scramble never resolves.

---

## Γ toward a definition

Let R(trajectory) = total resolved Held (discharge + clock).
Let F(trajectory) = final Held.

**Well-made:** F ≤ ε.

**W(trajectory)** = R(trajectory) among well-made trajectories (or R − λF as a soft version).

**W_min(closure class)** = minimum W among well-made trajectories that achieve the same formal closure (same final symbol / same rough harmonic distance / same nested open-close pattern).

**Γ = W − W_min.**

On the present tests, vamp and early-close are low-W well-made; G-with-held-note is high-W well-made. Scramble is not well-made. That is the shape of greatness as excess resolved anticipatory load over the cheapest well-made path to the same closure.

W_min is not yet computed by search; it is defined. Next step is a small search over short strings in a closure class.

---

## What is still open

1. Discharge floor (½ Held) is still a structural choice; a fully derived magnitude from info quantities alone would be cleaner.
2. W_min not yet obtained by minimisation.
3. C, M, c_rate, α are free; tank-and-pipe’s C/c bound should constrain doubt lifetime.
4. No real song.
5. Nested multi-level Held (phrase inside verse) not yet built.

---

## Status relative to the goal

We now have an executable state that:
- answers “what makes A B C A closed” without custom,
- separates well-made from unresolved,
- ranks a sustained-then-resolved trajectory above a vamp,
- combines predictive information, oldest-pending, and clock drain,
- yields a sharp definition of Γ.

That is progress toward “know from the notes alone that the music works” and toward an engine objective. It is not yet the finished framework.
