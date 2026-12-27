# IDEA_evidence_rate_not_storage_clock

## 1. Source and how much was read

P. Johnson, J. Moriarty and G. Peskir, “Detecting changes in real-time data: a user's guide to optimal detection,” *Philosophical Transactions of the Royal Society A* 375 (2017), article 20160298, DOI: 10.1098/rsta.2016.0298. I read the sequential probability ratio test and Bayesian sequential testing sections, then the change-point detection section covering false-alarm constraints, detection delay, CUSUM and Bayesian quickest detection. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC5514354/

Patrick Hirschler and Thomas M. Cover, “A finite memory test of the irrationality of the parameter of a coin,” *The Annals of Statistics* 3(4) (1975), 939–946. I read the complete paper. Its theorem constructs an eight-state, time-varying finite-memory procedure that makes only finitely many errors almost surely for its specified Bernoulli rationality test. Source: https://isl.stanford.edu/~cover/papers/paper36.pdf

No existing music, corpus, or experimental stimuli were used. The numerical example below is invented.

## 2. The idea in three plain sentences

A phrase boundary can be treated as a sequential decision between two note-generating hypotheses: “the current phrase continues” and “a new phrase has begun.” The listener accumulates the log-likelihood evidence supplied by each subsequent note and commits when that evidence crosses a threshold chosen to control false boundaries and missed boundaries. In the standard independent-observation setting, the expected number of notes required is governed by the KL divergence between the two hypotheses and the error threshold, not by the ratio of memory capacity to intake rate.

## 3. One formula

For two simple hypotheses with observation laws (P_0) (continuation) and (P_1) (new phrase), the log-likelihood ratio after (n) observations is

\[
L_n=\sum_{i=1}^{n}\log_2\frac{P_1(X_i)}{P_0(X_i)}.
\]

Under (P_1), the expected increment per observation is the KL divergence

\[
\mathbb E_1[L_n-L_{n-1}]=D_2(P_1\Vert P_0).
\]

For a one-sided evidence threshold (h), the usual Wald approximation is

\[
\mathbb E_1[\tau]\approx\frac{h}{D_2(P_1\Vert P_0)}.
\]

This approximation assumes the relevant observations are independent and identically distributed under each hypothesis, with known distributions and finite divergence. The sequential probability ratio test gives the optimal expected test length for specified false-alarm and detection probabilities in its simple-hypothesis setting. Change-point detection generalizes the problem when the boundary time is unknown; CUSUM's optimality likewise depends on its stated observation and false-alarm assumptions.

## 4. A made-up example, worked by hand

Suppose each note after a candidate gap yields one of two coarse signs: (L) (a long/closing sign) or (S) (an ordinary continuation sign). These are invented probabilities, not estimates from music:

| Sign | If phrase continues, (P_0) | If new phrase began, (P_1) |
|---|---:|---:|
| (L) | 0.2 | 0.8 |
| (S) | 0.8 | 0.2 |

An (L) contributes \(\log_2(0.8/0.2)=+2\) bits to the evidence for a new phrase. An (S) contributes \(-2\) bits. Use a finite-state test with evidence states \(-6,-4,-2,0,+2,+4,+6\) bits; stop at either boundary. It requires only seven states (three bits of state identity), comfortably below a 17-bit state budget.

This is a symmetric random walk with upward-step probability 0.8 under (P_1), and 0.2 under (P_0). Starting at zero, the probability of reaching the wrong boundary before the right one is exactly \(1/65\) under either hypothesis. Under the true new-phrase hypothesis, the expected number of observations to reach a decision is

\[
\mathbb E_1[\tau]
=\frac{6(64/65)-3}{0.8-0.2}
=\frac{63}{13}
\approx4.85\text{ notes}.
\]

At two notes per second, that is about 2.42 seconds on average. The same seven-state listener, with the same 17-bit capacity and the same maximum input rate, can take a different time if the two note distributions are less distinguishable or if the permitted error probability is smaller. The clock comes from evidence quality and the decision threshold.

## 5. What this says the listener cannot do

It cannot derive a unique settling time from (C=17) and (c=10) alone. Those numbers can constrain whether the evidence statistic fits in memory and whether observations can be processed as quickly as they arrive; they do not determine how much evidence a note supplies.

It also cannot claim this result as a finished musical theorem yet. The simple SPRT assumes two known observation laws and independent observations. Notes in a melody are dependent, phrase boundaries can change the distribution of later notes, and multiple candidate boundaries compete. The CUSUM/change-point literature handles an unknown change time under its own assumptions, but its stopping time is the time enough evidence has accumulated, not necessarily the exact location of the original boundary.

The finite-memory Hirschler–Cover result is a useful existence proof, not a ready-made music model: it shows that a finite-state procedure can keep testing a stream and eventually discriminate certain hypotheses, but its theorem uses a special Bernoulli setting and a time-varying algorithm with access to the observation index.

## 6. Why it must be so

A decision is not forced by the mere passage of time. It is forced when the evidence accumulated under one hypothesis becomes sufficiently less plausible under the other, relative to the allowed error. The KL divergence is the mean rate at which the two hypotheses separate in log-likelihood units; if that divergence is zero, the observations cannot distinguish them and no finite evidence threshold can be reached reliably. If it is large, fewer notes are needed.

This gives the project a candidate replacement for the 1.7-second rule: define the competing phrase models from the note grammar, calculate their note-by-note likelihood ratio, and make the commitment threshold explicit in terms of false-cut and missed-cut costs. The 17-bit present may constrain the finite representation of this statistic; the 10-bit/s intake may constrain update throughput. Neither number supplies the musical evidence or the acceptable error rate.

**Strongest doubt:** the model still needs two note distributions and a principled cost for false cuts versus late cuts. If those are simply chosen to make the listener's output look right, sequential detection only formalizes the choice; it does not explain why the music works.
