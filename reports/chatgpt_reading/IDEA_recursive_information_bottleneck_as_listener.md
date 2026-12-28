# IDEA: recursive information bottleneck as the finite listener

**28 Dec 2026, 13:15 ET.** Deep reading of whether a listener can learn, online, which distinctions in its current state are worth keeping. The candidate is the Recursive Information Bottleneck (RIB): a state-update rule that maximizes information about future notes while charging for the information written into the new state.

## 1. Sources and how much I read

- **Still, “Information Bottleneck Approach to Predictive Inference” (Entropy 2014, 16, 968–989):** read the full article, especially §§1–2 and 4.2–4.3, equations (27)–(32), and the conclusions. RIB updates the state from the previous state and new input; its finite-horizon, finite-rate form trades predictive power against coding cost. In the asymptotic limit of infinite future horizon and vanishing trade-off parameter, the article argues that RIB recovers causal states and deterministic transitions. The article itself describes the convergence argument as intuitive and refers to earlier work for technical details.
- **Still, Crutchfield and Ellison, “Optimal Causal Inference” (2007 preprint; revised CHAOS 2010):** read the abstract and §§I–III. It derives the static predictive information-bottleneck objective, defines causal states as histories with identical future distributions, and discusses finite-data model-complexity control to avoid overfitting.
- **Still, “Information-theoretic approach to interactive learning” (2007 preprint; EPL 2009):** read the abstract and model statement. It extends predictive compression to recursive dynamics and, in the interactive case, action policies.
- **Marzen and Crutchfield (2016):** read the sections on predictive rate-distortion and the curse of dimensionality. Finite-window clustering can miss long-range structure; finite hidden-state models may have infinitely many exact causal states.
- **Project:** read THE_ONE_STATE sections 3, 6, 9, 10 and 13, plus the recent pages on predictive distinguishability, predictive contraction, quantized recursive state and long-range predictive gain.

## 2. The idea in three plain sentences

At each note, the listener should update a compact state using only its previous state and the new note. It should choose the new state to preserve as much information as possible about future notes, while charging for the information the new state retains from the old state and current input. This gives a recursive rule for merging readings: keep two histories separate only to the extent that their distinction changes the future predictions.

## 3. The objective

Let X_t be the note-event at time t, including the declared dimensions of pitch, duration and silence. Let S_(t−1) be the listener's previous state and S_t its new state after hearing X_t. Let F_t = X_(t+1:t+H) be the next H note-events.

RIB chooses the update channel p(S_t | S_(t−1), X_t) to maximize

    I(S_t ; F_t) − λ I(S_t ; {S_(t−1), X_t}).       (1)

The first term rewards predictive information retained about the future. The second charges for information written into the new state from the previous state and current note. λ controls the trade-off. The update is recursive: no raw earlier history is available except through S_(t−1).

The RIB paper gives the optimal update in a soft-clustering form:

    p(s_t | x_t, s_(t−1))
      ∝ p(s_t) exp( − D_KL[
          P(F_t | x_t, s_(t−1)) || P(F_t | s_t)
        ] / λ ).                                     (2)

Thus a new state is favored when its future distribution resembles the future distribution implied by the old state plus the new note. The listener merges histories by *what they predict*, not by which reading is currently most probable.

### A hard finite-state version

For the project, replace the soft trade-off with an explicit state alphabet:

    maximize   I(S_t ; F_t)
    subject to |S| ≤ 2^C
               S_t is updated only from (S_(t−1), X_t).

This is a finite-state online listener by construction: the register has at most 2^C values. The update table is part of the model and must be charged to long-term model storage if it is learned or stored by the listener. If the update is deterministic, S_t=f(S_(t−1),X_t), then

    I(S_t ; {S_(t−1),X_t}) = H(S_t) ≤ log₂|S| ≤ C.

For a stochastic update, the mutual-information coding cost in (1) can be smaller than H(S_t); a hard register cap |S|≤2^C is still the cleanest way to guarantee at most C bits of state.

