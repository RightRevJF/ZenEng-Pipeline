# ENTROPY_EXPLORATION.md — what the bit calculations actually do
27 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

Executable exploration of the entropy numbers behind Learned / Foretold / Held and CLOSURE_ABCA.

---

## 1. Main result

On phrase-length strings (4 symbols), **pure empirical predictive information does not separate A B C A from A B C B.**

Under Dirichlet-multinomial (add-½) sequential prediction with memory M=3 and alphabet size 4:

| Sequence | Last-step surprisal | Last-step discharge (proxy) |
|----------|---------------------|-----------------------------|
| A B C A  | 1.737 bits          | 0.168 |
| A B C B  | 1.737 bits          | 0.168 |
| A B C X  | 3.459 bits          | 0.000 |

Return of A and return of B are **identical**. Both are less surprising than a new symbol X. The opening is not yet privileged by the data alone.

The earlier hand numbers (0.18/0.12/0.09 and 0.24/0.11/0.01) were **illustrative orderings**, not true empirical mutual informations. They assumed a generative bias (return-to-earliest) that the listener had already absorbed; on a 4-symbol prefix the listener has not absorbed it.

---

## 2. Why short-prefix MI is near zero

Empirical I(context; next) needs repeated contexts. On a 4-symbol string each context of length ≥1 appears once. With add-½ smoothing over |A|≥4, the posterior after one observation barely moves. Conditional entropy ≈ marginal entropy, so MI ≈ 0.

This is not a coding bug; it is the statistics of short strings.

---

## 3. When the privilege does appear

On a longer string that repeats the opening pattern:

**A B C A B C A** (opening returns twice), M=3, alphabet 4:

| t | sym | surprisal | discharge |
|---|-----|-----------|-----------|
| 3 | A (first return) | 1.737 | 0.168 |
| 6 | A (second return) | **1.000** | **0.802** |

After the model has seen A once, the second return is substantially less surprising and produces a large discharge. The gap is real once there is something to learn from.

Oracle one-step I for a Markov source with repeat probability p (alphabet 8):

| p_repeat | I(X_t ; X_{t+1}) |
|----------|------------------|
| 0.05     | 0.05 bits |
| 0.25     | 0.08 bits |
| 0.40     | 0.35 bits |
| 0.60     | 0.91 bits |

The quantity exists and can be large; estimation from a single short phrase is the bottleneck.

---

## 4. Implications for the three accounts of closure

| Account | What privileges the opening on A B C A | Survives short-string test? |
|---------|----------------------------------------|-----------------------------|
| **Predictive information (empirical)** | Nothing yet — A and B returns look the same | No |
| **Layered Held (first increment largest)** | Architectural: first bit of Held is the biggest layer | Only if layering is imposed, not estimated |
| **Muse: oldest pending** | A is the oldest item still held; its return clears the store | Yes — does not need repeated contexts |
| **Tank and pipe** | Nothing — any return drains alike | N/A (denies privilege) |

Honest position: **pure empirical predictive information on phrase-length strings does not give the opening a privilege.** The privilege must come from an additional structural rule (oldest-pending, first-layer, or an explicit bias toward earliest-in-memory), or from a longer observation window in which the opening is reinforced.

The Muse’s oldest-pending rule and the tank-and-pipe’s “any return drains alike” are both well-defined on short strings. Empirical I_pred is not — not yet, not at phrase scale.

---

## 5. What still stands

- Closure as a **fall in what is held**, not as description cost: still the right direction; shared with Muse and tank-and-pipe.
- **Held** as residual predictive information: still a coherent object; the issue is estimation, not definition.
- **Γ = W − W_min** with W a functional of Held: still well-posed once Held can be read.
- The disagreement cases (A B A C A with Muse; A B C A vs A B C B with tank-and-pipe) remain sharp; the short-string result strengthens the tank-and-pipe side of the second disagreement, because empirical PI currently agrees with tank-and-pipe that A and B returns are equal.

---

## 6. Numbers to use from here

For any further claim about bits on phrase-length strings:

- Report sequential Dirichlet surprisal and entropy-drop, not hand-waved MI.
- Or use oracle I under an explicit generative model, and label it oracle.
- Or move to longer strings (≥7–10 symbols) where empirical MI has something to estimate.

The 0.18/0.12/0.09 and 0.24/0.11/0.01 tables in earlier pages are withdrawn as empirical claims. They remain useful only as statements of intended ordering under a stronger assumption that the listener has already absorbed a return-to-earliest bias.
