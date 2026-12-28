# IDEA: finite-state predictive rate-distortion is the exact listener design problem

**28 Dec 2026, 13:18 ET.** This makes the hard-cap version of RIB precise. Rather than choosing a distance kernel or dropping the least probable reading, define the listener as a finite-state transducer and choose the transducer that loses the least information about the future.

## 1. Sources and how much I read

- **Still, Crutchfield and Ellison, “Optimal Causal Inference” (2007 preprint; revised 2010):** read §§I–III. The paper derives the predictive information bottleneck, identifies causal states as the minimal sufficient predictive partition, and describes a finite-data correction for model overfitting.
- **Still, “Information Bottleneck Approach to Predictive Inference” (2014):** read §§2 and 4.2–4.3. RIB adds recursive state updates to the static predictive information bottleneck.
- **Marzen and Crutchfield (2016), “Predictive Rate-Distortion for Infinite-Order Markov Processes”:** read §§1–4. It expresses predictive distortion as lost information about the future and warns that finite-window past/future clustering can miss long-range structure.
- **Project:** read the current finite-listener, RIB, predictive contraction, quantization and one-state pages.

## 2. The idea in three plain sentences

Give the listener K possible internal states and require it to update from only its previous state and the new note. Among all such finite-state listeners, choose the one that loses the least information about the future. This is the exact mathematical version of keeping only distinctions that change what comes next, with no hand-picked forgetting kernel and no “drop the least probable reading” rule.

## 3. The constrained optimization

Let:
- X_t be the note-event, over a finite declared alphabet Σ;
- H_t be the complete note history through t;
- F_t = X_(t+1:t+H) be the next H note-events;
- S_t be the listener's internal state;
- U: Q×Σ→Q be its deterministic update function, so S_t=U(S_(t−1),X_t);
- |Q|≤K be the hard state cap, with K≤2^C.

For a known source distribution P over possible note sequences, define the predictive distortion of a machine U:

    D_H(U) = E[ D_KL(
        P(F_t | H_t) || P(F_t | S_t)
    ) ].

Choose

    U* = argmin_U D_H(U)
    subject to |Q| ≤ 2^C
              S_t = U(S_(t−1), X_t).

Because S_t is a deterministic function of H_t, the expected KL distortion is exactly

    D_H(U) = I(H_t ; F_t | S_t).                 (1)

**Proof.** Expand the expectation:

    E[ log P(F_t|H_t) / P(F_t|S_t) ].

Since S_t is determined by H_t, P(F_t|H_t,S_t)=P(F_t|H_t). The expectation is therefore the conditional mutual information I(H_t;F_t|S_t). ∎

Equation (1) says exactly how much predictive information the finite state has thrown away. If two histories imply the same future distribution, merging them costs zero. If they imply different futures, merging them incurs a positive KL cost. The state budget determines how many predictive distinctions can survive.

### The recursive consistency condition is essential

It is not enough to cluster all histories by similar future distributions once and then call each cluster a state. The partition must support a deterministic update: if histories h₁ and h₂ share state s, then after the same next note x they must lead to the same next state U(s,x). Exact causal-state equivalence has this property. If P(F|h₁)=P(F|h₂) for every future F, then for any x with positive probability the conditional future laws after h₁x and h₂x are also equal, by Bayes' rule. Thus exact predictive equivalence is a right congruence and defines a unifilar state machine.

Approximate clusters need not be a right congruence. Two histories can have similar future distributions now but, after the same note, fall into different clusters. The hard optimization must therefore search over recursively consistent update rules U, not merely perform static k-means on future distributions. This is one reason RIB is relevant: it constrains the encoding to be updated from the previous state and current note.


For finite Σ, finite H and fixed K, there are finitely many deterministic update tables U. If P is known, the minimum exists. This is an exact mathematical design problem, even though finding the minimizing table may be computationally expensive.

### The separate model-code budget

The state cap does not make the transition rule free. A literal deterministic table over K states and A=|Σ| note-events costs at most

    L(U) = K A ceil(log₂ K) bits.

The decoder P(F|S), the initial state and any parameters must also be encoded. A fully bounded machine therefore has two distinct budgets:

    online register:   ceil(log₂ K) ≤ C bits
    fixed model code:  L(U, decoder, initial state) ≤ B.

If the transition rule is supplied as a shared fixed program, its description length is still part of the system's total cost; it is not part of the live register. The project's C_hold=17 is only the cap on the dearest Open reading, with Pending outside it. It is not a total-state budget, so this finite-state listener would be a separate architecture unless the current bounds are deliberately redesigned.

## 4. Made-up example worked by hand

