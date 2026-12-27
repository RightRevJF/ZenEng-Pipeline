# IDEA_recursive_predictive_state_must_be_continuation_consistent

## 1. Source and how much was read

- Pengbin Feng and Chunlei Meng, “Recursive Memory for Prediction and Generation” (arXiv:2611.13760, 10 Nov 2026 preprint). I read the full paper, including the observer and generation theorems, predictor-quantization converse, private-state construction, moving-window result, and discussion of open questions. Source: https://arxiv.org/abs/2611.13760
- Sarah E. Marzen and James P. Crutchfield, “Predictive Rate-Distortion for Infinite-Order Markov Processes” (2016), previously read in full, especially the predictive KL distortion and lossy causal-state construction.
- I compared the results with the proposed predictive compression of Pending in `IDEA_pending_as_predictive_state_not_reading_count.md`.

## 2. The idea in three plain sentences

A static compressed state is not enough: the listener must be able to update it after the next note without recovering the discarded history. Two readings that predict the same next note may still predict different two-note futures, so one-step predictive equivalence can merge states that must remain distinct for continuation. The right bounded-memory object is a recursively updateable predictive state whose future-note-and-cut predictions remain within a stated distortion at every update.

## 3. One formula

The actual design problem is to find a finite state and update map

\[
\boxed{
Z_{t+1}=F_t(Z_t,X_{t+1}),
\qquad
\sup_t\;
\mathbb E\!
\left[
D_{\mathrm{KL}}
\left(
P(Y_{t+1:\infty}\mid\mathcal H_t)
\,\Vert\,
\widehat P(Y_{t+1:\infty}\mid Z_t)
\right)
\right]
\le D,
}
\]

where (Y) includes the future note events and future cut decisions. The state budget is (lceil\log_2|\mathcal Z|\rceil) bits. This is a proposed recursive predictive-rate-distortion problem; the 2026 paper proves a finite recursive observer for positive HMMs, but does not prove this exact music-specific objective.

For generation, the loss must also be accumulated over the emitted sequence. The KL chain rule shows why a small one-step error can become a large total-sequence error.

## 4. A made-up example, worked by hand

Consider two candidate readings, A and B.

- Both predict the next note as C or G with probability 1/2 each.
- Under A, C is followed by E and G is followed by F.
- Under B, C is followed by F and G is followed by E.

At the one-note horizon, A and B are identical: both predict C/G at 50/50. A compressor that preserves only the next-note distribution merges them into one state.

At the two-note horizon, they are completely different:

| Reading | Two-note futures |
|---|---|
| A | CE or GF |
| B | CF or GE |

If the listener hears C, it must know whether to predict E or F next. If it discarded the A/B distinction, it cannot update correctly. The two readings were one-step equivalent but not continuation-equivalent.

Now change the example so A and B predict the same distribution over every future sequence of notes and cuts. Then they can be merged exactly for this listener's task. The right equivalence relation is equality of future behavior, not equality of the next-note distribution alone and not identity of the past reading.

## 5. What this says the listener and generator cannot do

They cannot use a one-step mixture as a complete memory state unless it is sufficient to update after every possible next note. The mixture (P(N_{t+1}\mid\mathcal H_t)) answers one query; it may not retain the information needed for (P(N_{t+2:\infty}\mid\mathcal H_t)).

They cannot assume that a static rate-distortion optimum is recursively attainable. Feng and Meng explicitly identify continuation consistency as an open problem: a quantizer that is optimal for the current predictor may discard distinctions needed by later updates. Their observer construction works for positive HMMs because Bayesian filtering contracts rounding errors; that condition may fail for a hierarchical musical grammar.

They cannot assume the observer and generator need the same state. An observer updates on real incoming notes; a generator updates on its own sampled notes. For the positive two-state HMM class, the paper proves horizon-independent observer memory of order log(1/ε), but deterministic visible-state generation under total sequence error needs order log(T/ε). A private hidden state removes that horizon term, at the cost of counting the private state as memory.

They cannot treat time as free without saying where it comes from. The paper allows update maps to depend on time index t, but says a stored phase counter costs memory. An internal musical beat phase must therefore be counted unless an external clock supplies it.

## 6. Why it must be so

The previous predictive-equivalence proposal needs one refinement. Merge readings only when they induce the same distribution over the future that matters, not merely the same next-note distribution. If exact equivalence is too strict, use predictive rate-distortion over future note-and-cut sequences, with an explicit distortion tolerance, and require the compressed state to update recursively.

This gives a hierarchy of memory questions:

1. **Exact reading identity:** (log_2 N) bits, as in the count-based Pending proposal.
2. **One-step predictive state:** preserve only the next-note distribution; often much smaller, but may not be updateable.
3. **Continuation-consistent predictive state:** preserve enough of the future distribution to update after new notes arrive; this is the actual listener problem.
4. **Recursive generator state:** preserve coherence as the engine emits its own notes; total sequence error can require more precision with song length unless a private latent state is maintained.

For the music project, the listener should have a compressed observer state that updates from heard notes; the generator should have a separate private state for motif, section, harmonic trajectory and any other long-range plan. The four listener processes remain carryover, preparation, processing and commitment. The generator's private plan is not part of the listener's Pending count.

**Strongest doubt:** the positive-HMM contraction theorem is not a theorem about hierarchical musical structure. We do not yet know whether the predictive distributions generated by music occupy a low-dimensional, contractive family or whether recursive compression can preserve both phrase cuts and long-range motif relations within 17 bits. The continuation-consistent problem is now stated more accurately, but its music-specific solution remains open.