This hard-cap formulation is a proposed adaptation. It is not the same as claiming the published RIB algorithm has already solved the project's exact 17-bit rule.

## 4. Made-up example worked by hand

Suppose the local recent context S is identical in two episodes. The remote context M is a one-bit distinction, and the next note X is A or B:

    P(M=0) = P(M=1) = 1/2
    P(X=A | M=0) = 0.9
    P(X=A | M=1) = 0.1.

Without M, the next-note distribution is balanced:

    P(X=A) = 0.5.

The predictive information in retaining M is

    I(X;M) = H_b(0.5) − H_b(0.1)
           = 1 − 0.469
           ≈ 0.531 bits.

A one-bit state that retains M preserves about 0.531 bits of information about the next note. A one-bit marker R that is independent of X preserves zero predictive information. Under a one-bit memory budget, the predictive objective prefers M to R.

Now suppose the recent context S already determines X, so that P(X|S,M)=P(X|S). Then

    I(X;M|S) = 0.

The remote distinction is useless for next-note prediction and can be merged without predictive loss. This is the exact mathematical form of “do not keep a line merely because it happened; keep it if it changes what the listener expects.”

The numbers are made up to illustrate the identity, not measured from music.

## 5. How this connects the current project

**The One State.** Its present rule pays for a reading and keeps Open and Pending separate. It has no fully specified recursive rule that merges two readings because they imply the same future. RIB supplies a candidate for that missing operation. It does not erase the distinction between Open and Pending automatically; that mapping would have to be defined and tested.

**The garden path.** The previous page's predictive-equivalence idea said to merge histories that foretell the same future. RIB turns that static idea into an update rule: after each note, compare the futures implied by (old state, new note), then assign the new state by predictive similarity. This is a principled alternative to dropping the least probable reading.

**Long-range predictive gain.** The proposed gain is a local measurement of I(X_t;M_t|S_t). RIB goes one step further: it chooses a bounded state that retains whichever remote information contributes most to predictions of a future window. It need not keep a motif as a named object; it can keep a compressed predictive consequence.

**Predictive contraction and quantization.** RIB supplies a recursive update and a predictive objective. The contraction pages supply conditions under which a finite-precision implementation can have bounded error. These are complementary: RIB tells the listener what to preserve; contraction tells us when repeated finite-precision updating will not drift without bound.

**Persistent phase and reset phrases.** A deterministic phase or synchronizing motif may be a non-decaying predictive distinction. RIB should preserve it if it changes the future distribution; a finite state cap may force a trade-off. The exact-phase-plus-contracting-remainder architecture is one way to protect such a component.

## 6. The hostile reading: what it does not solve

1. **It needs a source distribution.** RIB estimates predictive distributions from data or from a model. A single finite tune does not uniquely specify its own future distribution. The method is not a way to conjure probabilities from notes without assumptions.
2. **It needs enough data.** The 2014 article warns that small λ and short update blocks can overfit; longer future windows may be needed to capture long-range structure, but finite data make those estimates unstable.
3. **The infinite-horizon theorem is not the finite listener.** In the limit of infinite future horizon and λ→0, RIB is argued to recover exact causal states. Those states may be infinitely many. If the source has more than 2^C predictive causal states, a finite C cap necessarily uses a lossy approximation; if it has no more than 2^C, exact prediction may fit.
4. **The hard cap is an adaptation.** The published objective penalizes mutual-information coding cost. It does not directly prove that the resulting physical register uses at most C worst-case bits. Restricting the state alphabet to 2^C makes that bound explicit, but the resulting constrained optimization and finite-sample algorithm still need specification.
5. **The update table has a cost.** A 2^C-state register does not mean the transition table is free. The model's parameters, event alphabet, future decoder and any learned codebook must be counted as Kept/model storage or supplied as a shared fixed model.
6. **The future horizon H is a choice.** A short horizon rewards local predictability and may discard a motif whose payoff comes much later. An infinite horizon is theoretically clean but cannot be estimated from a short song. A finite horizon ladder should be reported, not concealed.
7. **Prediction is not value.** RIB preserves information useful for predicting the future. It does not prove that listeners value the predicted distinction, that it creates emotion, or that it makes a song great.

