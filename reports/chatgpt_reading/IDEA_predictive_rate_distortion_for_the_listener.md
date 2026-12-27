# IDEA_predictive_rate_distortion_for_the_listener

## 1. Source and how much was read

Sarah E. Marzen and James P. Crutchfield, “Predictive Rate-Distortion for Infinite-Order Markov Processes,” *Journal of Statistical Physics* 163 (2016), 1312–1338, DOI: 10.1007/s10955-016-1520-1. I read the complete 27-page article: causal states and predictive rate-distortion definitions; the finite-block curse of dimensionality; Lemma 1, Theorem 1 and Corollary 1; the causal-information-bottleneck construction; its examples; and the conclusion and stated limitations. Source: https://redwood.berkeley.edu/wp-content/uploads/2018/01/marzen2016predictive.pdf

The paper assumes a stationary ergodic process over a finite alphabet. Its algorithmic examples use known generative models rather than a song corpus. No music data or tests were used here.

## 2. The idea in three plain sentences

A bounded listener should not spend its memory preserving every detail of the past or every possible parse; it should preserve distinctions that change the probability distribution of the future. Predictive rate-distortion theory gives the minimum average memory rate needed to keep expected predictive loss below a chosen level. Its key theorem says that optimal lossy prediction can be performed by compressing forward-time causal states, and for KL-type distortions the problem can be recast as retaining information about reverse-time causal states.

## 3. One formula

Let \(\overleftarrow X\) be the past, \(\overrightarrow X\) the future, and \(R\) the compressed memory state. With predictive KL distortion,

\[
d(\overleftarrow x,r)
=
D_{KL}\!\left(
P(\overrightarrow X\mid\overleftarrow X=\overleftarrow x)
\;\middle\Vert\;
P(\overrightarrow X\mid R=r)
\right),
\]

the predictive rate-distortion function is

\[
\boxed{
R(D)=
\min_{P(R\mid\overleftarrow X):\;\mathbb E[d]\le D}
I(R;\overleftarrow X)
}.
\]

For this distortion, the expected loss is
\(\mathbb E[d]=I(\overleftarrow X;\overrightarrow X\mid R)\): the predictive information in the past that the compressed state fails to retain. At zero distortion the optimal state is the forward-time causal state \(S^+\), with average memory cost \(C_\mu^+=H[S^+]\). Marzen and Crutchfield's Theorem 1 further shows that, for f-divergence distortions such as KL, compressing the past to retain the future is equivalent to compressing \(S^+\) to retain the reverse-time causal state \(S^-\).

## 4. A made-up example, worked by hand

Suppose three possible readings of a short musical passage have prior probabilities 0.4, 0.4 and 0.2. Their predictions for the next note are:

| Reading | Probability of C | Probability of G | Prior |
|---|---:|---:|---:|
| 1 | 0.8 | 0.2 | 0.4 |
| 2 | 0.7 | 0.3 | 0.4 |
| 3 | 0.1 | 0.9 | 0.2 |

If the listener has room for only two predictive states, it should not necessarily preserve the two most probable readings separately. Readings 1 and 2 make similar forecasts, so merge them. Their combined state predicts the next note with the weighted average \((0.75,0.25)\); reading 3 remains its own state and predicts \((0.1,0.9)\).

The merged state's expected one-step KL distortion is

\[
0.4D_{KL}((0.8,0.2)\Vert(0.75,0.25))
+
0.4D_{KL}((0.7,0.3)\Vert(0.75,0.25))
\approx0.00773\text{ bits}.
\]

The two-state code has average rate \(H(0.8,0.2)\approx0.722\) bits. Keeping all three readings separately costs \(H(0.4,0.4,0.2)\approx1.522\) bits and gives zero distortion for this one-step forecast. The compressed listener spends its second state on the large predictive difference between readings 1/2 and 3, not on preserving the distinction between 1 and 2.

This is only a one-step illustration. For music, the relevant distributions should be over whole continuations, or over a clearly specified future horizon, not merely the next pitch.

## 5. What this says the listener cannot do

It cannot use Pending entropy as its only account of uncertainty and assume that this tells it what to retain. Two posterior distributions can have the same entropy while implying different future-note distributions; conversely, two distinct readings can be merged with almost no predictive loss if their future distributions are close. The correct compression target is predictive difference, not raw difference between readings.

It also cannot claim that the 17-bit bound is an optimal memory allocation without specifying a predictive distortion target. If the bound is a worst-case 17-bit state, the machine has at most \(2^{17}\) labels; predictive rate-distortion supplies the average-rate lower curve, while a finite-state construction is needed to show that the curve can actually be maintained recursively. The 2016 paper's rate-distortion problem is static; the 2026 Feng–Meng preprint shows that recursively maintaining and generating from a compressed state can add a horizon-dependent cost.

The method requires a model of the process. Marzen and Crutchfield explicitly warn that finite past/future sequence clustering can badly underestimate predictive information for long-range processes, even for simple finite-HMM examples. Their causal-state reformulation avoids that particular sequence-space problem when a suitable predictive model is available, but it does not create the model from nothing.

## 6. Why it must be so

If two pasts induce exactly the same conditional distribution over every future, no prediction task can distinguish them. Any memory that stores their difference is carrying information that is irrelevant to prediction. Forward-time causal states are precisely the equivalence classes of pasts under equality of their future distributions; lossy causal states merge classes whose predictive consequences are sufficiently similar.

This suggests a principled replacement for “keep the cheapest reading” when the present is bounded: keep the compressed predictive state that minimizes expected future KL loss at the allowed memory rate. In symbols, the 17-bit design target would be \(D^*(17)=\inf\{D:R(D)\le17\}\), subject to converting the average-rate representation into a genuinely bounded, recursively updated machine. The 2026 recursive-memory result supplies the warning that this last step is not automatic.

**Strongest doubt:** the future distribution of a whole musical composition is not yet specified by the project, and a single song is not automatically a stationary ergodic sample from a fixed process. The rate-distortion curve is therefore a precise mathematical target, not yet a number we can calculate for music. The CIB optimization is also nonconvex; the authors note that their numerical procedure can find local rather than global optima. Finally, the paper itself flags a measure-theoretic gap in its handling of semi-infinite pasts and futures, suggesting finite-time limits as the route to full rigor.
