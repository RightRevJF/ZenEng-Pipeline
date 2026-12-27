# IDEA: the sequential probability ratio test and commitment under evidence

## 1. Source and how much I read

- **Abraham Wald, *Sequential Analysis* (1947).** I used the standard sequential probability ratio test (SPRT) formulation through an openly accessible encyclopedic treatment and technical summaries; I did not read Wald's book in full.
- **Encyclopedia of Mathematics, “Sequential probability ratio test.”** I read the entry's definition and stopping-boundary discussion.
- The SPRT is established statistical theory. Treating phrase completion or a listener's commitment as its hypotheses is an extrapolation.

## 2. The idea in three plain sentences

A decision-maker can examine evidence one item at a time instead of fixing the sample size in advance. It keeps a running ratio of how likely the evidence is under two competing explanations. It stops and chooses only when that ratio crosses a boundary set by the tolerated error rates; until then, it keeps listening.

## 3. One formula

\[
\Lambda_n=\prod_{i=1}^{n}
\frac{P(x_i\mid H_1)}{P(x_i\mid H_0)}.
\]

For target false-positive rate \(\alpha\) and false-negative rate \(\beta\), the usual approximate upper and lower boundaries are \(A=(1-\beta)/\alpha\) and \(B=\beta/(1-\alpha)\). Choose (H_1) above (A), choose (H_0) below (B), and continue sampling between them.

## 4. One made-up example worked by hand

Let (H_0) say each event is high with probability 0.5, and (H_1) say it is high with probability 0.8. We observe high, high, then low. The likelihood ratio is \((0.8/0.5)(0.8/0.5)(0.2/0.5)=1.024\), almost exactly neutral. If we set \(\alpha=\beta=0.1\), the boundaries are (A=9) and (B=1/9\approx0.111). Since 1.024 lies between them, the correct SPRT action is not to decide yet: gather another observation.

## 5. What it says that the listener cannot

The current one-state account chooses a cheapest state at each note, but it has no explicit rule for when the evidence is sufficient to stop gathering and commit to one interpretation. SPRT gives a clean account of provisional commitment: keep alternatives alive while the evidence is inconclusive, and stop when the accumulated evidence is strong enough relative to specified error costs. It does not, however, derive the error costs or the two hypotheses from the notes.

## 6. Why it must be so

The likelihood ratio is the factor by which each new observation changes the relative support for two hypotheses; multiplying these factors accumulates evidence without needing a predetermined sample size. A stopping boundary follows only after the decision-maker specifies how costly each kind of error is. Thus the mathematics explains how evidence accumulates and when a stated risk policy says to stop, but it cannot produce the risk policy from the observations alone.

**Strongest doubt:** the boundaries are external. Unless the same bounded-memory principle yields the error costs and the hypotheses, SPRT may describe the mechanics of commitment while leaving its cause untouched.
