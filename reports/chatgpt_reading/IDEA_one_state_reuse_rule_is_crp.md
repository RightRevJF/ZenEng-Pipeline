# IDEA_one_state_reuse_rule_is_crp

## 1. Source and how much was read

Jim Pitman, *Combinatorial Stochastic Processes*, Lecture Notes in Mathematics 1875 (Springer, 2006), section 3.1, “The Chinese Restaurant Process,” including the sequential construction, the independent new-table indicators and the resulting asymptotics. Source: https://www.stat.berkeley.edu/~aldous/206-Exch/Papers/pitman_CSP.pdf

I compared that rule with section 1 and sections 6 and 13 of `reports/formulas/THE_ONE_STATE.md` on `main`. No files on `main` were changed.

## 2. The idea in three plain sentences

The One State's rule for reusing a unit is exactly the classical Chinese Restaurant Process rule with concentration parameter one: an existing unit is chosen in proportion to its count, and a new unit is created with probability (1/(N+1)). Under that process the number of distinct units grows like the harmonic number (H_N\sim\log N), so the store grows without bound even though new units become progressively rarer. The rule is exchangeable and has no recency decay, which explains why the current page predicts no fall-off in the value of a stored unit with distance.

## 3. One formula

At a fixed level, after (N) unit encounters, the rule is

\[
P(\text{reuse unit }i)=\frac{n_i}{N+1},
\qquad
P(\text{new unit})=\frac{1}{N+1}.
\]

This is the classical CRP with α=0, θ=1 in Pitman's parameterization. Its number of distinct units is

\[
K_N=\sum_{j=1}^{N} Z_j,
\qquad Z_j\text{ independent Bernoulli}(1/j),
\]

so

\[
\mathbb E[K_N]=H_N=\sum_{j=1}^{N}\frac1j
\sim\ln N+\gamma.
\]

## 4. A made-up example, worked by hand

Take one level of the listener and suppose every new unit costs an average of ℓ bits to store. After 1,000 unit encounters, the expected number of distinct units is

\[
H_{1000}\approx7.485.
\]

After 1,000,000 encounters it is

\[
H_{1,000,000}\approx14.393.
\]

The number of new units grows very slowly, but it does not stop growing. If unit encounters arrive at a steady rate (r) per second and average new-unit description length remains ℓ bits, the expected store size is approximately \(\ell(\ln(rt)+\gamma)\), and its derivative is approximately \(\ell/t\) bits per second. That is a declining expected growth rate, not a fixed 10-bit/s flow. The exact bit growth depends on the actual code length of each new unit; ℓ is only a made-up constant for this calculation.

## 5. What this says the listener cannot do

It cannot treat its unit dictionary as a finite store under this rule. The expected number of stored unit identities diverges, even though it grows only logarithmically in the number of encounters. The 17-bit Open bound does not cap this dictionary, and the rate cap (c) does not specify which old units are discarded when the store reaches any total capacity.

It also cannot infer recency from the CRP reuse probabilities. Two units with the same count have the same reuse probability regardless of how long ago either was last encountered. This is exchangeability: the partition probability depends on block sizes, not the temporal order of the encounters. The full One State is not wholly exchangeable, because its parts, cuts and note order matter; the exchangeability applies to this unit-identity assignment component.

The current section 13 finding—no fall in the value of a stored unit with distance—is therefore not an incidental numerical result. It is consistent with the prior that the page chose. If the model needs human-like forgetting or a finite store, it needs a separate age/eviction rule and must price the predictive loss caused by that rule.

## 6. Why it must be so

The probability of a new unit at encounter (N+1) is (1/(N+1)), but the sum of those probabilities over an unbounded sequence diverges: \(\sum_{j=1}^{\infty}1/j=\infty\). Hence new units continue to appear indefinitely, with an expected count growing as \(\ln N\). A fixed total-memory system cannot keep every distinct unit and its identity forever.

The result sharpens the memory architecture question. The current rule defines an open-ended long-term dictionary, not a bounded total memory. One can preserve that as an external store with an explicit growth budget (c), but then it needs an eviction rule once any finite capacity is reached. Or one can compress the dictionary into predictive classes using the rate-distortion criterion from the previous page. Either choice changes the model and must be charged by its effect on future-note prediction.

**Strongest doubt:** the CRP identification is exact for the unit-identity/count rule at a fixed level, not for the whole hierarchical model with transformations, cuts and note content. The average ℓ-bit calculation assumes a stable mean description length for new units. The theorem establishes unbounded growth in the number of distinct units; it does not by itself quantify the full store's bit growth or prove that a particular musical unit should be retained.