## 7. Why it must be so

The listener's only new evidence at time t is the note X_t. Its entire earlier experience is summarized by S_(t−1). Therefore any valid recursive listener must compute S_t from those two variables alone. Among all such updates, the information bottleneck rewards states that distinguish cases with different future distributions and penalizes states that retain distinctions that do not help prediction. The state cap makes the available distinctions finite.

The causal-state limit is the exact endpoint: two histories belong together if and only if they give the same distribution over the entire future. Finite-memory RIB is a lossy, recursively updated approximation to that ideal. This is the strongest candidate so far for a mathematical rule of what a listener should remember.

## 8. The hidden memory bill: the update law itself

A small state register does not make the whole listener small. The update function and future decoder are part of the machine. For a deterministic transition table δ: Q×Σ→Q with K states and an event alphabet of size A, a naive fixed-width encoding costs at most

    L(δ) = K A ceil(log₂ K) bits.

A next-event decoder with one A-way distribution per state, stored to b bits per independent probability, costs approximately

    L(decoder) = K(A−1)b bits.

For a stochastic transition table, the naive cost is much larger:

    L(stochastic δ) = K A (K−1)b bits.

These are simple upper bounds for literal tables; a compact program or shared grammar can encode them more cheaply, but its program length must be counted instead. The online state register may need only ceil(log₂K) bits, while the transition and prediction tables can require thousands or millions of bits.

**Made-up calculation.** With K=4 states, A=3 note-event symbols and deterministic transitions, the table needs 4×3×2=24 bits. If each state's three-way next-event distribution stores two probabilities at 4 bits each, the decoder adds 4×2×4=32 bits. The machine's live state is only 2 bits, but its literal model is 56 bits. This is why the state cap and model-description cost must be kept separate.

A more complete objective for selecting a fixed predictive machine is therefore not just RIB's online coding rate. It must also account for the model code:

    total description = L(update rule, decoder)
                     + L(initial state)
                     + Σ_t −log₂ P(X_t | S_(t−1)).

This is the prequential/MDL form of a recursive predictive description. It charges for the rule, the starting state and the notes not predicted by that rule. RIB helps choose a predictive state update; MDL helps prevent the update table from becoming a free hidden archive. Neither term supplies an aesthetic criterion.

**Strongest doubt.** The objective could create a superb predictor and still create dull music. Predictive relevance is not aesthetic value. RIB may solve the listener's memory and coherence problem, but the engine still needs a separate, non-circular principle for choosing among equally predictive continuations—one that can account for surprise, expressive shape, singability and emotional consequence without simply inserting a human taste score. That is the next unsolved bridge.

**Important budget correction.** The current THE_ONE_STATE value C_hold=17 bits caps the dearest Open reading, with Pending outside the bound. It is not a cap on the entire listener state. The hard C-bit RIB register is a proposed separate architecture or a redesign of the present bounds, not an implementation already shown to fit C_hold.

## Sources

- Still, S. (2014), “Information Bottleneck Approach to Predictive Inference,” *Entropy* 16(2), 968–989, especially §§2 and 4.2–4.3, Eqs. (27)–(32).
- Still, S., Crutchfield, J. P., and Ellison, C. J. (2007/2010), “Optimal Causal Inference: Estimating Stored Information and Approximating Causal Architecture,” especially §§I–III.
- Still, S. (2007/2009), “Information-theoretic approach to interactive learning.”
- Marzen, S. E. and Crutchfield, J. P. (2016), “Predictive Rate-Distortion for Infinite-Order Markov Processes,” *Journal of Statistical Physics* 163, 1312–1338.
