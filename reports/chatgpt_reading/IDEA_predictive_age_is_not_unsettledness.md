# IDEA_predictive_age_is_not_unsettledness

## 1. Source and how much was read

Roy D. Yates, Yin Sun, D. Richard Brown III, Sanjit K. Kaul, Eytan Modiano and Sennur Ulukus, “Age of Information: An Introduction and Survey,” *IEEE Journal on Selected Areas in Communications* 39(5), 2021, DOI: 10.1109/JSAC.2021.3065072. I read the definition of age, the information-theoretic freshness measures, the conditions under which age is monotone with predictive information, the elementary queue results, and the packet-management discussion. Source: https://user.eng.umd.edu/~ulukus/papers/journal/aoi-survey.pdf

George Kesidis, Takis Konstantopoulos and Michael Zazanis, “Age of Information for Small Buffer Systems,” 2021. I read the complete short note, including its finite-buffer, last-in-first-out example. Source: https://arxiv.org/abs/2106.08473

I also read sections 1, 3, 5 and 6 of `reports/formulas/THE_ONE_STATE.md` on `main`, without changing it.

## 2. The idea in three plain sentences

Age-of-information is the time since the newest successfully received update was generated; it is not the time a question has remained unresolved. Age can stand in for lost predictive information only under extra assumptions, notably a stationary Markov source and sampling times independent of that source. THE ONE STATE's 1.7 seconds is therefore not a settling theorem: its 17-bit bound applies to Open, while its 10-bit/s bound applies to growth of Kept, and Pending is explicitly outside the first bound.

## 3. One formula

For a stationary Markov source (X_t), with source-independent sampling, the survey gives the information-theoretic freshness identity

\[
I(X_t;W^t)=I(X_t;X_{t-\Delta(t)}),
\]

where \(\Delta(t)=t-u(t)\) is the age of the newest delivered sample. The right side is non-increasing in age; equivalently, \(H(X_t\mid W^t)\) is non-decreasing in age. The survey explicitly warns that this monotonic relation need not hold if the source is not Markov or if sampling times are chosen using causal knowledge of the source.

For the music listener, the directly relevant quantity is instead predictive uncertainty, for example

\[
D_t=H(N_{t+1}\mid S(t)),
\]

or the corresponding conditional entropy of a longer future. This is the project's loss-of-foretelling measure. It is a function of what the current state predicts, not merely of how long ago a note arrived.

## 4. A made-up example, worked by hand

Take a listener with a 17-bit state and an input stream arriving at 10 bits per second.

**System A: a rolling raw-history buffer.** The state is a 17-cell circular buffer. Every arriving bit replaces the oldest bit. With a continuous input of 10 bits/s, each raw bit remains in the buffer for exactly \(17/10=1.7\) seconds. Here the ratio is a genuine retention time because the 17 bits and 10 bits/s refer to the same conserved objects, every bit is admitted, and the eviction rule is FIFO/circular replacement.

**System B: a predictive summary.** The state uses one of its 17 bits to retain the parity of every input bit: on each arrival, it updates \(p\leftarrow p\oplus x\). It processes the same 10 bits/s, but the parity summary is never evicted; it can remain in the state indefinitely. If the future question depends on that parity, the one-bit summary remains predictive even though none of the individual input bits is retained.

Both systems obey the same capacity and intake limits. One has a 1.7-second raw-item residence time; the other has an indefinitely retained statistic. Thus capacity and intake alone do not determine the lifetime of a retained predictive state.

Now apply the definitions in THE ONE STATE. Its 17 bits bound the dearest Open among readings; Pending is outside that bound. Its rate \(c\) limits the growth of Kept. These are not the occupancy and throughput of the same conserved stream. Dividing 17 by 10 produces seconds dimensionally, but it does not produce a residence-time theorem for this listener.

## 5. What this says the listener cannot do

The listener cannot infer a universal settling deadline from \(C=17\) and \(c=10\) alone. To get \(T=C/c\), one must add a model in which the same unit-size information items fill the same store at the stated admitted rate and are removed under a specified discipline. Little's law gives a mean residence time when its flow and occupancy assumptions hold; it does not by itself give a hard deadline for every item.

Nor can the listener use ordinary age as a substitute for predictive distortion without proving the relevant Markov and exogenous-sampling assumptions. Musical boundaries are inferred from the notes themselves; the sampling/cut process is therefore not automatically independent of the source. A long-held question may be predictive and unresolved; a recently heard note may already be useless. Age and uncertainty can move independently.

The age-of-information literature does offer a useful design analogy: finite buffers can improve freshness by dropping or replacing stale updates rather than preserving every arrival. But this is a policy choice, not a theorem that a musical question must settle after 1.7 seconds.

## 6. Why it must be so

The two constructed systems are a counterexample to any universal function \(T=f(C,c)\) that claims to give the lifetime of every retained predictive object. They share the same \(C\) and \(c\), yet one retains each raw bit for 1.7 seconds and the other retains a sufficient one-bit summary indefinitely. The difference is the representation and eviction rule, neither of which is fixed by capacity and intake.

The project's ratio can become a meaningful timescale only after the model says exactly what is flowing, what occupies the 17 bits, whether Pending counts, what c measures, and how an item is evicted or a doubt is settled. In the current definitions, the bounds concern different quantities, so the ratio is a dimensional coincidence rather than a derived musical clock.

**Strongest doubt:** parity is a deliberately simple sufficient statistic, not a plausible model of melodic memory. It proves the non-implication, but it does not tell us which statistic a human listener retains or when a phrase boundary should be committed.
