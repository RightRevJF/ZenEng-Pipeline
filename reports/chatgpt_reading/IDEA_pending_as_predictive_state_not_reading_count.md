# IDEA_pending_as_predictive_state_not_reading_count

## 1. Source and how much was read

- `reports/research_vectors/DOUBT_BOUNDED_research_vectors.md` on `main`: the full proposal to bound Pending by log₂(number of readings held), including its million-reading counterexample to Shannon entropy.
- `reports/formulas/THE_ONE_STATE.md` on `main`: sections defining Open, Kept, Pending, the cut posterior, and the decision not to add next-note entropy as a second cut-evidence term.
- Sarah E. Marzen and James P. Crutchfield, “Predictive Rate-Distortion for Infinite-Order Markov Processes” (2016): full paper previously read, especially predictive KL distortion and lossy causal states. Source: https://redwood.berkeley.edu/wp-content/uploads/2018/01/marzen2016predictive.pdf
- Roy Fox and Naftali Tishby, “Bounded Planning in Passive POMDPs” (2012): full paper previously read, especially finite internal state and separate memory/sensory information-rate constraints. Source: https://icml.cc/2012/papers/864.pdf
- Hanqi Zhou, David G. Nagy, Peter Dayan and Charley M. Wu, “Path-dependent program induction under resource constraints explains human sequence learning” (2026 preprint): full paper and supplement previously read, especially global/local libraries and explicit memory/search constraints. Source: https://charleywu.github.io/downloads/zhou2026pathdependent.pdf
- Hansen et al. (2021), “Predictive Uncertainty Underlies Auditory Boundary Perception”: full paper read, especially the distinction between next-note entropy and realized information content.

## 2. The idea in three plain sentences

The count-based proposal is right if the listener must preserve the exact identity of every candidate reading: (N) readings require up to log₂N bits. But a predictive listener need not distinguish readings that make the same predictions about future notes and cuts; those readings can be merged without loss for that task. Pending should therefore be bounded by the compressed predictive state—exact predictive equivalence when possible, predictive rate-distortion when not—not automatically by the raw number of readings.

## 3. One formula

Let (R) be the latent reading, (mathcal H) the heard history, and (Y) the future that matters to the listener (future note events and future cut decisions). A compressed state (Z) should preserve the conditional distribution of (Y) given (R) and (mathcal H). The predictive rate needed to keep expected distortion at most (D) is

\[
\boxed{
R_{\mathrm{pred}}(D\mid\mathcal H)
=
\min_{q(z\mid r,\mathcal H)}
I(R;Z\mid\mathcal H)
\quad\text{s.t.}\quad
\mathbb E\!\left[
D_{\mathrm{KL}}
\big(
P(Y\mid R,\mathcal H)
\,\Vert\,
\widehat P(Y\mid Z,\mathcal H)
\big)
\right]
\le D.
}
\]

For exact one-step prediction, the mixture is simply
(P(n\mid\mathcal H)=\sum_rP(r\mid\mathcal H)P(n\mid r,\mathcal H)).
The relevant predictive distinction between readings is (I(R;N\mid\mathcal H)), not raw (H(R\mid\mathcal H)) alone. For a recursively updated listener, (Y) must include a future sequence and future cuts, not just the next note.

## 4. A made-up example, worked by hand

Suppose the listener has 1,048,576 candidate readings. The count-based measure charges 20 bits because it must identify one exact reading.

**Case A: all readings predict the same future.** Every reading predicts the same next-note distribution and the same future cut distribution. The listener can merge all 1,048,576 readings into one predictive class. For the task of predicting those futures, the compressed predictive cost is zero bits of reading identity. The raw count charges 20 bits for distinctions that change nothing the listener can foretell.

**Case B: two predictive classes.** Half the readings predict C next; half predict G next. The mixture is 50/50. One bit distinguishes the two predictive classes. The listener need not retain the identities of the individual readings inside each class.

**Case C: a tiny-probability class.** Suppose 99% of readings predict C and 1% predict G. An exact predictor must preserve the 1% possibility. A rate-distortion listener may merge it if the tolerated expected predictive loss allows that; the cost is explicit and bounded by (D), rather than silently pretending the possibility was never present.

The count-based measure is appropriate for exact enumeration. Predictive rate-distortion is appropriate when the listener's job is to preserve what the possibilities imply for future notes and cuts.

## 5. What this says the listener cannot do

It cannot claim that predictive equivalence solves every memory problem. Two readings may make the same next-note prediction but diverge after three notes; they can be merged for one-step prediction but not for a longer horizon. The state must preserve the future sequence and cut distribution needed for recursive updates. This is why a one-step mixture is not by itself a complete listener.

It cannot use rate-distortion without declaring the distortion. KL divergence is one defensible measure for future probability distributions, but the horizon, weighting of rare futures, and tolerated loss (D) are substantive choices. A small-probability reading may be safely merged for one task and dangerously important for another.

It cannot claim that this derives the 17-bit budget or 10-bit/s service rate. It supplies a better definition of what the finite state should preserve. The bit budget and update-rate guarantee still need independent support. Nor should next-note entropy be added as a second cut-likelihood term if the cut posterior already contains that evidence. It can instead be retained as a separate preparation/dwell variable, as Hansen et al.'s result suggests: next-note entropy is not the same random variable as entropy over cut locations.

## 6. Why it must be so

The task is not to keep a museum catalogue of every possible interpretation. It is to retain enough state to predict what comes next and to decide where units end. If two readings imply the same future distribution, distinguishing them has no predictive value. If they imply different futures, the listener must preserve that difference, but it may preserve it approximately according to its probability and the cost of a wrong forecast.

This offers a principled alternative to both extremes in the current draft. Shannon entropy of the cut posterior does not bound the number of readings; log₂N bounds exact enumeration but can spend 20 bits on a million readings that all predict alike. Predictive rate-distortion asks the right question: how many bits are needed to preserve the future distinctions that matter, at a declared level of predictive loss?

It also clarifies the four processes the listener should keep separate:

1. **Carryover:** Kept units and compressed knowledge from the past.
2. **Open processing:** the actual code load of notes not yet consolidated.
3. **Preparation:** the next-event predictive distribution, its entropy, and the body's task-dependent readiness; this changes dwell and resource demand, not automatically the cut likelihood.
4. **Commitment:** the posterior over candidate cuts and the rule for settling one.

Pending is the uncertain cut/readings state that must be compressed to serve these processes; it is not identical to preparation entropy. This distinction resolves the apparent conflict between “entropy double-counts the cut” and Hansen et al.'s independent entropy effect: do not count next-note entropy twice as boundary evidence, but do allow it to affect preparation and processing time.

**Strongest doubt:** a rate-distortion state that preserves future note and cut distributions may be much harder to construct recursively than the equation makes it look. The finite-state compression could erase a low-probability interpretation that later becomes decisive. The result is a better definition of the memory problem, not yet a solution to it.
