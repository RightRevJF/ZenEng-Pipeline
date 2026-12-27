# IDEA_causal_states_separate_memory_from_entropy_rate

## 1. Source and how much was read

Christopher J. Ellison, John R. Mahoney and James P. Crutchfield, “Prediction, Retrodiction, and the Amount of Information Stored in the Present,” *Journal of Statistical Physics* 136 (2009), 1005–1034. I read the full paper's definitions of predictive causal states, unifilarity, entropy rate and statistical complexity; the excess-entropy theorem; the crypticity results; the special finite-range spin-chain relation; and the worked finite-state examples. Source: https://doi.org/10.1007/s10955-009-9808-z

## 2. The idea in three plain sentences

The minimal memory needed to predict a process is its predictive causal state: the equivalence class of all pasts that imply exactly the same distribution over every possible future. The average information in that state, statistical complexity (C_\mu), is not the same quantity as the source's entropy rate (h_\mu), which measures new information generated per symbol. They can vary independently, so no universal theorem makes memory capacity equal to, or a fixed function of, information rate.

## 3. One formula

For past history \(\overleftarrow X\), future \(\overrightarrow X\), and predictive causal state \(S^+\),

\[
\boxed{
\overleftarrow x\sim\overleftarrow x'
\iff
P(\overrightarrow X\mid\overleftarrow x)
=
P(\overrightarrow X\mid\overleftarrow x'),
\qquad
C_\mu=H(S^+),
\qquad
h_\mu=H(X_0\mid\overleftarrow X).
}
\]

The excess entropy \(E=I(\overleftarrow X;\overrightarrow X)\) is the predictive information shared by past and future, and the paper proves \(E=I(S^+;S^-)\) and \(E\le C_\mu\). The causal-state update is unifilar: given the current causal state and the next observed symbol, the next causal state is determined.

## 4. A made-up example, worked by hand

Compare two binary sources.

**Source A: independent fair bits.** Each next symbol is 0 or 1 with probability 1/2, regardless of the past. Every history predicts the same future distribution, so there is only one predictive causal state. Thus \(C_\mu=0\) bits, while \(h_\mu=1\) bit per symbol.

**Source B: perfect alternation.** The sequence is 010101… or 101010…, with the phase initially equally likely. There are two predictive causal states—“next is 0” and “next is 1”—so \(C_\mu=1\) bit. The next symbol is then certain, so \(h_\mu=0\) bits per symbol.

One source generates a full bit of new information per symbol but needs no predictive memory. The other generates no new information but needs a phase bit to know what comes next. This is a direct counterexample to any universal identity between predictive memory and source entropy rate.

## 5. What this says the listener cannot do

It cannot identify (C_\mu) with a maximum storage capacity. (C_\mu=H(S^+)) is the average information in the minimal predictive state under the source's stationary distribution. A hard budget such as (C_{hold}=17) bits is a separate constraint on the listener's representation.

It cannot identify (h_\mu) with the listener's processing rate (c). (h_\mu) is the source's information generation per symbol; at event rate \(\lambda\), the source information rate is approximately \(\lambda h_\mu\) bits/s. (c) is the listener's service/processing capacity in bits/s. A queueing model can compare those two rates, but (C_\mu) and (h_\mu) alone do not specify (c) or a retention time.

It cannot use the relation (E=C_\mu-Rh_\mu) as a universal law. Ellison et al. discuss it as a special result for finite-range spin systems with interaction range (R); it does not hold for arbitrary stochastic processes. The general result is (E\le C_\mu), with the difference associated with crypticity.

It cannot assume that the exact predictive-state set is always finite. The paper notes that causal states can be discrete, fractal or continuous. A bounded listener may therefore need a lossy predictive-rate-distortion approximation rather than an exact finite \(\epsilon\)-machine.

## 6. Why it must be so

This gives a rigorous foundation for the Pending problem. The exact lossless merge rule is not “same label,” “same past,” or “same next note”; it is “same conditional distribution over the entire future.” Those equivalence classes are the causal states. The resulting \(\epsilon\)-machine is the minimal unifilar predictive model, so it is recursively updateable by construction.

For the One State, the relevant hierarchy is:

- The process has a source entropy rate \(h_\mu\): how much new information its notes generate per event.
- Its exact predictive model has statistical complexity \(C_\mu\): how much state information is needed on average to forecast the future.
- The listener has a hard memory budget \(C_{hold}\) and a separate processing rate \(c\).
- If the exact predictive state exceeds the listener's budget, predictive rate-distortion compresses it while controlling future-prediction loss.
- If the source information rate \(\lambda h_\mu\) exceeds the service rate \(c\), a processing backlog can grow; the time to fill or drain the buffer depends on the arrival and service processes, not just the ratio \(C_{hold}/c\).

This is the cleanest separation yet between the source's complexity, the listener's memory, and the listener's processing speed. For music, a note grammar could define the causal states directly. The listener's predictive state would preserve the future distributions that matter; the generator could use a separate private state for long-range motifs and form.

The paper also distinguishes forward predictive states from reverse retrodictive states, which can have different statistical complexities. This may matter musically: a cadence can reorganize how the listener understands earlier notes, so retrospective phrase interpretation need not be identical to forward prediction.

**Strongest doubt:** the \(\epsilon\)-machine is a model of statistical prediction, not a measure of beauty or musical success. A real musical source is nonstationary and hierarchical, and its exact causal-state set may be too large or continuous. The theory defines the right memory object and proves that memory and source entropy rate are distinct; it does not derive the numerical values 17 bits or 10 bits/s.
