# IDEA_pending_is_not_free_memory

## 1. Source and how much was read

Ryan Prescott Adams and David J. C. MacKay, “Bayesian Online Changepoint Detection,” 2007. I read the complete paper, including its exact run-length recursion, conjugate sufficient statistics, computational-cost section and discussion. Source: https://arxiv.org/abs/0710.3742

Matias Altamirano, François-Xavier Briol and Jeremias Knoblauch, “Robust and Scalable Bayesian Online Changepoint Detection,” *Proceedings of ICML* 202 (2023). I read the paper's account of the run-length posterior, its exact recursion, and its discussion of pruning and computational complexity. Source: https://proceedings.mlr.press/v202/altamirano23a.html

I read sections 2, 3 and 6 of `reports/formulas/THE_ONE_STATE.md` on `main`. No repository files on `main` were changed, and no music corpus or test material was used.

## 2. The idea in three plain sentences

THE ONE STATE says its state includes the cut probability at every unsettled gap, but its 17-bit limit excludes Pending, the uncertainty over those cuts. Pending is an entropy value, not a substitute for the full probability distribution that must be retained to know which gap is most likely. Exact Bayesian online changepoint detection likewise carries a posterior over every possible current run length, whose support grows with the sequence; keeping only a bounded approximation requires an explicit pruning or compression rule.

## 3. One formula

In Bayesian online changepoint detection, the current run length has posterior

\[
P(r_t\mid x_{1:t}),\qquad r_t\in\{0,1,\ldots,t\}.
\]

The exact update is

\[
P(r_t,x_{1:t})
=\sum_{r_{t-1}=0}^{t-1}
P(r_t\mid r_{t-1})
P(x_t\mid r_{t-1},x_t^{(r)})
P(r_{t-1},x_{1:t-1}).
\]

The number of possible run lengths therefore grows with (t). Adams and MacKay state that exact space and time complexity per step are linear in the number of observations so far; discarding posterior tail mass below a threshold gives constant average complexity under their stated conditions, but worst-case complexity remains linear.

## 4. A made-up example, worked by hand

Suppose three gaps in a made-up four-note sequence remain possible phrase endings. The posterior over the three candidate gaps is

\[
p=(0.5,0.3,0.2).
\]

Its uncertainty is

\[
H(p)=-\sum_i p_i\log_2p_i\approx1.485\text{ bits}.
\]

Now reverse the order:

\[
q=(0.2,0.3,0.5).
\]

It has exactly the same entropy, 1.485 bits, but a different most probable boundary: the first gap under (p), the third under (q). Thus the scalar Pending cannot tell the listener which cut is currently most likely. It is a summary of uncertainty, not a sufficient representation of the cut probabilities.

For (t) notes there are (t-1) candidate gaps at one level. If the listener really holds a separate posterior probability for each gap, its state must preserve enough information to distinguish those possibilities. In the exact run-length model the analogous posterior has (t+1) entries. The number of hypotheses is not capped by a 17-bit bound that applies only to Open.

## 5. What this says the listener cannot do

It cannot simultaneously claim to hold the exact posterior over all unsettled cuts and claim that its entire present is bounded by 17 bits, unless it explains how that posterior is represented and charged to memory. Calling its entropy Pending does not make the probability vector costless. A single entropy number cannot reconstruct the posterior or identify the most likely gap.

It also cannot borrow the exactness of Bayesian online changepoint detection while omitting its growing run-length state. Adams and MacKay's exact algorithm tracks the posterior over all possible current run lengths and the sufficient statistics associated with them. They explicitly propose truncating low-probability tails to reduce average computation; that is an approximation rule, and the discarded posterior mass is the price being paid.

This is not a proof that every possible phrase model needs linearly growing memory. A special model may have a compact sufficient statistic or finite-state filter. It is a proof that the current page's stated exact vector of gap probabilities is not made finite merely by naming its entropy.

## 6. Why it must be so

For three or more candidate gaps, entropy is many-to-one: permutations of the same probabilities have identical entropy while assigning the highest probability to different gaps. Therefore no decision rule that needs the identity of the most likely gap can recover that identity from Pending alone.

The online changepoint literature makes the computational consequence explicit. Exact inference maintains a posterior over a growing set of run-length hypotheses; bounded computation requires pruning, approximation, or a model with a genuinely smaller sufficient state. The project must choose one of these and state its cost.

**Strongest doubt:** the listener's different readings may share structure that compresses the cut posterior far more efficiently than a generic changepoint model. The page has not yet given a proof of such a compression, nor a bound on the predictive loss it introduces. Until it does, Pending cannot be treated as free while the listener is called finite-memory.
