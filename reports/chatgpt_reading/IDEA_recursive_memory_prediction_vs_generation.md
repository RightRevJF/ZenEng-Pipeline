# IDEA_recursive_memory_prediction_vs_generation

## 1. Source and how much was read

Pengbin Feng and Chunlei Meng, “Recursive Memory for Prediction and Generation,” arXiv:2611.13760, submitted 10 November 2026. This is a preprint, not yet a peer-reviewed publication. I read the main text (sections 1–6), the HMM/filter and generation proofs in Appendix A, the moving-window lower and upper bounds in Appendix B, the finite-state constructions in Appendix C, the exact numerical examples in Appendix D where relevant, and the conditional-risk/recursive-consistency proof in Appendix E. I did not rely on the paper's simulated data or run its code. Source: https://arxiv.org/abs/2611.13760

## 2. The idea in three plain sentences

A finite listener that answers questions about the future is not the same machine as a finite writer that generates a future one note at a time. For a known positive hidden Markov source, prediction queries can be answered to fixed accuracy with memory independent of the forecast horizon, while a deterministic generator whose state is determined by its visible outputs can require \(\Theta(\log(T/\varepsilon))\) bits to keep total error below \(\varepsilon\) over \(T\) symbols. A private latent state, or an error budget that is allowed to grow proportionally with the number of notes, removes that horizon dependence under the paper's assumptions.

## 3. One formula

For a stationary finite-alphabet source, let \(\mu\) be the distribution of its true next-symbol predictive probabilities, and let \(D_K(\mu)\) be the minimum squared total-variation quantization error when those predictive distributions are represented by only \(K\) codewords:

\[
D_K(\mu)=\inf_{c_1,\ldots,c_K\in\Delta_A}
\int \min_j d_{TV}(v,c_j)^2\,\mu(dv).
\]

Feng and Meng's general converse for a deterministic-state generator is

\[
\boxed{\varepsilon\;\geq\;2T D_K(\mu)}
\]

when its expected total forward KL error over a length-\(T\) continuation is at most \(\varepsilon\). If \(\mu\) has infinite support, then \(D_K(\mu)>0\) for every finite \(K\), so no fixed finite number of deterministic states can keep total generation error bounded as \(T\to\infty\). In the nondegenerate positive two-hidden-state HMM class, they prove the sharper classification \(b_{gen}(T,\varepsilon)=\Theta(\log_2(T/\varepsilon))\).

The contrasting query result uses filter contraction: a positive HMM's approximate predictive belief can be rounded after every observation, with rounding errors contracted by a factor \(\kappa<1\). The resulting finite-state observer answers every future-event query to fixed log-probability accuracy, uniformly over all horizons.

## 4. A made-up note-symbol example, worked by hand

Imagine a deliberately tiny musical source with two hidden phrase-regimes, 0 and 1. The regime persists with transition matrix

\[
P=\begin{pmatrix}0.8&0.2\\0.2&0.8\end{pmatrix},
\]

and emits a binary note-feature: symbol 1 (say, a particular accent/contour marker) with probability 0.1 in regime 0 and 0.9 in regime 1. These are invented probabilities, not measurements of music.

Let \(u=0.5\) be the listener's current probability of regime 1. After hearing symbol 1, Bayes' rule makes the probability of regime 1 equal to 0.9; after the regime transition, the next predictive belief is \(0.2+0.6(0.9)=0.74\). After hearing symbol 0, the corresponding belief is \(0.2+0.6(0.1)=0.26\). The next-symbol probabilities are therefore 0.692 after a 1 and 0.308 after a 0.

A query observer can retain a rounded version of \(u\) and answer questions such as “what is the probability of at least one marker in the next \(T\) notes?” The positive transition matrix contracts belief errors, so the same fixed-size observer can answer that query for arbitrarily large \(T\) at the stated accuracy.

A deterministic writer has a harder job. It emits a note, updates its state from that emitted note, emits another, and repeats. Any small error in the next-note distribution is paid again at the next step; the KL chain rule adds these errors across the continuation. In the paper's own two-regime numerical example, at total error tolerance 0.1 and horizon 10,000, the query observer uses 29 reachable states (5 bits), while the deterministic generator constructions use 3,139 reachable states (12 bits) for uniform word error and 183 states (8 bits) for total KL. Those counts belong to their specific toy HMM, not to music in general.

## 5. What this says the listener cannot do

The listener cannot use one undifferentiated “17-bit present” claim for both understanding and composing. It must specify whether it is (a) answering a future-event query, (b) generating a complete continuation, or (c) maintaining a statistic whose old inputs later expire. Those tasks have different memory laws.

It also cannot infer a universal time limit from \(C/c\). The preprint's theorems are in bits of retained state and number of observations, not bits per second; they do not supply a throughput law for \(c=10\) bits/s. To translate note-horizon \(T\) into seconds, the note arrival/generation rate must be separately specified. For a fixed per-note error allowance, the paper obtains horizon-independent memory; for a fixed total song-level error allowance, deterministic generation can require growing memory.

The paper's private-state construction offers another route: retain a latent regime drawn from the current belief and generate from that private state. Under its HMM assumptions, this avoids the accumulated horizon cost. A musical analogue would retain a private phrase/section intention while emitting the visible notes, rather than trying to reconstruct the whole intention from the emitted notes alone.

## 6. Why it must be so

For query prediction, the retained belief is only rounded once per observation; positive transition dynamics contract the discrepancy, and the geometric series of rounding errors remains bounded. For deterministic generation, each output becomes part of the next input state. A finite state can represent only \(K\) distinct next-note distributions at a given step; if the true predictive distributions vary continuously, each step incurs a nonzero quantization loss, and the KL chain rule sums that loss over \(T\) steps.

This gives a task-specific answer to the original capacity/rate question. There is no universal storage-capacity/intake-rate clock. But there are rigorous memory-versus-horizon-versus-loss laws once the task and the predictive geometry of the source are specified. The most promising architecture suggested by this result is a compact predictive observer plus a retained private generative plan, with an explicit per-note or total-song loss budget.

**Strongest doubt:** the theorem assumes a known source, and the sharp logarithmic classification assumes a positive two-state HMM. Real music has hierarchical, long-range, rhythmically structured dependencies; no proof yet shows that its predictive laws have the geometry or contraction properties required here. The paper offers a rigorous architecture and loss accounting, not a theorem that its outputs are beautiful or musically effective.
