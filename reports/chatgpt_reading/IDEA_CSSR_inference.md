# IDEA: CSSR turns causal-state theory into a finite-data experiment

## 1. Source and how much I read

- **Cosma Rohilla Shalizi and Kristina Lisa Shalizi, “Blind Construction of Optimal Nonlinear Recursive Predictors for Discrete Sequences” (UAI, 2004).** I read the complete paper: causal-state construction, CSSR's three phases, statistical tests, computational complexity, convergence assumptions, sample-size limits, simulations and comparisons with variable-length Markov models and cross-validated HMMs.
  - https://arxiv.org/abs/cs/0406011
- **Robert Haslinger, Kristina Lisa Klinkner and Cosma Rohilla Shalizi, “The Computational Structure of Spike Trains” (Neural Computation, 2010).** I read the abstract, introduction, theory and methods, CSSR adaptation, history-length selection and validation procedure. I did not read every experimental result or appendix.
  - https://pmc.ncbi.nlm.nih.gov/articles/PMC2849313/
  - DOI: https://doi.org/10.1162/neco.2009.12-07-678
- **Darmon, “Discrete Information Dynamics with Confidence via the Computational Mechanics Bootstrap” (2020).** I read the introduction, inference setup, bootstrap method, selected simulation results, limitations and conclusions. I did not reproduce all simulation tables.
  - https://pmc.ncbi.nlm.nih.gov/articles/PMC7517337/

## 2. The idea in three plain sentences

Causal State Splitting Reconstruction (CSSR) is a practical algorithm for estimating predictive states from a finite discrete sequence without choosing a hidden-state architecture in advance. It begins with one state and splits histories into different states only when statistical tests show that they predict different next-symbol distributions; it then enforces recursive state transitions. It is a route from note data to an empirical predictive machine, but its exact-recovery guarantees require stationarity-like conditions, finitely many states, enough data and a finite synchronizing history.

## 3. One formula

\[
H_0:\quad
P(X_t\mid h)=P(X_t\mid \widehat S=\widehat\epsilon(h));
\qquad
\text{split the state containing }h\text{ if }H_0\text{ is rejected.}
\]

Here (h) is a finite suffix of the observed history, (widehat S) the current estimated state and (X_t) the next symbol. CSSR tests whether adding that extra piece of history changes the next-symbol distribution. It repeats this for longer suffixes up to a chosen maximum length (L_{\max}), then splits states as needed so that the next state is a deterministic function of the current state and the new symbol.

## 4. One made-up example worked by hand

Suppose we have a binary note encoding and want to test whether the last note alone matters. In a training sequence, consider 20 occasions where the preceding note was 0: the next note is 1 four times and 0 sixteen times. For 20 occasions where the preceding note was 1: the next note is 1 sixteen times and 0 four times.

The estimated next-note probabilities are therefore:
- after 0: (P(1)=4/20=0.2);
- after 1: (P(1)=16/20=0.8).

If we initially put both histories in one state, its pooled estimate is (P(1)=20/40=0.5). The 0.2 and 0.8 conditional estimates differ sharply from that pooled estimate. A Pearson chi-square test on the table (egin{smallmatrix}4&16\\16&4\end{smallmatrix}) gives (chi^2=14.4) with one degree of freedom (approximately (p=0.00015)). At a 0.01 significance level, the one-state hypothesis is rejected, and CSSR splits the histories ending in 0 from those ending in 1. It then checks that each state-symbol pair leads to one unambiguous next state. In this simple first-order process, the result is the two-state machine; in a longer-memory process, CSSR continues testing longer histories.

## 5. What it says that the listener cannot

This supplies a concrete first experiment for the music project. Take a discrete note stream, estimate conditional next-note distributions after different histories, and let CSSR discover which histories need to be distinguished. Unlike a fixed-order Markov model, causal states can group different suffixes together when they make the same predictions; the even process in the CSSR paper is an example where infinitely many suffixes belong to only two causal states. That is exactly the kind of compression a listener needs: preserve predictive distinctions, not a fixed number of recent notes.

There is also a useful biological precedent. Haslinger, Klinkner and Shalizi applied CSSR to binary neural spike trains, reconstructed causal-state models, chose the maximum history length by BIC, culled states cautiously, and checked predictions against held-out or independently generated statistics. They used a separate validation statistic (interspike intervals) that was not used to reconstruct the states. This is a good methodological lesson for music: do not validate a state machine only on the same next-note counts used to build it.

A 2020 follow-up supplies inferential tools. The computational-mechanics bootstrap can generate confidence distributions, intervals and tests for quantities such as entropy rate, excess entropy and statistical complexity from an inferred machine. Its results are not uniformly strong: the paper finds that statistical complexity is harder to estimate, especially for processes with infinitely many causal states, and its Twitter application underperforms for excess entropy and statistical complexity. We should therefore report uncertainty and out-of-sample prediction, not just a single reconstructed state count.

The limitations are central:
- CSSR's convergence proof assumes conditional stationarity, finitely many true causal states, and a finite-length synchronizing suffix for each state. If the maximum history length is too short, the true states cannot be recovered.
- Its complexity grows rapidly with alphabet size and maximum history length. A rich alphabet combining pitch, duration, articulation and harmony can make the state search infeasible; the first experiment should use a small, explicitly defined symbolic alphabet and report sensitivity to that choice.
- A song is not globally stationary. A model fitted across verse, chorus, bridge and cadence may average incompatible regimes. Local or switching causal-state models may be necessary, but their guarantees are not inherited automatically from the stationary CSSR theory.
- CSSR seeks an exact predictive machine under its assumptions. It does not itself impose the desired 17-bit memory limit. A second, explicitly lossy stage is needed to compress the inferred states if their statistical complexity exceeds the available budget.

## 6. Why it must be so

A predictive state is sufficient when knowing it makes the remaining past irrelevant to the next observation. CSSR operationalizes this by testing whether a longer history changes the conditional distribution associated with the current state. If it does, the histories cannot safely remain together; if it does not, keeping them separate would add model complexity without improving the tested prediction. The final recursion step ensures that the state can be updated from the previous state and the new symbol, so the result is an online machine rather than a table of unrelated contexts.

Under the paper's conditions, the probability of assigning histories to the wrong causal-state class goes to zero as the sample length increases; the total-variation error of predicted distributions decreases on the order of (N^{-1/2}) once the states are correct. But this is an asymptotic statement, not a guarantee for a short musical corpus. The maximum suffix length (L_{\max}) and test size \(\alpha\) are practical choices that affect finite-sample errors. The 2020 bootstrap work is important because it starts to quantify those errors rather than pretending the inferred machine is certain.

**Strongest doubt:** CSSR may recover the predictive structure of a stationary note process, but music is deliberately nonstationary and often sparse in the tails. The first serious test should therefore compare CSSR on a stationary synthetic musical process, then on held-out real note sequences, and finally on a deliberately changing sequence. If it cannot distinguish genuine section changes from sampling noise, it is not yet a viable listener model.
