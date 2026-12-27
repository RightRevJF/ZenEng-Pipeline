# IDEA: Bayesian change points and a mind that revises its present

## 1. Source and how much I read

- **Ryan P. Adams and David J. C. MacKay, “Bayesian Online Changepoint Detection” (2007).** I read the paper in full, including its run-length recursion and worked examples.
- The paper is available as an open technical report: https://arxiv.org/abs/0710.3742
- The change-point method is established. Applying its run-length belief to musical phrase or interpretation boundaries is an extrapolation, not a result demonstrated by the paper.

## 2. The idea in three plain sentences

A listener need not decide immediately that a new pattern has begun. It can keep probabilities over how long the current regime has lasted, updating those probabilities as each new observation arrives. A change becomes more likely when the new evidence is less expected under the old regime than under a fresh one.

## 3. One formula

\[
P(r_t,x_{1:t})=
\sum_{r_{t-1}}
P(r_t\mid r_{t-1})\,
P(x_t\mid r_{t-1})\,
P(r_{t-1},x_{1:t-1}).
\]

Here (r_t) is the current run length. The transition term includes a hazard (H(r)), the prior probability that the old regime ends at that step; the observation likelihood says how well the new event fits the old regime.

## 4. One made-up example worked by hand

Suppose the current regime predicts a high event with probability 0.9, while a genuinely new regime predicts high and low equally, at 0.5 each. The next event is low. Under “no change” its likelihood is 0.1; under “change” it is 0.5, so the evidence multiplies the prior odds of change by (0.5/0.1=5). If the prior probability of change at this step was 0.2, the prior odds were (0.2/0.8=0.25); the posterior odds become (1.25), giving posterior change probability (1.25/2.25\approx0.556). The observation moves the belief from 0.2 to about 0.56, but does not force certainty.

## 5. What it says that the listener cannot

The current listener has probabilities over possible cuts, but its cut uncertainty is not bounded and its state does not explicitly represent the age of a currently continuing episode. Change-point detection supplies a principled representation of “how long has this been going on?” and lets evidence redistribute belief between continuation and reset. It also makes the price of a decision visible: the hazard is an input, not something the recursion discovers for free.

## 6. Why it must be so

The cause is sequential inference under two competing generative explanations. If the old regime and a fresh regime assign different probabilities to the observation, Bayes' rule requires the odds to change by their likelihood ratio. The hazard is needed because the same observation can be plausible under both regimes; without a prior rate of change, the model cannot turn relative fit into an absolute probability of a boundary.

**Strongest doubt:** the hazard may simply rename the stopping convention we are trying to derive. A useful listener would need to learn or derive its hazard from the same finite resource and the incoming sequence, rather than receive a separate change-rate constant.
