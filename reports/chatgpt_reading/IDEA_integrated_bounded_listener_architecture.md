# IDEA_integrated_bounded_listener_architecture

## 1. Source and how much was read

This is a synthesis proposal, not a theorem already contained in the current model. Its ingredients are:

- `reports/formulas/THE_ONE_STATE.md` on `main`, especially its Open/Kept/Pending definitions and its unit-reuse rule.
- Sarah E. Marzen and James P. Crutchfield, “Predictive Rate-Distortion for Infinite-Order Markov Processes” (2016), especially predictive KL distortion and lossy causal states: https://redwood.berkeley.edu/wp-content/uploads/2018/01/marzen2016predictive.pdf
- Pengbin Feng and Chunlei Meng, “Recursive Memory for Prediction and Generation” (2026 preprint), especially the conditional-risk decomposition and the observer/generator distinction: https://arxiv.org/abs/2611.13760
- P. Johnson, J. Moriarty and G. Peskir, “Detecting Changes in Real-Time Data” (2017), especially sequential likelihood-ratio tests: https://pmc.ncbi.nlm.nih.gov/articles/PMC5514354/
- Jean-Yves Le Boudec and Patrick Thiran, *Network Calculus* (2001/2022), Chapter 1, especially service curves and delay bounds: https://leboudec.github.io/netcal/latex/netCalBook.pdf
- Jim Pitman, *Combinatorial Stochastic Processes* (2006), section 3.1, and Blei & Frazier (2011) on distance-dependent CRPs, for the reuse-prior issue.

No music corpus, build, or test was used.

## 2. The idea in three plain sentences

A candidate bounded listener has one global predictive state, a work queue that consolidates new note information into long-term memory, and a separate evidence accumulator for deciding phrase boundaries. Predictive rate-distortion decides which distinctions among readings deserve the scarce state bits; network calculus controls when the queue has drained; sequential likelihood evidence decides whether a cut is justified. Long-term motif reuse must be temporally sensitive and predictively compressed rather than an unbounded exchangeable CRP dictionary.

## 3. One formula

Let (Z_i) be the single global compressed predictive state, (B_i) the queue of new code load not yet consolidated, (ell_{i+1}) the new note's code load, (Delta_i) the time until the next note, and (L_i) the log-likelihood evidence for “phrase ended here” over “phrase continues.” The operational proposal is

\[
\boxed{
B_{i+1}=\max(0,B_i+\ell_{i+1}-c\Delta_i),
\qquad
\text{commit at }i\iff B_i=0\text{ and }L_i\ge h.
}
\]

The predictive state (Z_i) must include the compressed uncertainty over all candidate readings, not one 17-bit Open buffer per reading. Its compression objective is expected future-note KL loss under a 17-bit state budget. The queue's (c) is a guaranteed service rate, not merely a maximum permitted growth rate. The evidence threshold (h) is set by the tolerated false-cut risk.

## 4. A made-up example, worked by hand

Suppose all candidate readings are first compressed into one global 17-bit present. Four chunks of new material have code lengths 5, 4, 4 and 4 bits. They arrive together, giving a 17-bit queue. A work-conserving encoder is guaranteed to process 10 bits/s.

- After 1.0 second of a held note or silence, 10 bits have been consolidated and 7 bits remain.
- After 1.7 seconds, all 17 bits have been consolidated and the queue is empty.
- If the log-likelihood evidence for a phrase boundary is still below (h), the listener does not commit merely because the queue is empty.
- If the queue is empty and the evidence has crossed (h), it can commit the boundary.

This separates three events that the current model risks conflating: the listener has enough time to encode the material; its finite state has compressed the competing readings; and the notes provide sufficient evidence for a cut. A long note or silence can provide the first condition without guaranteeing the third.

## 5. What this says the listener cannot do

It cannot use the present 17-bit statement unchanged. The current bound is on the dearest Open among readings, not the aggregate state. A single 10-bit/s service rate needs one shared queue or a specified scheduler and a bound on all reading queues. The global 17-bit state must include whatever compressed representation of Pending is needed to predict the future.

It cannot use (c) as an upper bound and infer a maximum drain time. The queue needs a guaranteed lower service curve, and the note-information arrivals need a bounded arrival curve. If the sustained arrival rate exceeds (c), backlog grows without bound.

It cannot treat queue clearance as proof of phrase closure. The queue says the current information has been consolidated; the likelihood test says whether the notes support a boundary. Nor can it retain an unlimited CRP dictionary and claim finite total memory. The long-term store needs a finite capacity, predictive compression, and an eviction or replacement rule.

Finally, it cannot yet claim this architecture writes great music. It supplies a coherent memory and decision mechanism; the note-generating law and the definition of musical success remain to be established.

## 6. Why it must be so

The three mathematical problems are distinct. Predictive rate-distortion says which differences in past histories can be merged with the least damage to future predictions. Network calculus says how long a bounded burst of work takes to clear under a guaranteed service rate. Sequential detection says when the accumulated note evidence is sufficient to distinguish a boundary from continuation. None of these quantities can substitute for the others.

The 1.7 seconds now has a precise possible meaning: the worst-case time to consolidate a full 17-bit global queue at 10 guaranteed bits/s, in the absence of additional arrivals or competing work. It is not the lifetime of a memory, not a universal settling deadline, and not a direct measure of musical phrase length. The phrase can be committed only when both the work queue and the evidence test permit it.

**Strongest doubt:** this architecture still assumes that the One State's code lengths can be interpreted as queued work, that the predictive state can be compressed into 17 bits without unacceptable future-prediction loss, and that a 10-bit/s guaranteed service rate exists. Those are three unproved assumptions. The model needs to derive or justify each from its own note grammar before this can count as a solution.
