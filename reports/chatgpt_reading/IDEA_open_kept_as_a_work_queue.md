# IDEA_open_kept_as_a_work_queue

## 1. Source and how much was read

This is a proposed reinterpretation of the current `THE_ONE_STATE.md`, not a claim that the current definitions already imply it. I compared its Open/Kept/Pending definitions with Jean-Yves Le Boudec and Patrick Thiran, *Network Calculus: A Theory of Deterministic Queuing Systems for the Internet*, Chapter 1, especially the backlog definition, the service-curve definition, Lemma 1.2.2 and Theorems 1.4.1–1.4.2. Source: https://leboudec.github.io/netcal/latex/netCalBook.pdf

I also used the previously read predictive-rate-distortion and recursive-memory results to distinguish queue clearing from resolving uncertainty. No tests or builds were run.

## 2. The idea in three plain sentences

A plausible physical interpretation is to treat Open as a queue of unprocessed code bits and Kept as the output of a work-conserving encoder that processes that same information at a guaranteed rate (c). The queue backlog evolves as new note information arrives and processing time elapses; a long held note or silence supplies time for the queue to drain. Under this interpretation, (C/c) is the maximum drain time of a full queue, while a cut is committed only when the queue is clear and the independent predictive evidence for that boundary is strong enough.

## 3. One formula

Let (B_i) be the Open backlog just after note (i), (ell_{i+1}) the new code load introduced by the next note, and (Delta_i) the time until that note arrives. If the encoder processes at rate (c) whenever the queue is nonempty, then

\[
\boxed{
B_{i+1}=\max\{0,\ B_i+\ell_{i+1}-c\Delta_i\}.
}
\]

The queue is stable only if the long-run information arrival rate is below the guaranteed service rate. With no new arrivals during a held note or silence of duration (d),

\[
B_{\mathrm{after}}=\max(0,B_{\mathrm{before}}-cd).
\]

Thus a full 17-bit queue drains in 1.7 seconds only if the service guarantee really is 10 bits/s and no competing work or new arrivals intervene.

## 4. A made-up example, worked by hand

Suppose four chunks of new unit information have code lengths 5, 4, 4 and 4 bits. They arrive together, so Open contains 17 bits. The encoder is guaranteed to process 10 bits/s whenever Open is nonempty. A held note or rest with no new information arriving gives:

| Quiet time elapsed | Bits processed | Open backlog |
|---:|---:|---:|
| 0.0 s | 0 | 17 |
| 0.5 s | 5 | 12 |
| 1.0 s | 10 | 7 |
| 1.5 s | 15 | 2 |
| 1.7 s | 17 | 0 |

If the quiet interval lasts only 1.0 second, seven bits remain open. If it lasts 1.7 seconds, the entire burst has been transferred to Kept. If the four chunks instead arrive over time, service occurs between arrivals and the backlog can be smaller; the recurrence above computes it exactly.

A candidate commit rule would therefore be: commit a phrase boundary only when (a) Open has drained to zero and (b) the posterior odds for that cut have crossed the chosen evidence threshold. The long note/rest supplies processing time; it is not, by itself, proof that a phrase has ended.

## 5. What this says the listener cannot do

It cannot keep the phrase-boundary decision and the queue-clearance decision identical. The queue tells the listener whether the current unprocessed material has been consolidated into Kept. The sequential likelihood test tells it whether the notes support a boundary. One can be ready while the other is not.

It cannot use (c) as a mere maximum allowed write rate and still claim a maximum drain time. The encoder must be work-conserving and guaranteed to provide at least (c) bits/s while backlog exists. The arrival process must also be bounded; if new information arrives persistently faster than (c), Open eventually overflows.

There is also a global-capacity problem: the current 17-bit bound is the dearest Open among readings, not the sum of Open backlogs across readings. If there are M candidate readings with separate queues, a shared service rate c sees aggregate backlog Σ_r B_r, not max_r B_r. The 1.7-second bound therefore applies only if one reading is active at a time or if 17 bits is redefined as the total shared backlog; otherwise a scheduling rule and a bound on the number/aggregate weight of readings are required.\n\nIt also cannot ignore Pending. If Pending is a probability distribution over possible cuts and influences future predictions, its representation must be included in the state budget or compressed with a stated predictive-loss bound. Clearing the Open queue does not automatically erase the uncertainty over readings.

## 6. Why it must be so

Network calculus defines backlog as cumulative arrivals minus cumulative departures. A service curve lower-bounds cumulative departures, and an arrival curve upper-bounds cumulative arrivals. The delay theorem bounds the horizontal distance between these curves. With a burst of (C) bits and constant guaranteed service (c), that horizontal distance is (C/c). This is exactly where the 1.7 seconds comes from—and exactly which assumptions make it valid.

This gives the One State a possible operational mechanism for its long-note and silence signs. A sustained note creates a period with no new note onsets, during which the encoder can finish storing the current open material. The listener can then settle the segmentation if the predictive evidence also favors a cut. The same mechanism handles four chunks of information and a 10-bit/s service rate without inventing a separate time constant.

**Strongest doubt:** the current page does not yet define ℓ_i as actual queued work, nor prove that Kept grows at a guaranteed service rate rather than merely being capped at that rate. It also bounds the dearest Open per reading rather than the aggregate queue across all readings. The code length of a stored unit may differ from the Open load because encoding can compress or reorganize the notes. This queue is a concrete candidate mechanism to test on paper, not yet a theorem about human listening.
