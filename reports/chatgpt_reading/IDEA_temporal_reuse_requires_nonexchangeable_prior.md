# IDEA_temporal_reuse_requires_nonexchangeable_prior

## 1. Source and how much was read

David M. Blei and Peter I. Frazier, “Distance Dependent Chinese Restaurant Processes,” *Journal of Machine Learning Research* 12 (2011), 2461–2488. I read the complete paper's model definition, decay functions, sequential formulation, language-model application, inference method, and discussion of empirical sequential modeling. I did not use its text corpora or run its experiments. Source: https://jmlr.org/papers/volume12/blei11a/blei11a.pdf

I also checked Jim Pitman's *Combinatorial Stochastic Processes* (2006), section 3.1, for the exchangeability result behind the ordinary CRP. Source: https://www.stat.berkeley.edu/~aldous/206-Exch/Papers/pitman_CSP.pdf

## 2. The idea in three plain sentences

The One State's count/(N+1) reuse rule is exchangeable: it cares how many times a unit has appeared, not where or when those appearances occurred. That is why it cannot distinguish two recurrence patterns with the same block sizes, such as AABB and ABAB, at the unit-identity prior level. Blei and Frazier's distance-dependent CRP replaces that assumption with a prior that depends on temporal distance, allowing recent and distant recurrences to have different probabilities.

## 3. One formula

In the distance-dependent CRP, each item (i) chooses a link (c_i) to another item (j), with probability proportional to a decay function of their distance, or chooses itself with weight α:

\[
p(c_i=j\mid D,\alpha)\propto
\begin{cases}
f(d_{ij}), & j\ne i,\\
\alpha, & j=i.
\end{cases}
\]

For sequential data, future items are assigned infinite distance, so they cannot be linked. Two items belong to the same cluster if they are connected through the directed links. The paper studies a hard window (f(d)=\mathbf 1[d<a]), an exponential decay (f(d)=e^{-d/a}), and a logistic decay. The window gives zero probability to links beyond its cutoff; exponential decay gives a nonzero tail to every finite distance.

## 4. A made-up example, worked by hand

Consider two made-up unit-identity sequences:

- A A B B
- A B A B

Both have two units, each used twice. Under the One State's ordinary CRP rule, each particular assignment sequence has probability

\[
1\times\frac12\times\frac13\times\frac14=\frac1{24}.
\]

For A A B B, the second A reuses the first unit, B is new, and the second B reuses B. For A B A B, B is new at the second encounter, A is reused at the third, and B is reused at the fourth. The product is the same. The count prior therefore does not distinguish adjacent recurrence from alternating recurrence.

A distance-dependent prior can distinguish them because it gives different weights to links at different temporal distances. A hard window can refuse links beyond a chosen distance; an exponential kernel can make long returns possible but progressively less likely. Which pattern is favored depends on the kernel and the note/unit likelihood, not on distance alone.

## 5. What this says the listener cannot do

It cannot claim that its count-based reuse rule models recency, sequence transitions, or a preference for near returns. Its unit-identity prior is exchangeable. Any order sensitivity must come from the unit contents, cuts, or another term—not from the count/(N+1) rule itself.

It also cannot treat a distance-dependent CRP as a complete finite-memory solution. The exponential kernel still assigns nonzero weight to arbitrarily old items. The hard window bounds the distance of direct links, but connected components can extend through chains, and the model's posterior inference is still over a combinatorial set of link configurations. A window bounds local candidates; it does not automatically bound the total long-term dictionary or prove a bounded online update.

## 6. Why it must be so

The ordinary CRP assigns equal probability to partitions with the same block sizes, regardless of the order of their members. That is the defining consequence of exchangeability. A temporal prior must therefore introduce a variable that changes when the order or spacing changes. The distance-dependent CRP does this explicitly through (d_{ij}) and (f(d_{ij})).

For the One State, this suggests separating two questions. The short-term listener can use a finite temporal window to manage recent open material; the long-term store can retain compressed predictive classes for motifs whose future value survives beyond that window. The first bounds local access; the second needs a predictive rate-distortion budget and an explicit eviction policy. Neither is supplied by the original CRP.

**Strongest doubt:** the distance-dependent CRP is a clustering prior, not a theory of musical syntax or phrase quality. Its temporal decay function is an additional modeling choice, and a hard window may erase long-range returns that are musically essential. It repairs exchangeability, but it does not tell us what the correct musical distance kernel is or how to keep the resulting posterior within 17 bits.
