# IDEA: sequential rate-distortion separates memory from perception

## 1. Source and how much I read

- **Roy Fox and Naftali Tishby, “Bounded Planning in Passive POMDPs” (ICML, 2012).** I read the abstract, the introduction's explicit distinction between memory and sensory constraints, the full information-rate formulation, the one-step variational principle, the sequential rate-distortion recursion, the simulations and the conclusion. I did not reproduce every proof or algorithmic detail.
  - Open PDF: https://royf.org/pub/pdf/Fox2012Bounded.pdf
- **Pascal Poupart and Craig Boutilier, “Bounded Finite State Controllers” (NeurIPS, 2003).** I read the full paper. It represents policies with a bounded number of stochastic finite-state nodes and studies how to improve a controller without allowing its size to grow.
  - https://proceedings.neurips.cc/paper/2003/file/4c5bcfec8584af0d967f1ab10179ca4b-Paper.pdf
- **Christopher A. Sims, “Implications of Rational Inattention” (2003).** I read the full paper in the previous round. It supplies the single finite-capacity information-flow model against which Fox and Tishby's two-channel model can be compared.
  - https://doi.org/10.1016/S0304-3932(03)00029-1

## 2. The idea in three plain sentences

A bounded listener can be modelled as updating a finite memory state (M_t) from both its previous memory (M_{t-1}) and the new observation (O_t). Fox and Tishby distinguish the information rate used to carry old information forward from the rate used to encode new sensory information. This is a much closer formal match to a tank-and-pipe picture than rational inattention alone, although the two rates are information-theoretic limits, not literal physical tank volume and pipe speed.

## 3. One formula

\[
\begin{gathered}
M_t\in\mathcal M,\qquad H(M_t)\le\log_2|\mathcal M|,\\
I(M_{t-1};M_t\mid O_t)\le R_M,\qquad
I(O_t;M_t\mid M_{t-1})\le R_S,\\
I(M_{t-1},O_t;M_t)\le R_M+R_S.
\end{gathered}
\]

The finite set (mathcal M) bounds the number of memory states. (R_M) limits how much information from the previous memory survives into the new one, while (R_S) limits how much new sensory information is incorporated. The final inequality is the combined information-rate bound. These are the paper's distinct memory and sensory channels, expressed in bits per step.

## 4. One made-up example worked by hand

Suppose the listener's old memory is one fair bit: 0 means “the phrase was continuing,” and 1 means “a new phrase had begun.” A new note arrives as another independent fair bit, and the listener's new memory can still hold only one bit.

There are four equally likely pairs of old-memory/new-note values: 00, 01, 10 and 11. If the update simply copies the old memory, then the new memory preserves 1 bit about (M_{t-1}) and 0 bits about (O_t): the memory channel is used, the sensory channel is not. If the update instead copies the new note, the new memory preserves 0 bits about (M_{t-1}) and 1 bit about (O_t): the sensory channel is used, the old information is discarded. A one-bit state cannot preserve both independent bits exactly, because that would require four distinct states, or 2 bits. The listener must therefore decide what to retain and what to overwrite; a distortion or predictive-loss measure determines which loss is least costly.

## 5. What it says that the listener cannot

This is the first paper I have found that explicitly writes down the two routes we have been trying to distinguish. The memory channel carries information from the previous internal state into the next state; the sensory channel carries information from the new observation into that next state. Both can be limited independently, and the optimal update trades these constraints against the external distortion caused by having an imperfect memory.

It also makes the distinction sharper than “17 bits in the tank and 10 bits per second through the pipe.” The size of the memory alphabet (|\mathcal M|) is a third, separate parameter: it bounds how many internal states are possible. (R_M) is not the number of bits the tank can hold; it is the rate at which old information can be preserved across updates. (R_S) is not necessarily the physical note-arrival rate; it is the rate at which information from the current observation is incorporated. A finite-state controller, as in Poupart and Boutilier, gives a direct implementation of the finite memory alphabet, with each node representing one possible internal state.

For the music project, a plausible mapping is:
- hidden world state (W_t): the phrase, harmonic, rhythmic and bodily situation that the listener is trying to track;
- observation (O_t): the newly heard note or acoustic event;
- memory state (M_t): the listener's compressed working representation;
- distortion (d(W_t,M_t)): the cost of losing information needed to predict or respond to the continuation.

This is a framework, not yet a musical theory. Fox and Tishby's paper studies passive POMDPs, where actions do not change the world state; it does not explain active bodily preparation or phrase closure. It also assumes the transition model and distortion function are given. The project still has to derive a defensible distortion from note sequences and test whether the resulting memory policy predicts human listening.

## 6. Why it must be so

The old memory and the new observation are two different sources of information entering the next memory state. Conditional mutual information measures what the new memory retains from one source after accounting for the other. Limiting (I(M_{t-1};M_t\mid O_t)) limits the carryover of old information; limiting (I(O_t;M_t\mid M_{t-1})) limits the encoding of the new observation. A finite (mathcal M) separately limits the number of distinct states the listener can occupy. The paper combines these information costs with expected distortion and derives a sequential rate-distortion problem.

The important correction is that the mathematics does not force these limits to be numerically equal, nor does it reduce them to one scalar. It gives a principled reason to model them as distinct constraints and a method for finding the best update under each. It also shows that what should be retained depends on future consequences: information that is useful now but discarded at the next step may not be worth encoding.

**Strongest doubt:** this is almost exactly the architecture we need, but it may still be a general-purpose engineering formulation rather than a law of biological listening. The decisive test is whether a note-derived distortion function, with no hand-coded musical preferences, produces the observed allocation of attention, memory and phrase-boundary judgments.
