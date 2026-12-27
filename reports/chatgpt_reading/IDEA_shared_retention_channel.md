# IDEA: one shared channel for memory, sensing and action

## 1. Source and how much I read

- **Roy Fox and Naftali Tishby, “Minimum-Information LQG Control — Part II: Retentive Controllers” (IEEE Conference on Decision and Control, 2016).** I read the complete main paper, including its retentive-controller model, information-rate derivation, reduction to memoryless control, optimal-solution structure and mechanical-system example. I also read the appendix on retentive directed information and selected supplementary derivations, not every appendix proof.
  - Open paper: https://royf.org/pub/pdf/Fox2016LQG2.pdf
  - arXiv: https://arxiv.org/abs/1606.01947
  - DOI: https://doi.org/10.1109/CDC.2016.7799130
- **Fox and Tishby, “Bounded Planning in Passive POMDPs” (ICML, 2012).** I read the full main argument in the previous round. It gives the contrasting model with separate memory and sensory information-rate constraints.
  - https://royf.org/pub/pdf/Fox2012Bounded.pdf

## 2. The idea in three plain sentences

A retentive controller receives two things at each step: its previous memory state and a new sensory observation, and it produces both an updated memory and an action. Fox and Tishby show that these can be treated as one shared information channel, with a single rate budget covering both the preservation of past information and the encoding of new information. The same framework separates the full perception-action cycle into observation, inference, control and state transition, while allowing separate memory and sensory budgets as a different regime.

## 3. One formula

\[
\mathcal I_t
=I(Z_{t-1},Y_t;Z_t,U_t)
=I(Z_{t-1},Y_t;Z_t)
\le r\;\text{bits per step}.
\]

Here (Z_{t-1}) is the old memory, (Y_t) the new observation, (Z_t) the new memory and (U_t) the action. In their model the action is determined by the updated memory, so the information rate can be written in terms of the memory update. The paper also decomposes the rate into information carried forward from past memory and information added from the observation history. Its shared-channel model is not the only possibility: the authors explicitly note that memory and sensory channels may instead have separate capacities.

## 4. One made-up example worked by hand

Suppose the listener has one old memory bit (Z_{t-1}), and the new note provides one independent observation bit (Y_t). Both are equally likely to be 0 or 1. The listener's internal update channel can carry only one bit per step.

If it sets (Z_t=Z_{t-1}), then the new state carries exactly 1 bit about the old memory and 0 bits about the new note. If it sets (Z_t=Y_t), it carries exactly 1 bit about the new note and 0 bits about the old memory. Either update uses the full one-bit shared budget, but each sacrifices one of the two independent sources. A more sophisticated stochastic update can trade partial retention against partial sensory encoding, but it cannot make two independent bits pass through a one-bit channel without loss.

The important distinction: this one-bit limit is the information the controller can communicate through its internal update on that step. It is not automatically the total number of bits that can remain in a long-lived store.

## 5. What it says that the listener cannot

This is a concrete mathematical way to combine memory, new perception and preparation within one update. The previous memory is not just a passive container: it is read as an input to the next update. The current note is another input. The update writes a new memory state, and that state determines the action. In the four-process vocabulary, the model's causal loop is observation (X\to Y), inference (Y\to Z), control (Z\to U), and state transition (U\to X). The inference/memory update is therefore distinct from the control/preparation stage; it is not all one undifferentiated “carryover.”

This gives two possible mathematical versions of the project's architecture:
- **Shared bottleneck:** one total internal rate budget covers old-memory carryover and new sensory encoding, as in this 2016 model.
- **Separate bottlenecks:** memory carryover and sensory intake each have their own rate budget, as in Fox and Tishby's 2012 model.

Fox and Tishby explicitly discuss the continuum between no memory, shared capacity and unlimited memory, and say that separate memory and sensory capacities can have intermediate relative costs. Thus the literature does not decree that the listener must have one limit or two. It supplies a principled family of models in which that is a testable architectural choice.

The framework also provides a possible home for preparation. The updated memory state is read by the controller that produces the action; preparation can therefore be represented as a current control state, not merely as information carried over from the previous note. In a musical application, that action might be a motor or vocal readiness state that changes what the listener is prepared to do next. But the model does not tell us which preparation a particular phrase requires.

The limits are substantial. The paper's worked theory is linear-Gaussian, time-invariant and quadratic-cost (LQG) control. Its mechanical example is a double mass-spring-damper system, not a biological listener or a musical phrase. The authors also state that the shared channel is one regime among possible separate-channel arrangements. The model therefore gives us an exact architecture to test, not proof that human listening uses it.

## 6. Why it must be so

The update has two information sources and one internal output. By the chain rule for mutual information, the information in the updated memory can be decomposed into what it carries forward from previous memory and what it adds from current and past observations. If those routes share one physical or computational channel, the total information rate is the relevant resource; if they have distinct bottlenecks, separate constraints are required. The authors' reduction makes this precise by treating the memory reader as an additional sensor and the memory writer as an additional actuator, turning a retentive controller into a memoryless controller on an augmented state.

The four stages follow from the causal organization of the perception-action cycle: the world generates observations, the controller updates its internal state, that state produces an action, and the action changes the world. Preparation belongs in the control stage because it is a present action-state that shapes the next transition; it is not identical to remembering what happened before.

**Strongest doubt:** the shared-channel model may be mathematically elegant but physically wrong for a brain with distinct sensory, working-memory and motor pathways. The 2012 two-channel model may be closer to the actual architecture. The next experiment should compare a shared-rate model against separate memory and sensory rates, using the same note-derived distortion and the same number of memory states; otherwise a better fit could simply come from giving one model more adjustable resources.
