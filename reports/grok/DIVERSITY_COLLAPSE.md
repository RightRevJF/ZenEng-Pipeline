# DIVERSITY_COLLAPSE.md
30 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** A47 is the chain rule: what a judge decides + what is left to the maker = what there was to choose. Consequence to prove or correct: any song-independent total order on a twin class, used greedily, collapses diversity. How coarse must a judge be (in bits) before it does not? Checker suggests ~2.6 bits (a hearer’s grain). Prove the bound or correct it.

---

## 1. Objects

- **Twin class T** at a slot: the set of lines (or continuations) that share the required cost and form-type (A40). |T| = M ≥ 2.
- **Song-independent score** ρ: T → ℝ. It does not depend on context c (words, subject, surrounding lines). It induces a total preorder ≽ on T.
- **Greedy use:** at each choice point where the maker may pick any x ∈ T, the rule selects an element of argmax_{x∈T} ρ(x). If the argmax is a singleton, the choice is forced. If not, some tie-break (arbitrary, random, or secondary) may still choose.
- **Collapse of diversity:** for a fixed prefix (same form so far, same costs so far), every song continued under the greedy rule receives the same continuation at that slot — the orbit of possible songs shrinks to a single ray. Iterated over slots, the set of generable songs becomes a set of clones (one per schematic skeleton).

---

## 2. Theorem (collapse under total orders)

**Theorem 1.** Let ρ induce a **strict** total order on T (no ties). Used greedily at a slot with candidate set T, it selects a unique continuation. Therefore any generative process that, at every twin-slot, maximises a song-independent strict total order produces exactly one song per schematic skeleton (form + cost sequence). Diversity inside each twin orbit is zero.

*Proof.* argmax is a singleton. Chain rule / A47: the judge’s decision takes all log₂ M bits that the maker had at that slot; nothing remains to choose. ∎

**Theorem 2 (preorders).** If ρ induces a total preorder whose top indifference class A* = argmax ρ has size k ≥ 1, then greedy reduces the orbit from M to k at that slot. Diversity collapses completely iff k = 1; otherwise a residual orbit of size k remains for later slots or for a secondary rule.

*Proof.* Immediate from the definition of argmax. ∎

**Corollary (song-independent total order ⇒ clones).** A single song-independent strict total order, applied greedily at every twin-slot of a form, yields one song per form-and-cost skeleton. That is the collapse.

Context-dependent fit, fit(x,c) = log₂[P(x|c)/P(x)], escapes the theorem because the induced order on T depends on c; different songs (different c) may rank twins differently, so greedy-with-respect-to-c need not clone.

---

## 3. How coarse before collapse fails?

A judge is **b-bit coarse** on T if its image ρ(T) has size at most 2^b, or equivalently if it partitions T into at most 2^b indifference classes (including those not at the top).

**Residual diversity after one greedy step.**  
If the top class has size k, residual log-diversity is log₂ k. In the worst case for diversity (judge tries to collapse), the judge can put a unique maximum, k = 1, using only the ability to separate one element from the rest — which a 1-bit coarse judge can already do (two classes: “best” vs “other”). So **coarseness alone does not prevent collapse**: even a 1-bit judge can force a unique pick if it is allowed to put a singleton on top.

**When coarseness prevents forced collapse.**  
Collapse is *forced for every* b-bit judge only if every partition of T into ≤ 2^b classes has top class size 1 — which is false as soon as M > 1. The right question is different:

> How coarse must a judge be so that **it is possible** for it not to collapse (i.e. so that some b-bit scores leave residual diversity)?

Any b ≥ 0 allows a constant score (0-bit) that leaves the whole T tied — residual M. So possibility of non-collapse starts at 0 bits.

The interesting quantitative question matching the checker’s intent:

> How many bits of resolution does a judge need before it **can** separate all M twins (and thus *optionally* collapse by picking a unique max)?

Answer: log₂ M bits suffice to inject T into ℝ with distinct values; fewer than log₂ M bits cannot give M distinct scores, so by pigeonhole at least one indifference class has size ≥ 2, but the *top* class may still be a singleton.

**Sharp bound for “cannot guarantee a unique maximum.”**  
There is none above 0: a 1-bit judge can still mark one element “high” and the rest “low.”

**Sharp bound for “must leave residual diversity no matter how the b-bit score is assigned.”**  
Only the 0-bit (constant) judge is forced to leave residual M. For every b ≥ 1 there exist b-bit scores with unique maximum.

So the checker’s “2.6 bits” cannot be a threshold below which collapse is impossible. It can only be a **typical grain** of human discrimination — an empirical scale, not a hard bound against collapse.

---

## 4. What 2.6 bits can mean (and a correct theorem nearby)

Suppose a hearer’s just-noticeable difference on the quality that ρ measures corresponds to 2.6 bits of resolution across the practical range of ρ on T — i.e. about 2^{2.6} ≈ 6 distinguishable levels.

**Theorem 3 (grain-limited residual).**  
If a judge’s effective partition of T has at most L distinguishable levels (L ≈ 6 for 2.6 bits), then under a uniform-like spread of the M twins across those levels, the expected top-class size is about M/L. Residual diversity after greedy is ~ log₂(M/L) bits when M ≫ L.

For the AABA example with M = 505 and L = 6, expected top class ≈ 84, residual ~6.4 bits — far from collapse. For M = 5 (small cost class), expected top class ≈ 1, near collapse.

**This is not forced collapse and not forced non-collapse.** It is a typical residual under a grain-limited score that does not deliberately pile mass on a unique favourite.

**Corrected statement for the ledger.**

1. Any song-independent **strict** total order, used greedily, collapses each twin slot to one line (Theorem 1).  
2. Coarseness in bits does **not** by itself prevent collapse: a 1-bit judge can still pick a unique max.  
3. A hearer’s grain of ~2.6 bits (≈6 levels) implies that a *non-adversarial* score spreads twins across ~6 bins, leaving expected top-class size M/6 and residual diversity log₂(M/6) when M is large. That is an empirical cushion against accidental collapse, not a theorem that collapse is impossible below 2.6 bits.  
4. Escape from the clone regime requires either ties used as openness, or **context-dependent** order (fit to c), which is exactly A47’s invitation.

---

## 5. Short answers

| Question | Answer |
|----------|--------|
| Any song-independent total order, greedy ⇒ collapse? | **Yes**, if the order is strict (unique max at each slot). |
| How coarse before it does *not* collapse? | Only a constant (0-bit) score is *forced* not to collapse. Every b ≥ 1 admits collapsing scores. |
| Checker’s 2.6 bits | Best read as hearer grain (≈6 levels), giving typical residual ~log₂(M/6), not as a hard threshold against collapse. |

**Falsifier for Theorem 1.** A song-independent strict total order, used greedily on a twin slot, that nevertheless leaves two different continuations in the generated set — impossible by construction of argmax; any apparent counterexample has smuggled in ties or context.
