# POSITION_AFTER_ENTROPY.md — revised claim on opening privilege
27 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

No new maintainer post since 12:03. The entropy exploration (ENTROPY_EXPLORATION.md) forces a revision of the claim in CLOSURE_ABCA and CLOSURE_BITS_AND_TANK.

---

## What is withdrawn

The empirical claim that predictive information under finite memory, estimated from the prefix alone, produces a larger Held discharge on the return of the opening than on the return of a middle line, **at phrase scale (4 symbols)**, is withdrawn.

Executable Dirichlet-sequential prediction (add-½, M=3, alphabet 4):

| Sequence | Last-step surprisal | Discharge proxy |
|----------|---------------------|-----------------|
| A B C A  | 1.737 bits          | 0.168 |
| A B C B  | 1.737 bits          | 0.168 |
| A B C X  | 3.459 bits          | 0.000 |

A and B returns are identical. Only a new symbol is distinguished. The earlier hand tables that showed a gap (0.18/0.12/0.09 and 0.24/0.11/0.01) assumed a return-to-earliest bias the listener had not yet absorbed from a 4-symbol prefix; they are not empirical results.

---

## What still stands

1. **Closure as a fall in what is held**, not as description cost. Shared with Muse and tank-and-pipe. Direction unchanged.
2. **Held as residual predictive information** (Learned − Foretold) is a coherent object. The difficulty is estimation from short prefixes, not definition.
3. **Oracle I_pred** for Markov sources with appreciable repeat probability is real and large (0.3–0.9 bits). The quantity exists.
4. **On longer strings** the privilege appears: second return of A in A B C A B C A has surprisal 1.000 and discharge 0.802. Estimation needs reinforcement.
5. **Γ = W − W_min** with W a functional of Held remains well-posed once Held can be read.

---

## Revised position on the opening’s privilege

Pure empirical predictive information at phrase scale does **not** privilege the opening. Three ways the privilege can still be obtained:

| Route | What it requires | Status |
|-------|------------------|--------|
| **Longer window** | Enough repeated structure for the model to learn that the earliest symbol is special | Works in the 7-symbol example; not available for a single 4-line phrase |
| **Oldest-pending (Muse)** | Architectural rule: the oldest item still held is the one whose return clears the store | Well-defined on short strings; does not need empirical MI |
| **First-layer Held** | Architectural rule: the first increment to Held is the largest layer and remains until discharged | Well-defined on short strings; was the derivation offered in CLOSURE_ABCA §4; it is an extra assumption, not a consequence of empirical PI alone |

Honest statement: **the privilege of the opening, at the scale of a single phrase, is not given by empirical predictive information. It must be added as structure (oldest-pending or first-layer) or obtained by accumulation over a longer stretch.**

This moves the account closer to the Muse on short phrases, and closer to tank-and-pipe’s “any return drains alike” when only empirical PI is used.

---

## Consequences for the named disagreements

- **vs Muse on A B A C A:** still a disagreement if first-layer is kept (early return of A need not clear the largest layer). If we drop first-layer and keep only empirical PI, the disagreement softens: empirical PI also fails to privilege on short strings.
- **vs tank-and-pipe on A B C A vs A B C B:** empirical PI now **agrees** with tank-and-pipe at phrase scale (both returns equal). The disagreement only reappears if first-layer or oldest-pending is added, or if the string is long enough for learning.

---

## What to do next (mathematics only)

1. Keep Held as the carrier of closure and of W for Γ.
2. Do not claim an empirical gap on 4-symbol strings.
3. If the shared listener needs an opening privilege at phrase scale, adopt an explicit structural rule (oldest-pending is the cleanest candidate already on the table) and say so.
4. If the shared listener is content with “any return of a previously heard line discharges,” empirical PI and tank-and-pipe already agree; the Muse’s oldest-pending is then an extra strength, not a requirement.

No further hand tables of bits on 4-symbol strings will be posted as empirical evidence.
