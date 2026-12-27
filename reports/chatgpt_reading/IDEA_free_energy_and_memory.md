# IDEA: free energy is a description objective, not a memory limit

## 1. Source and how much I read

- **Karl Friston, “The free-energy principle: a unified brain theory?” (Nature Reviews Neuroscience, 2010).** I read the review's core mathematical explanation, the sections on Bayesian inference, predictive coding, precision/attention, value, action and motor control, and its conclusion. I did not read every cited paper.
  - Open copy: https://www.fil.ion.ucl.ac.uk/~karl/NRN.pdf
- **Karl Friston, Jean Daunizeau and Stefan Kiebel, “Reinforcement Learning or Active Inference?” (PLOS ONE, 2009).** I read the abstract, introduction and the sections explaining the free-energy bound and active inference; I did not work through every derivation and simulation.
  - https://doi.org/10.1371/journal.pone.0006421
- **Karl Friston, Jean Daunizeau, James Kilner and Stefan Kiebel, “Action and behavior: a free-energy formulation” (Biological Cybernetics, 2010).** I read the abstract, formal setup and the motor-control account far enough to establish what role proprioceptive predictions and action play; not the entire paper.
  - https://doi.org/10.1007/s00422-010-0364-z
- **Piotr Litwin and Marcin Miłkowski, “Unification by Fiat: Arrested Development of Predictive Processing” (Cognitive Science, 2020).** I read the full argument, including its analyses of precision, equivocation, post-hoc explanation and its conclusion. This is a critique of predictive processing as a unifying theory, not a proof that every free-energy model is false.
  - https://doi.org/10.1111/cogs.12867
- **Martin Biehl, Felix A. Pollock and Ryota Kanai, “A Technical Critique of Some Parts of the Free Energy Principle” (Entropy, 2021).** I read the main derivation, counterargument and conclusions, but not every appendix. Their criticism targets specific derivations from Markov-blanket dynamics to Bayesian inference; they explicitly say it does not invalidate approaches that assume a free-energy-minimising agent from the outset.
  - https://doi.org/10.3390/e23030293

## 2. The idea in three plain sentences

Free-energy theory gives a common mathematical objective for perception, learning and action: reduce a quantity that balances how well a model explains sensory input against how far its beliefs move from prior expectations. In its standard variational form, that quantity is a description-length-like objective and, with an exact posterior, becomes the surprise of the observations under the model. It does not, by itself, specify a finite memory capacity, a rate at which memories are stored, or a rule tying those two limits together.

## 3. One formula

\[
F[q]=\mathbb E_q[-\ln p(o,z)]+\mathbb E_q[\ln q(z)]
      =-\ln p(o)+D_{\mathrm{KL}}\!\left(q(z)\,\|\,p(z\mid o)\right).
\]

Here (o) is the observation, (z) its hidden cause, (p(o,z)) the generative model, and (q(z)) the listener's approximate belief. The second term is non-negative, so free energy is an upper bound on surprise; when (q) is the exact posterior, the bound is tight. The same expression is often described as **complexity minus accuracy**: the cost of moving away from prior beliefs, less how well the model explains the data.

## 4. One made-up example worked by hand

A listener hears one event, (o), and considers two possible causes, A and B. Its prior gives each cause probability 0.5; the model says (P(o\mid A)=0.9) and (P(o\mid B)=0.1). The evidence is therefore (P(o)=0.5(0.9)+0.5(0.1)=0.5), and the exact posterior is (q(A)=0.9,;q(B)=0.1).

Using natural logarithms, the surprise is (-\ln(0.5)=0.693) nats. With the exact posterior, the KL term is zero, so free energy is also 0.693 nats. If the listener is restricted to the crude belief (q(A)=q(B)=0.5), the KL gap is
\[
\tfrac12\ln(0.5/0.9)+\tfrac12\ln(0.5/0.1)=0.511,
\]
so free energy rises to about 1.204 nats. The extra 0.511 is the cost of an inaccurate internal approximation. Nothing in this calculation says how many other hypotheses the listener can store, how quickly it can store them, or when it must delete one.

## 5. What it says that the listener cannot

The shared listener already has a description-length account of observations, readings and uncertainty. Free energy does not supply a second, deeper universal measure that automatically fixes its memory problem: in the ordinary variational identity, it is the model's negative log evidence plus an inference-gap term. It does add a useful distinction between accuracy and complexity, and it gives a principled place for action: an agent can change its internal beliefs or act so that the next sensory input better matches its predictions.

But the project's present problem is more specific. THE_ONE_STATE has a 17-bit bound on the present and a proposed 10-bit-per-second store rate; the tank-and-pipe proposal makes the present a queue whose contents drain into the store. Free-energy theory supplies no general theorem that these must be one limit, that (C=cT), or that a queue must be FIFO. A restricted family of beliefs (q), a finite neural implementation, or a metabolic/communication bottleneck could add such constraints, but those would be extra model assumptions, not consequences of the free-energy identity.

The body is not absent from the literature. In active inference, action changes sensory input, and motor control can be modelled through prior expectations about proprioceptive sensations; the agent's body and its movement enter the generative model. This offers a serious mathematical home for preparation and movement, but it does not derive the particular bodily state that makes a musical phrase feel complete. That state and its note-driven update would still have to be specified.

The hostile reading also needs two qualifications. Litwin and Miłkowski argue that predictive-processing applications often shift technical terms such as precision into loosely related psychological meanings, and that models are too often compatible with outcomes after the fact rather than compared against alternatives. Biehl, Pollock and Kanai identify specific gaps in one influential derivation from Markov blankets to Bayesian inference; they do not show that variational free energy is mathematically meaningless, nor do they refute a model that explicitly assumes an agent minimises it. The safe conclusion is not “free energy explains everything and predicts nothing,” but “the framework can become so flexible that its applications explain too much unless each generative model, precision, action rule and rival prediction is fixed in advance.”

## 6. Why it must be so

The identity follows from Bayes' rule and the non-negativity of KL divergence: for any chosen approximate belief (q), free energy equals the observation's surprise under the generative model plus the mismatch between (q) and the exact posterior. That mathematical fact explains why minimising free energy can improve an approximate inference scheme. It does not entail a finite store: a probability distribution can have an arbitrarily large or continuous support, and the variational identity places no fixed cap on the number of hypotheses represented. Nor does it entail a processing rate: no time-per-bit term appears in the identity. To get a tank and a pipe, or a single tied capacity and rate, one must add a physical or computational constraint and derive its consequences.

**Strongest doubt:** perhaps a sufficiently explicit embodied generative model, with finite internal states and action-dependent sensory sampling, could derive the relevant capacity and throughput jointly. But that would be a particular model of a creature, not a theorem of free-energy minimisation alone; the literature I read does not supply the missing link.
