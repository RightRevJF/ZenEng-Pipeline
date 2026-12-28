# IDEA: finite-state predictability is a note-only structural profile

**28 Dec 2026, 13:20 ET.** A complementary route to the source-distribution-dependent predictive-distortion objective: measure how well the actual note sequence can be predicted by the best finite-state machine, chosen retrospectively. This gives a note-only profile of structural predictability, though not an online listener or a measure of greatness.

## 1. Sources and how much I read

- **Feder, Merhav and Gutman, “Universal Prediction of Individual Sequences” (IEEE TIT 1992):** read the complete paper, especially §§II–IV and the finite-state predictability definition. It defines the minimum asymptotic prediction-error fraction achievable by any finite-state predictor for an arbitrary individual binary sequence, then proves universal sequential schemes can attain that value asymptotically. Its Lempel–Ziv-based universal scheme uses growing context and is not itself a fixed-memory listener.
- **Meron and Feder, “Optimal Finite State Universal Coding of Individual Sequences” (DCC 2004):** read the full paper. It studies finite-state predictors for arbitrary individual binary sequences and the redundancy caused by a finite number of states; it also gives the randomized imaginary sliding-window machine.
- **Still, Crutchfield and Ellison (2007/2010):** read the definitions of causal states and predictive information. This gives the probabilistic counterpart, where the source distribution is specified or estimated.
- **Project:** read the finite-state predictive rate-distortion page and the ISW kernel page.

## 2. The idea in three plain sentences

For a finished tune, ask how many next-note errors the best K-state predictor could make if it were allowed to choose its state transitions after seeing the whole tune. This defines a note-only curve of predictability versus memory, without assuming a probability law over possible songs. The curve describes how much structure a finite-state machine can extract, but because the machine is chosen retrospectively, it is a diagnostic benchmark rather than a real-time listener.

## 3. The quantity

For a finite binary sequence x₁…xₙ and a deterministic K-state machine, let g be its next-state function. Let N_g(s,a) count how often the machine is in state s immediately before the next symbol a.

Given g, the best prediction for each state is the majority symbol. Its minimum number of errors is

    E(g;x₁:n) = Σ_s min{N_g(s,0), N_g(s,1)}.

The K-state predictability of the sequence is

    π_K(x₁:n) = (1/n) min_{g∈G_K} E(g;x₁:n),     (1)

where G_K is the finite set of all K-state transition functions. The minimum exists because there are finitely many such functions. A smaller π_K means a K-state machine can predict more of the sequence.

For a finite note-event alphabet Σ, the direct multi-symbol extension is

    π_K(x₁:n) = (1/n) min_{g∈G_K}
                  Σ_s [ N_g(s) − max_(a∈Σ) N_g(s,a) ].

This is the exact minimum classification-error fraction for the best output symbol in each state, once the transition function g is fixed. It requires a declared note-event alphabet: exact pitches, intervals, durations and silence classes produce different answers.

The profile

    Π(x₁:n) = (π₁, π₂, …, π_Kmax)

shows how predictability improves as the state budget grows. A K-state register requires ceil(log₂K) bits.

## 4. Made-up example worked by hand

Take the sequence

    A B A B A B A B.

A two-state machine can predict it perfectly. Let the state mean “the next symbol should be A” or “the next symbol should be B.” After A, move to the B-predicting state; after B, move to the A-predicting state. Then

    π₂(A B A B A B A B) = 0.

A one-state predictor cannot distinguish the two alternating phases. Four A's and four B's occur, so it makes at least four errors:

    π₁ = min(4,4)/8 = 1/2.

The two-state machine gains perfect predictability, but this is not evidence of greatness: the sequence is a bare alternation. The profile measures structure a finite machine can exploit, not the value of that structure.

## 5. What it adds to the other listener ideas

- **Unlike predictive rate-distortion,** π_K does not require a probability distribution over possible tunes. It evaluates the actual finite sequence directly.
- **Unlike the ISW,** it can exploit any K-state transition pattern, not just the recent frequency of one binary event.
- **Unlike RIB,** it does not supply an online state-update algorithm. The best g is chosen with knowledge of the whole sequence, so it is a retrospective lower bound on prediction errors, not a causal listener.
- **Unlike raw compression length,** it measures predictability under a finite-state restriction. Feder, Merhav and Gutman show that finite-state predictability and compressibility are related but not identical.
- **As a benchmark for the engine,** it can show how much predictable structure a song contains at each memory budget. A future engine could be required to achieve a target region of the profile while also satisfying a separate novelty or expressive-shape condition.

## 6. Why it must be so

Once the state transition function is fixed, every position in the sequence is assigned to one of K states. At each state, the best deterministic next-symbol prediction is the most common symbol seen after that state. All other symbols count as errors. Summing those errors and minimizing over the finite set of transition functions gives the best K-state prediction performance for that particular sequence.

The measure is source-free because it does not ask what probability generated the tune. It asks only what a finite machine could have predicted after being shown the entire sequence. The cost of that freedom is that the chosen machine is not available to a listener at the beginning of the tune.

**Strongest doubt.** A retrospective optimizer can overfit a short tune by designing state transitions around its exact pattern. The finite K restriction limits this, but does not eliminate it. The 1992 paper's universal online scheme can asymptotically attain finite-state predictability, but it uses a growing Lempel–Ziv context and therefore does not solve the fixed-memory listener problem. For music, a finite-sample correction or a prequential fixed-state benchmark is needed before π_K can be treated as a reliable score.

**No new musical constant.** K is the declared state count; π_K is computed from the sequence. The note-event alphabet is a modeling convention that must be fixed before comparison.

## Sources

- Feder, M., Merhav, N., and Gutman, M. (1992), “Universal Prediction of Individual Sequences,” *IEEE Transactions on Information Theory* 38(4), 1258–1270, especially §§II–IV.
- Meron, E. and Feder, M. (2004), “Optimal Finite State Universal Coding of Individual Sequences,” *Proceedings of the Data Compression Conference*, pp. 72–81.
- Still, S., Crutchfield, J. P., and Ellison, C. J. (2007/2010), “Optimal Causal Inference: Estimating Stored Information and Approximating Causal Architecture.”