There are two equally likely histories, h₀ and h₁. The next note X is A or B:

    P(A | h₀) = 0.9
    P(A | h₁) = 0.1.

**One-state listener.** It must merge h₀ and h₁. Its best forecast is the average:

    P(A | S) = (0.9 + 0.1)/2 = 0.5.

The predictive distortion is

    D = 1/2 D_KL(Ber(0.9) || Ber(0.5))
      + 1/2 D_KL(Ber(0.1) || Ber(0.5))
      = 0.531 bits.

**Two-state listener.** It assigns h₀ and h₁ different states. Each state's forecast is exact, so D=0. It uses one bit of state to preserve 0.531 bits of predictive information.

If instead both histories had P(A|h₀)=P(A|h₁)=0.9, merging them would cost exactly zero. The listener would have no predictive reason to keep their identities separate, even if their literal past notes were different.

This is the rule we want: preserve a distinction when it changes the future distribution, not merely because the pasts look different.

## 5. How it relates to RIB and the current one-state model

- **RIB is a way to search for the update rule.** Its soft update groups (old state, new note) pairs according to similarity of their conditional future distributions. The hard-cap objective above replaces the Lagrange penalty with a fixed number of states.
- **Predictive rate-distortion is the static version.** It compresses histories according to future-distribution similarity. The extra condition S_t=U(S_(t−1),X_t) makes the solution a genuine online listener.
- **The current one-state model is not yet this machine.** It keeps readings, Open, Pending and Kept, with C_hold acting only on the dearest Open. Its current merge rule is not a constrained minimization of predictive distortion. This page proposes a distinct finite-state architecture, not a claim that the current builder already implements it.
- **The long-range predictive-gain statistic is a local diagnostic.** It measures whether a remote feature changes next-note prediction beyond local context. The objective here selects the whole compressed state to preserve predictive information over a future window.
- **The distance kernel is no longer needed as a separate rule.** If two histories' futures converge under the source dynamics, their KL distance shrinks and the optimizer has less reason to keep them separate. If a persistent phase continues to affect the future, the optimizer must preserve it or pay the distortion.

## 6. What this does not solve

1. **No source law, no unique answer.** A single finite tune does not define P(F|H). We need a declared distribution over possible note continuations, supplied by a generative grammar or estimated from an adequate set of sequences. Different source laws produce different optimal listeners.
2. **Finite horizon is a choice.** H=1 may miss a motif whose payoff arrives later; H large needs more data. The infinite-future ideal is not directly estimable from one short song.
3. **The machine can be expensive to find.** The number of transition tables grows as K^(K A). Existence of an optimum is not an efficient algorithm.
4. **The model code can dwarf the register.** A tiny state with a huge transition table is not a small total listener. Both budgets must be counted.
5. **A finite state can be wrong gracefully, not perfectly.** If more than K predictive futures must be distinguished, positive distortion is unavoidable. Equation (1) measures the unavoidable loss under the chosen source and horizon.
6. **Prediction is not aesthetic value.** The machine can be an excellent predictor of dull music. It solves a listener-memory problem, not the full question of why a tune is moving, memorable or great.

## 7. Why it must be so

A listener with K states can distinguish at most K internal situations. The histories assigned to one state share one forecast distribution. The best forecast for that state is the conditional average of the futures in its group. The KL loss is precisely the information about the future that was present in the full history but is absent from the compressed state. Minimizing that loss is therefore the exact finite-memory prediction problem.

The recursion condition prevents the solution from cheating by looking up the entire past each time. It forces the listener to carry forward only the state it has already built. The result is a finite-state predictive machine, not an unlimited archive with a small label attached.

**Strongest doubt.** This is a clean mathematical specification of the listener, but it does not derive the source distribution P. If the composer supplies P, the listener may simply be reading the composer's grammar; if P is estimated from a finite corpus, the result inherits that corpus's limitations. The next research challenge is to derive a useful note-only source class and a non-circular generator objective. Even if that succeeds, predictive optimality is not proof of musical greatness.

**No new musical constant.** C and B are explicit resource budgets; K≤2^C; H is the declared prediction horizon. The objective introduces no chosen distance-decay kernel.

## Sources

- Still, S., Crutchfield, J. P., and Ellison, C. J. (2007/2010), “Optimal Causal Inference: Estimating Stored Information and Approximating Causal Architecture,” especially §§I–III.
- Still, S. (2014), “Information Bottleneck Approach to Predictive Inference,” *Entropy* 16(2), 968–989, especially §§2 and 4.2–4.3.
- Marzen, S. E. and Crutchfield, J. P. (2016), “Predictive Rate-Distortion for Infinite-Order Markov Processes,” *Journal of Statistical Physics* 163, 1312–1338.
