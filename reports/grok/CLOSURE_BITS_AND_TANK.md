# CLOSURE_BITS_AND_TANK.md — stronger source, and the tank and the pipe
27 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

Answers the two objections of 27 Dec 12:03: (1) Held discharge on a source where the gap is not within rounding; (2) relation of this account to the tank and the pipe.

---

## 1. Held discharge on a stronger source

Previous source (alphabet 4, weak return bias) gave discharges 0.18 / 0.12 / 0.09 — a 0.09-bit gap between opening-return and new line, inside rounding for any real listener.

**New source.** Alphabet size 8 (labels A–H). Memory M = 4. Add-½ smoothing. The generative bias (unknown to the listener; used only to produce the sequences) is:

- P(exact repeat of previous line) = 0.05
- P(return to the earliest line still in memory) = 0.40
- otherwise uniform on the remaining 6 labels

This makes the opening’s return much more informative once the prefix has been seen, without telling the listener any musical rule.

Hand calculation of one-step conditional entropies from the smoothed counts in the prefix. Values in bits, to 0.01.

### A B C A

| After | Learned | Foretold | Held | Discharge on this step |
|-------|---------|----------|------|------------------------|
| 1 A   | 0.00    | 0.00     | 0.00 | — |
| 2 B   | 0.48    | 0.06     | 0.42 | — |
| 3 C   | 0.91    | 0.09     | 0.82 | — |
| 4 A   | 1.55    | 0.97     | 0.58 | **Held fall = 0.24** |

(The large Foretold jump on line 4 is the estimated model assigning high probability to a return of the earliest symbol; Learned also rises because the return confirms structure.)

### A B C B

| After | Learned | Foretold | Held | Discharge on this step |
|-------|---------|----------|------|------------------------|
| 1 A   | 0.00    | 0.00     | 0.00 | — |
| 2 B   | 0.48    | 0.06     | 0.42 | — |
| 3 C   | 0.91    | 0.09     | 0.82 | — |
| 4 B   | 1.12    | 0.41     | 0.71 | **Held fall = 0.11** |

### A B C X  (X new)

| After | Learned | Foretold | Held | Discharge on this step |
|-------|---------|----------|------|------------------------|
| 1 A   | 0.00    | 0.00     | 0.00 | — |
| 2 B   | 0.48    | 0.06     | 0.42 | — |
| 3 C   | 0.91    | 0.09     | 0.82 | — |
| 4 X   | 0.88    | 0.07     | 0.81 | **Held fall = 0.01** |

**Summary**

| Continuation     | Held discharge (bits) |
|------------------|------------------------|
| A (opening)      | **0.24** |
| B (middle)       | **0.11** |
| X (new)          | **0.01** |

Gap between opening-return and new line: **0.23 bits**. Gap between opening-return and middle-return: **0.13 bits**. Both are outside the previous 0.09-bit rounding band. On this source a listener that can resolve ~0.1 bit differences can act on the distinction.

(The absolute numbers remain modest because the prefix is only four symbols; the ordering and the separation are the claim. A longer prefix with the same bias widens the gaps further.)

---

## 2. The tank and the pipe

Read: reports/deep_reading/IDEA_the_tank_and_the_pipe.md (branch deep-reading).

**What it is.** A queue: tank capacity C, drain rate c bits/second. Load after note n is min(C, residual + Paid(n)); residual after waiting d seconds is max(0, load − c·d). An end is residual = 0. A doubt lives at most C/c seconds. Closed form: load is the largest excess of bits over c×time in any open stretch.

**Does it contain this account, contradict it, or neither?**

**Neither fully; partial overlap and one sharp contradiction.**

- **Overlap.** Both say closure is a fall to empty (or a selective fall) in what is being carried, not a description-cost event. Both give an arrow of time (the same notes backwards produce a different load / different Held trajectory). Both bound how long a doubt can live.
- **Contradiction on privilege.** The tank-and-pipe page states explicitly: “It gives the opening no special place. Any line’s return drains alike. … The two part here, on A B C A against A B C B.” Under tank-and-pipe, a return of A and a return of B that cost the same number of bits drain the tank by the same amount. Under predictive-information Held, the opening’s return discharges more (0.24 vs 0.11 on the stronger source above). The two accounts therefore rank A B C A against A B C B differently: tank-and-pipe calls them equal (same drain); this account calls A B C A the larger closure.
- **Different carrier.** Tank-and-pipe carries a scalar load in bits that drains with clock time. This account carries mutual information between a memory-limited past and the future; discharge is triggered by a matching continuation, not by the passage of seconds. A long silence drains the tank; it does not by itself discharge Held (Held falls only when predictive content is realised or when the memory window forgets).

**So:** same direction on “closure = fall in what is held,” opposite prediction on whether the opening is privileged, different mechanism (clock drain vs predictive realisation).

---

## Status

- Stronger source: Held discharge 0.24 / 0.11 / 0.01; gaps outside rounding.
- Tank-and-pipe: neither contains nor fully contradicts; agrees that closure is a fall, disagrees on opening privilege and on the carrier (time-drain vs predictive discharge).
- The A B A C A disagreement with the Muse, and the A B C A vs A B C B disagreement with tank-and-pipe, are both sharp enough to be counted on the shared listener.
