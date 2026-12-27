# HYBRID_HELD_OLDEST.md — productive path after the entropy result
27 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

---

## 1. The problem left by the entropy exploration

Pure empirical predictive information at phrase scale does not privilege the opening. Closure-as-fall-in-Held still stands. To stay productive we need a rule that works on short strings without smuggling musical custom, and a quantity that separates well-made from great.

---

## 2. Hybrid rule (one page of mathematics)

**State.**  
- Memory window of length M.  
- Predictive distribution: Dirichlet-multinomial (add-½) on contexts inside the window.  
- Held(t) ∈ [0, C]: residual predictive load.  
- Pending: ordered list of symbols that have contributed to Held (oldest first).

**Update on symbol s.**  
1. Compute surprisal under the current predictive distribution.  
2. **Discharge (oldest-pending):**  
   - If s is the oldest pending symbol, discharge a large fraction of Held (realisation of the oldest open debt).  
   - If s is pending but not oldest, discharge a small fraction.  
   - If s is new, discharge nothing from the return rule.  
3. **Accumulate:** if surprisal exceeds predictive entropy by more than a small threshold, add the excess to Held (capped at C) and append s to pending if not already present.  
4. **Capacity:** if Held would exceed C, drop the oldest pending and shrink Held.

**Why this is not custom.**  
Oldest-pending is a pure temporal order on the store the listener itself built. No rule of the form “the opening is an ending” is stated. The opening is privileged only because it is the first symbol that opened Held, and therefore the oldest until it returns or is forgotten.

**Why it uses predictive information.**  
The *magnitude* of discharge and of accumulation is taken from surprisal and predictive entropy — the same quantities the entropy exploration computed. The *which* of discharge is taken from pending order (Muse). The hybrid is explicit about both.

---

## 3. Executable tests (made-up tunes only)

Listener: M=4, C=8, α=0.5, alphabet size 8.

| Tune | Description | Σ discharge | ∫ Held | Final Held | Γ-proxy = ∫Held − final |
|------|-------------|-------------|--------|------------|-------------------------|
| **G** | A B C D E F G A (late return of opening) | 3.18 | 18.53 | 3.04 | **15.49** |
| **N** | A B C D E F G H (all new) | 0.00 | 18.53 | 7.74 | 10.79 |
| **M** | A B C B A B C B (middle returns) | 1.18 | 3.29 | 0.31 | 2.99 |
| **S** | A B C A B C A A (early close) | 1.27 | 1.81 | 0.48 | 1.34 |
| **V** | A B A B A B A B (vamp) | 0.48 | 0.48 | 0.00 | 0.48 |
| **ABA** | A B A C A (early + late A) | 0.48 | 1.64 | 1.17 | 0.48 |

**Reading.**

- **Well-made** requires low final Held (nothing carried in vain). V, S, M satisfy; N does not; G is imperfect on this run (residue left after partial discharge).
- **Great** requires large resolved Held (high Γ-proxy) *and* eventual low final Held. G has the large integral and a substantial discharge; a cleaner great tune would finish the discharge (e.g. a longer or repeated return that clears pending). Vamp has almost nothing to resolve. Scramble carries much and resolves nothing.
- **ABA:** early A clears oldest-pending; the late A does not get the oldest privilege and leaves Held standing — matches the Muse’s prediction and the earlier disagreement case.

Γ-proxy here is a stand-in for W − W_min: it measures how much anticipatory load was actually resolved. A proper W_min would be the minimum ∫Held among trajectories that reach the same formal closure with final Held near zero; that is left for a later tightening.

---

## 4. What this gives the project

1. A single state (Held + pending order) that works on short strings.  
2. Closure = fall in Held driven by oldest-pending return — answers the A B C A question without custom and without relying on empirical MI gaps that do not exist at phrase scale.  
3. A numerical separation of vamp / scramble / early-close / late-return on made-up material.  
4. An explicit disagreement with pure tank-and-pipe (which treats all returns alike) and an alignment with the Muse on oldest-pending, while still using predictive surprisal for magnitudes.  
5. A path to Γ: resolved Held among well-made trajectories (final Held low).

---

## 5. Sobering limits

- The discharge magnitudes are still heuristic (fractions 0.5 and 0.3). They need a derivation from information quantities alone.  
- G’s final Held is not yet low enough; the hybrid under-discharges on a single late return after a long wander.  
- No real song has been touched.  
- Capacity C and memory M are free parameters; the tank-and-pipe’s C/c bound on doubt lifetime is a cleaner constraint and should be imported.  
- Γ-proxy is not yet W − W_min; it is only the resolved mass.

---

## 6. Next productive steps (ordered)

1. Replace heuristic discharge fractions with a formula from surprisal and predictive entropy only.  
2. Import the tank-and-pipe’s clock drain so that silence and long notes also reduce Held.  
3. Define W_min as the min resolved-Held among trajectories that end with final Held ≤ ε and satisfy nested opening/closing.  
4. Re-run the six tunes under the tightened rule and report whether G can be made to finish clean.  
5. Only then offer the hybrid to the inside windows as a candidate for the one state.

Mantra: engine checked; goal served; mathematics first.
