# IDEA: a finite-state universal predictor derives an exponential kernel—but only for one binary feature

**28 Dec 2026, 13:19 ET.** This is a direct answer to the question whether distance dependence can follow from a finite-state bound rather than be selected. Meron and Feder's imaginary sliding-window machine derives an exponential memory kernel from its number of states and proves a finite-state prediction guarantee for arbitrary binary sequences. The result is real but narrower than line reuse: it tracks one binary event's frequency, not the identity of many returning motifs.

## 1. Sources and how much I read

- **Meron and Feder, “Optimal Finite State Universal Coding of Individual Sequences” (DCC 2004):** read the complete 10-page paper, especially the imaginary sliding-window (ISW) construction, equations (5)–(13), Theorem 1 and the summary. The ISW is a randomized time-invariant finite-state predictor with K+1 states. Its expected probability assignment follows an exponential moving average with decay factor 1−1/K. Theorem 1 proves a squared-error redundancy bound for every binary sequence; the paper also discusses self-information/log-loss, but explicitly says that part of its analysis is not rigorous.
- **Meron and Feder, “Finite-memory Prediction as Well as the Empirical Mean” (IEEE TIT 2014):** read the abstract and the full-text discussion of the finite-state universal predictor. It reports asymptotic regret bounds as a function of state count and shows the trade-off between memory and prediction loss.
- **Feder, Merhav and Gutman, “Universal Prediction of Individual Sequences” (IEEE TIT 1992):** read the complete paper. It defines finite-state predictability for arbitrary individual binary sequences and proves that universal sequential schemes can attain it asymptotically, though the Lempel–Ziv-based construction does not itself have a fixed finite number of states.
- **Project:** compared with the previous Dobrushin page, the finite-state predictive rate-distortion page, and the marked-line proposal.

## 2. The idea in three plain sentences

A K+1-state randomized machine can estimate the recent frequency of a binary event without storing a sliding window. Its expected estimate obeys an exact exponential-memory recurrence whose decay factor is 1−1/K, so the kernel is derived from the state count. This gives a rigorous finite-state forgetting law for a single binary statistic, but not yet a rule for how long each named musical line should be remembered.

## 3. The machine and its derived kernel

Let the machine state be r_t ∈ {0,1,…,K}, and let its probability estimate be p_t=r_t/K. The observed input x_t is binary.

The transition rule is:

- If x_t=1, move from r_t to r_t+1 with probability 1−r_t/K; otherwise stay at r_t.
- If x_t=0, move from r_t to r_t−1 with probability r_t/K; otherwise stay at r_t.

At the endpoints the probabilities make the machine stay within {0,…,K}. A single state register requires ceil(log₂(K+1)) bits.

Taking conditional expectation gives, in both cases,

    E[p_(t+1) | p_t, x_t]
      = (1−1/K) p_t + x_t/K.                     (1)

Iterating,

    E[p_t | x₁,…,x_(t−1)]
      = (1−1/K)^(t−1) p₁
        + (1/K) Σ_(j=1 to t−1)
            (1−1/K)^(t−1−j) x_j.                 (2)

Therefore the weight of an event d steps in the past is

    w_K(d) = (1/K)(1−1/K)^(d−1),  d≥1.           (3)

This is an exponential distance kernel. Its decay factor is not fitted; it is forced by the K+1-state transition rule. Its half-life is

    d_(1/2) = ln(1/2) / ln(1−1/K)
            ≈ K ln 2   for large K.              (4)

The ISW's prediction performance is also analyzed. For squared-error loss, Theorem 1 proves a redundancy bound for every individual binary sequence, relative to the best constant predictor tuned to that sequence. The asymptotic expected redundancy is O(1/K) in the finite-state universal-prediction literature. For log-loss, the 2004 paper gives an upper bound of order O((log K)/K) and a lower bound of order O(1/K), while noting that its detailed log-loss argument is not rigorous.

## 4. Made-up example worked by hand

