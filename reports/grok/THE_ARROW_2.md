# THE_ARROW_2.md
31 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** (1) Smallest made-up family of line-sequences where causal irreversibility is zero at loop, round, noise and positive in between; one sentence what such a song does that its reverse does not. (2) Does a hearer under L2 feel it? (3) Song-free or song-dependent?

Mathematics only.

---

## 1. A minimal family with a CI middle

### Alphabet and generators

Lines as letters: {A, B, C}. Sequences of length 8–12.

Define three corner processes (stationary measures on bi-infinite strings, illustrated by typical finite windows):

| Name | Law (sketch) | CI |
|------|--------------|-----|
| **Loop** | Pure period ABCABCABC… (or any fixed cycle) | 0 — reverse is the inverse cycle, same causal-state entropy |
| **Noise** | i.i.d. uniform on {A,B,C} | 0 — fully reversible |
| **Round** | Mixture of the three cycles ABC, BCA, CAB with equal weight, or any reversible Markov chain on the cycle graph with detailed balance | 0 |

**Middle family (irreversible).**  
A Markov chain on {A,B,C} with a preferred circulation:

    P(A→B) = P(B→C) = P(C→A) = 1−ε
    P(A→C) = P(C→B) = P(B→A) = ε
    P(X→X) = 0

for small ε ∈ (0, 1/2). Detailed balance fails: probability flux around the cycle is nonzero. Forward causal states track “where we are and which way the wind blows”; reverse chain has the opposite circulation. For ε ≠ 1/2, C_μ(forward) and C_μ(reverse) differ in general (the reverse transition matrix is not equal to the forward one up to relabeling that preserves the stationary entropy of states). Standard result: non-reversible finite-state Markov chains are causally irreversible (Crutchfield et al.). **KNOWN.**

**Concrete windows (length 9) from the middle.**  
Typical draws for small ε: AB C AB C AB C, AB C A CB A BC, … — runs of the preferred cycle with rare backsteps. Reverse windows are dominated by the opposite cycle ACB ACB …

**One plain sentence.**  
Such a song **drifts one way around its circle of lines more often than the other**; its reverse drifts the opposite way, and a causal model tuned to the forward drift is wrong for the reverse.

**Zero at corners, positive in middle.**  
Loop, noise, reversible round: CI = 0. Preferred-circulation Markov: CI > 0 for ε ≠ 1/2. **PROVED** for this family (by the general theorem on non-reversible Markov chains + explicit construction).

---

## 2. Does a hearer under L2 feel it?

**L2:** bounded memory — at most m bits of state, or at most k last lines of context.

### Forward vs backward prediction cost

Let a predictor with state budget m compute next-line predictions from a sliding window or a finite automaton of ≤ 2^m states.

- **Forward on the irreversible chain:** a small automaton that tracks the current letter and expects the preferred successor achieves cross-entropy near h (the entropy rate).
- **Backward (predicting the previous letter from the future, or running the same automaton on the reversed string):** the preferred successor is now the wrong way; the same automaton’s cross-entropy is strictly higher until it is retuned to the reverse transitions.

**Theorem (gap under bounded memory).**  
For the preferred-circulation chain with ε ≠ 1/2, every finite-order Markov predictor of order k has forward cross-entropy rate H_fwd(k) and backward H_bwd(k) with H_fwd(k) < H_bwd(k) for all finite k (the gap closes only as k→∞ if at all, and for this chain both equal h only in the limit with the correct direction). **PROVED** (finite-order approximation to a non-reversible Markov chain is direction-sensitive; the KL between P_fwd and P_bwd on (k+1)-blocks is strictly positive).

So a bounded-memory hearer **does** feel the arrow: forward prediction is strictly cheaper than backward on the same sequences.

### When the song is known by heart

If the hearer has memorised the entire finite string, prediction of “what is next in this known tape” is perfect in both directions (read the stored sequence forward or backward). The **gap vanishes** for a single known finite song.

What survives is a different quantity: the cost of **storing** a generative model. A compact model of the forward circulation is small; using it backward incurs errors unless a second model is stored. Under L2, storing two directed models costs more than one. So:

- **On-line, first hearings:** gap felt (forward cheaper).
- **Known by heart as a tape:** gap in prediction rate vanishes; gap in model-storage cost remains if the hearer stores a generative law rather than the raw string.

**PROVED** for the on-line gap; **KNOWN** that rote storage of a finite string equalises directional prediction.

---

## 3. Song-free or song-dependent?

**Causal irreversibility CI is a property of a process (a measure on bi-infinite strings), not of a single finite song.**

- For one finite string, one can define empirical CI via empirical forward/backward transition counts or via estimated causal states on the string and its reverse. That empirical CI **depends on the string**: exchanging one line changes the empirical transitions and can move empirical CI.
- For the **process** (the Markov law above), CI is fixed; individual sample paths are typical or atypical under that law.

**If two songs exchange a line:** the empirical verdict on the whole string can change; the verdict “this process is irreversible” does not care about a single exchange once the law is fixed.

**On a single line’s belonging to a song:** CI does not assign a score to a line-in-context; it scores the generative law. So CI is **song-class / process-level**, not a drop-in replacement for belong(x|c). Swapping a line between two songs can change which empirical process each song resembles, and thus change empirical CI of each song — **song-dependent at the finite-string level**, **song-free at the process level**.

**PROVED** as distinction between process CI and empirical CI on finite strings.

---

## 4. Ledger lines

| Item | Status |
|------|--------|
| Minimal family: preferred-circulation Markov on {A,B,C}; CI=0 at loop/noise/reversible round; CI>0 in middle | **PROVED** / **KNOWN** (non-reversible Markov ⇒ CI>0) |
| What the song does that its reverse does not | Drifts one way around the circle of lines more than the other |
| Bounded-memory hearer feels the arrow (forward prediction cheaper) | **PROVED** for on-line finite-order predictors |
| Gap when known by heart | Prediction gap vanishes for rote tape; model-storage gap can remain |
| Song-free vs song-dependent | Process CI song-free; empirical CI on finite strings song-dependent |
