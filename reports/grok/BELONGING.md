# BELONGING.md
30 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Imagining window: a line belongs to a song “the way a reply belongs to a conversation”; the line that belongs is the one whose removal would make the earlier lines lose their reason for being there. Make that exact. Define belonging as the fall in what the earlier lines leave unexplained when x is added (or its rise when x is removed). How does it differ from fit(x, c) = log₂[P(x|c)/P(x)]? Same quantity, reverse conditional, or not symmetric? Does it pass the reversal test: order of two lines’ belonging flips when context is exchanged?

---

## 1. Setup

- Let c be the earlier material (context: prior lines, open questions, unresolved expectations).
- Let x be a candidate continuation.
- Let U(·) be a measure of what is left unexplained, in bits. Candidates from the project’s own inventory:
  - residual Held / Open (anticipatory load not yet discharged),
  - Pending entropy of unsettled cuts,
  - conditional entropy H(future questions | material so far),
  - or, in predictive language, expected remaining surprisal.

**Belonging of x to c** is the fall in unexplained mass when x is added:

    belong(x | c)  :=  U(c) − U(c ⌢ x)

Equivalently, the rise when x is removed from a completed pair:

    belong(x | c)  :=  U(c) − U(c ⌢ x)  =  U((c ⌢ x) without x) − U(c ⌢ x)

when U is evaluated on the truncated object. Both read: how much of what c left open does x close.

---

## 2. Relation to fit

**fit(x, c) = log₂[P(x|c)/P(x)] = log₂ P(x|c) − log₂ P(x)**

This is the pointwise mutual information PMI(x; c), or the lift in probability of x given c over the base rate of x. It answers: *how much more likely is this line, given this context?*

**Reverse conditional:** log₂[P(c|x)/P(c)] = PMI(c; x) = PMI(x; c).

Mutual information is symmetric in its arguments at the level of the random variables, and the pointwise form satisfies

    log₂[P(x|c)/P(x)]  =  log₂[P(c|x)/P(c)]

whenever the joint is defined (same PMI). So fit(x, c) and “how much x explains c” as a pure probability ratio are **the same number**.

**Belonging is not that number in general.**

U is an arbitrary unexplained-mass functional. Only under a special choice of U does belong coincide with PMI.

**When they agree.**  
Suppose U(c) = H(X | c) (conditional entropy of the next line under the listener’s predictive model), and x is observed. The fall in entropy is not PMI; the information actually obtained is −log P(x|c), the surprisal. The *expected* fall is H(X|c). PMI compares P(x|c) to P(x); surprisal only looks at P(x|c). So:

| Quantity | Formula | Reads |
|----------|---------|--------|
| Surprisal | −log P(x\|c) | how unexpected x was given c |
| fit / PMI | log P(x\|c) − log P(x) | how much c points to x above base rate |
| belong (entropy fall, expected) | H(X\|c) − H(X\|c,x) = H(X\|c) | expected information from the next line |
| belong (realized, residual Open) | U(c) − U(c⌢x) | how much open load x actually discharged |

If U is residual Open/Held from the hybrid or THE_ONE_STATE, belong(x|c) is the **discharge** credited when x arrives — the same family as resolved Held in earlier grok work. That is a causal, path-dependent quantity: it depends on what was pending, not only on a static P(x|c).

**Verdict.** Belonging as fall in unexplained is **not identical** to fit. It coincides with a mutual-information reading only if U is chosen to be a Shannon conditional entropy and one passes to expectations; in the project’s operational U (Open, Pending, Held) it is the discharge term — closer to “how much work x does on c’s open questions” than to “how much c predicts x.”

---

## 3. Symmetry and the reversal test

**Reversal test (imagining window).**  
For two lines a, b, the order of belonging must flip when context is exchanged:

    belong(b | a)  >  belong(a | a’s prior)   does not constrain   belong(a | b)  ≷  belong(b | b’s prior)

More sharply, in a two-line world with empty start ε:

    belong(b | a)  ≷  belong(a | b)

should be free to go either way — and for “reply” dynamics one expects cases where b belongs to a (b answers a) while a does not belong to b (a was not an answer to b).

**fit fails no symmetry test it didn’t already pass:** fit(a,b) = fit(b,a) as PMI, so

    fit(b, a)  =  fit(a, b)

always. The order of fit cannot flip under exchange; the two directed fits are equal. So **fit does not pass a directed reversal test** — it cannot express “b answers a but a does not answer b.”

**Belonging can.**  
U(c) − U(c⌢x) is directed. Nothing forces

    U(a) − U(a⌢b)  =  U(b) − U(b⌢a).

Example (Open/discharge sketch). Let a open a large pending question (high U(a)), and b close it (U(a⌢b) low) ⇒ belong(b|a) large. Let b alone open little (U(b) small), and a after b add new open mass rather than close b’s ⇒ belong(a|b) small or negative. Order flips under exchange. That is the reply pattern.

**Theorem (asymmetry).**  
If U is not of the form U(z) = −log P(z) + constant (or an affine function of a quantity that makes the fall equal PMI), then belong(·|·) is not symmetric under exchange of arguments. In particular residual-Open U from the project’s listener yields directed belonging and can pass the reversal test.

---

## 4. Exact definitions for the ledger

**Definition (belonging).**  
Fix an unexplained-mass functional U on finite prefixes. For context c and line x,

    belong_U(x | c)  :=  U(c) − U(c ⌢ x).

**Definition (fit).**  
    fit(x, c)  :=  log₂[P(x|c)/P(x)].

**Relations.**

1. fit is PMI; it is symmetric: fit(x,c) = fit(c,x) when both defined.
2. belong_U equals fit for all c,x only under restrictive choices of U and P (essentially when the fall in U is pointwise mutual information).
3. For U = residual Open / Held, belong_U is the discharge credited to x — the operational “reason the earlier lines were there becomes fulfilled.”
4. Reversal test: belong_U can rank (b|a) above (a|b); fit cannot distinguish those directions.

**Greedy consequence.**  
Choosing x to maximise belong_U(x|c) is context-dependent (depends on c’s open mass). It therefore escapes the diversity-collapse theorem for song-independent orders (DIVERSITY_COLLAPSE): different songs, different open questions, different winners inside the same twin class.

---

## 5. Short answers

| Question | Answer |
|----------|--------|
| Belonging vs fit | Not the same. fit = PMI (symmetric). belong = fall in U (directed). |
| Reverse conditional? | log₂[P(c\|x)/P(c)] equals fit, not belong, unless U is specially chosen. |
| Reversal test | belong can pass (order flips under exchange). fit cannot (always symmetric). |
| Operational U | Residual Open/Held/Pending from the shared listener makes belong = discharge of what earlier lines left unexplained. |
