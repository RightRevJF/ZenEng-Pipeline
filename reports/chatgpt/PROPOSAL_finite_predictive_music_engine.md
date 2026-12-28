# PROPOSAL: a finite predictive graph for listening and composing

**28 Dec 2026, 13:24 ET.** Synthesis of the current reading. The most promising architecture is a finite predictive graph: it compresses histories according to the futures they imply, preserves non-decaying phase, and generates the most varied paths allowed by its graph. Several pieces now have exact mathematics; the derivation of a genuinely musical graph and a non-circular criterion of greatness remain open.

## 1. The object

Let a note-event be

    X_t = (pitch/interval, duration, silence)

over a finite, declared alphabet Σ. No chord names, lyric meanings, genre labels or human ratings are needed to define the event stream. The listener is a finite-state transducer:

    S_t = U(S_(t−1), X_t),      |Q| ≤ K.

Its live register uses at most ceil(log₂K) bits. The update rule U and the future decoder are a separate model description and must be charged to a model-code budget B. The project's C_hold=17 bits caps only the dearest Open reading; Pending lies outside that bound. It is not a total-state budget. A new finite-state listener must either define a new total budget or explicitly map Open, Pending and Kept into the new state.

## 2. How to define what the state should remember

For a declared source distribution P over possible continuations, let H_t be the full note history and F_t the next H note-events. Choose U to minimize

    D_H(U) = E[ D_KL(
        P(F_t | H_t) || P(F_t | S_t)
    ) ]

subject to the finite-state update and state cap. Because S_t is a function of H_t,

    D_H(U) = I(H_t ; F_t | S_t).

This is exactly the predictive information discarded by compression. Histories with identical future distributions merge at zero cost. Histories whose futures differ must either remain separate or pay a measurable distortion. Recursive Information Bottleneck is a candidate method for finding U; the hard state cap makes the online memory limit explicit. The transition rule and decoder still need their own description-length budget. The update constraint is essential: approximate clusters must form a right congruence, so histories merged into one state go to the same next state after the same note. Static clustering by future similarity can fail this condition; the optimizer must search over recursive update rules.

### A note-only empirical source for a finished tune

A suffix automaton can be built from a completed note sequence. It groups substrings by their end-position sets. If occurrences are weighted uniformly, contexts with the same end-position set have exactly the same empirical distribution of future continuations. This gives a note-derived finite predictive graph with at most 2n−1 states for n events.

This source is retrospective: it uses the completed tune to define its own continuation law. It is suitable for self-consistency analysis or for building a seed grammar, not as an independent proof that the same tune is good. For a new tune, a graph learned from earlier material must be frozen before the new notes are scored.

## 3. How the listener should forget

There is no universal distance kernel from state capacity alone. Two one-bit sources can forget immediately or preserve their initial distinction forever.

Three conditional mechanisms are now available:

1. **Mixing remainder:** for an unconditioned finite-state transition law with Dobrushin overlap γ>0, old-state influence is bounded by (1−γ)^d. With observations, the corresponding approximate-PSR result is an expected-KL bound under its latent-model assumptions; it is not a pathwise guarantee for every note sequence.
2. **Persistent phase:** for a finite periodic source, retain its cyclic phase exactly and compress the within-phase component, which becomes mixing after sampling every period.
3. **Single binary feature:** the imaginary sliding-window machine has K+1 states and an expected exponential kernel (1/K)(1−1/K)^(d−1). This is a rigorous finite-state predictor for one binary frequency statistic, not a line-reuse law.

A synchronizing note-pattern can additionally reset a finite deterministic parser to one known state after the listener has lost its place. These mechanisms should not be conflated: one is a contraction bound, one an exact phase, one a scalar frequency estimator, and one a reset word.

## 4. How the graph could generate music

Once a finite predictive graph is available, the Parry measure supplies the unique maximum-entropy Markov law on a primitive graph:

    P_ij = A_ij v_j / (ρ(A) v_i),
    h = log₂ ρ(A).

The generator therefore chooses the most varied path distribution compatible with the graph's constraints. For a finite acyclic substring graph, use a finite-horizon version: count valid completions from each state and choose each outgoing edge in proportion to the number of completions remaining.

A labeled graph must be right-resolving so that the current state and observed note determine the next state. Ideally it also contains a synchronizing word that reorients the listener. The graph's own code length, edge labels and output decoder must be charged to B.

## 5. How to evaluate the result from notes

Two complementary diagnostics are now available:

- **Predictive gain:** compare the pre-event distribution with local context only, Q₀, against the distribution with a remote predictive feature, Q₁. Under true distributions,
  
      E log₂[ P(X|S,M) / P(X|S) ] = I(X;M|S).

  With estimated predictors, the gain also includes their relative KL estimation errors. A Bayesian prequential mixture can charge for motif search through its prior; a post-hoc best-motif score cannot.

- **Finite-state predictability profile:** π_K is the minimum next-note error fraction of the best K-state machine on the actual tune. It requires no source distribution, but its machine is selected retrospectively; it is a structural benchmark, not an online listener.

Neither metric alone measures greatness. A deterministic loop can be perfectly predictable; white noise can be maximally surprising. The Parry measure gives maximal variety only after the graph has specified what is allowed.

## 6. The proposed end-to-end research architecture

1. **Freeze the event alphabet and encoding.** Pitch, interval, duration and silence choices must be declared before any comparison.
2. **Derive a predictive graph.** For a finished tune, use its suffix automaton as an empirical self-model; for a generative family, use a declared source model or a frozen training set.
3. **Compress recursively.** Use RIB or the finite-state predictive-distortion objective to fit a K-state update rule. Charge the state register and the model code separately.
4. **Separate persistent and mixing components.** Preserve cycle phase or other non-decaying predictive state; quantize only components for which a contraction bound exists.
5. **Make the graph generative.** Use Parry's maximum-entropy measure or finite-horizon completion counts to choose varied paths within the graph.
6. **Make the graph followable.** Require right-resolving note labels and, where possible, a synchronizing reset phrase.
7. **Score prequentially.** Freeze the graph and listener before the evaluation sequence; report predictive gain, finite-state predictability, memory cost and uncertainty. Never let the generator see the listener's evaluation output.

## 7. What is still missing

**The graph.** The suffix automaton is retrospective and can overfit. RIB needs a source distribution. The finite-state predictability profile is source-free but retrospective. We do not yet have a non-circular procedure that derives a compact, musically meaningful graph from note-level principles alone.

**The value criterion.** Maximum entropy within a graph gives surprise without breaking the graph, but it cannot tell us whether the graph itself is beautiful, moving or singable. Predictive coherence is necessary for a listener to follow a structure; it is not sufficient for greatness. A second principle must distinguish expressive, consequential variation from arbitrary variation without importing a taste score as a hidden axiom.

**The present listener's accounting.** The existing Open/Pending/Kept quantities are not yet mapped to one bounded recursive state. The 17-bit Open cap does not bound Pending or the Kept store. Until this is reconciled, we cannot claim the proposed listener is an implementation of THE_ONE_STATE.

## 8. Strongest doubt

This architecture may be mathematically coherent and still fail musically. It can build a compact grammar, preserve its predictive consequences, and generate the most varied paths within that grammar; none of those steps proves the grammar expresses anything worth hearing. The best current claim is narrower: we now have a plausible finite-state listener and a principled generator conditional on a graph. The missing discovery is a note-only, non-circular way to construct the graph and tell an expressive graph from a merely legal one.

**Status:** proposal for further hostile review, not an accepted solution. No code, corpus, test songs or performance claims have been introduced.