Take K=3. The machine has four states r=0,1,2,3 and its expected estimate has decay factor

    1−1/K = 2/3.

If the current expected estimate is p_t=1/2 and the next event is x_t=1, then

    E[p_(t+1)] = (2/3)(1/2) + (1/3)(1)
               = 2/3.

If the next event is x_t=0 instead,

    E[p_(t+1)] = (2/3)(1/2) + (1/3)(0)
               = 1/3.

The weights on successive past events are 1/3, 2/9, 4/27, 8/81, … . The half-life is ln(1/2)/ln(2/3) ≈ 1.71 events. The kernel is determined by K=3, not selected by the composer.

For a larger register with K=1024, the half-life is about 710 events. The state register uses 11 bits because 2¹⁰ < 1025 ≤ 2¹¹. The machine can therefore retain a much longer exponential average without retaining an event-by-event history.

## 5. What it says about our distance question

**A qualified yes.** There is a finite-state predictor for which the expected influence of past binary events has an exponential kernel determined by the number of states. This is stronger than merely saying that a Markov transition matrix happens to mix: the ISW is deliberately constructed as a finite-state universal predictor, and its state count fixes its decay.

But it does **not** prove that every finite listener has that kernel. The earlier reset/flip counterexample remains correct: state capacity alone does not determine forgetting. Here the kernel follows from the *particular ISW architecture and its universal-prediction objective*.

It also does **not** give a line-reuse probability:
- The machine tracks one binary feature, such as whether a specified motif occurred, not a list of line identities.
- It compares its prediction to the best constant predictor, not to the best long-range structural model.
- It does not say which motif should be tracked.
- Running one ISW for every motif would multiply the memory cost. A listener with many candidate motifs cannot simply give each one a full K-state register.
- Its kernel is an expectation over the machine's internal randomization. An individual realized state is a random finite-state trajectory, not a literal exponential list of stored line weights.

A possible hybrid is now visible: use a predictive-state bottleneck to decide which motif features deserve any memory, then allocate finite-state ISW counters to the selected features. The number of counters and their K values must fit the same state budget. This is only a candidate architecture; the selection rule and total cost have not been derived.

## 6. Why it must be so

The machine imagines a sliding window of K events but does not store the K old symbols needed to know exactly which symbol leaves. Instead, it replaces the departing symbol with a random draw whose probability is the current estimated fraction of ones. The probability of moving up or down is chosen so that the expected count follows the same update as a true sliding-window average would under that replacement assumption. The expected state therefore obeys the linear recurrence (1), whose solution is the exponential kernel (2)–(3).

The finite number of states is not enough by itself. The particular stochastic transition rule is what produces the kernel. The prediction theorem then shows that this rule is not merely an arbitrary smoother: for the stated binary prediction task it competes with the best constant predictor with a bounded redundancy.

**Strongest doubt.** The ISW's comparison class is too weak for music. A best constant predictor asks only whether the binary event is common or rare; it does not ask whether a motif returns at the right structural moment, in a transformed form, or as a phrase boundary. The kernel may be a useful building block for one selected motif, but the hard problem remains choosing which features to track and allocating a tiny state budget among them. The result is a real derived forgetting law, not the missing universal line-reuse law.

**No new musical constant.** K is the number of intervals in the ISW's K+1-state register; the decay factor and half-life follow from K. No musical decay parameter is chosen.

## Sources

- Meron, E. and Feder, M. (2004), “Optimal Finite State Universal Coding of Individual Sequences,” *Proceedings of the Data Compression Conference*, pp. 72–81, especially §III and Theorem 1.
- Meron, E. and Feder, M. (2014), “Finite-memory Prediction as Well as the Empirical Mean,” *IEEE Transactions on Information Theory* 60(8), 4526–4543.
- Feder, M., Merhav, N. and Gutman, M. (1992), “Universal Prediction of Individual Sequences,” *IEEE Transactions on Information Theory* 38(4), 1258–1270.
