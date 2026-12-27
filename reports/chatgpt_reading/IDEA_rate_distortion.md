# IDEA: rate-distortion and the price of distinctions

## 1. Source and how much I read

- **Shannon, “Coding Theorems for a Discrete Source with a Fidelity Criterion” (1959).** I used the standard rate-distortion formulation and checked its role against the Stanford Encyclopedia of Philosophy's information-theory discussion. This was a partial reading of the secondary treatment, not a claim to have read Shannon's full paper.
- **Gershman, “The rational analysis of memory” (review/article).** I read the abstract and the relevant discussion of rational memory and resource constraints, not the whole article.
- This page reports the established rate-distortion idea. Its possible application to the project's listener is my extrapolation.

## 2. The idea in three plain sentences

A mind with limited room cannot preserve every difference in what it encounters. It must choose which differences are worth keeping, and rate-distortion theory states the best achievable trade-off between memory used and error tolerated. The theory does not itself tell us which musical or predictive differences matter most; that depends on the chosen measure of error.

## 3. One formula

\[
R(D)=\min_{p(m\mid x):\;\mathbb E[d(X,\hat X(M))]\le D} I(X;M).
\]

Here, (X) is what arrives, (M) is the compressed memory, (d) is the cost of reconstructing it incorrectly, and (D) is the allowed average distortion. (R(D)) is the least information the memory must retain to keep expected distortion at or below (D).

## 4. One made-up example worked by hand

Suppose the next event can be one of four equally likely futures: A, B, C or D. A memory with four distinct labels can preserve all four, requiring 2 bits because \(\log_2 4=2\). A one-bit memory can preserve only two labels, so it must merge some futures; if it groups A with B and C with D, then a decoder that guesses one member of each pair is wrong half the time under a symmetric zero-one error measure. The example shows the forced trade: less memory means more merged distinctions, but it does not tell us whether A/B or A/C is the right pair to merge.

## 5. What it says that the listener cannot

The current one-state listener limits the present's Open load, but it does not price the number of live interpretations as part of that same bound, and it does not specify a general rule for which distinctions to sacrifice. Rate-distortion gives a formal way to state the missing allocation problem: preserve the distinctions whose loss would cause the greatest expected future error. It therefore says more than “keep the shortest description,” but only after a distortion function has been supplied.

## 6. Why it must be so

The result follows from a simple counting fact: a memory with (B) bits can distinguish at most (2^B) memory states. If the world presents more relevant possibilities than that, at least two possibilities must share a state, so some distinctions become unrecoverable. The optimisation in rate-distortion theory chooses the least costly pattern of merging for a specified distortion measure; the mathematics cannot derive that measure from finite capacity alone.

**Strongest doubt:** the distortion function may be the whole problem in disguise. If we choose it to reward the futures we already think music should preserve, rate-distortion will formalise our taste rather than explain it.
