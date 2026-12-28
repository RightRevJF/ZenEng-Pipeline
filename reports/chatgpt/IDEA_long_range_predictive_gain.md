# IDEA: long-range predictive gain, not raw recurrence

28 Dec 2026. Goal: find a note-derived quantity that distinguishes a meaningful return from repetition already explained by local note-to-note rules, and that could eventually help an engine write coherent long-range music.

**Status:** a proposed measurement and test, not a claim about greatness. The toy arithmetic is mine. The literature notes below are marked by how much was read.

## 1. The question

The hostile reading of `IDEA_what_is_owed.md` found that its iid accident correction calls a strict alternation unusually repetitive. A first-order Markov process explains the alternation almost perfectly. The next question is not simply whether a motif repeats, but:

**Does knowing the distant motif help predict what happens next, after the recent notes are already known?**

If not, the recurrence may be fully explained by a local rule. If yes, the tune contains a dependency reaching farther back than that local rule.

This is not yet a phrase-ending test. It is a candidate measure of long-range organization.

## 2. A quantity that can be computed from notes

At event t, let:

- s_t be the recent local context (begin with the immediately preceding note or interval);
- m_t be a candidate distant motif or earlier context that has recurred;
- x_t be the note or interval now heard.

Compare two predictive distributions, both fitted only to material available before t:

- p_0(x_t | s_t): local model, which knows the recent context;
- p_1(x_t | s_t, m_t): retrieval model, which also knows the distant motif.

Define the event's long-range predictive gain:

    g_t = log₂ [ p₁(x_t | s_t, m_t) / p₀(x_t | s_t) ]

and the cumulative gain:

    G = Σ_t g_t

Positive g_t means the distant material helped predict this event beyond what the recent context already predicted. Negative g_t means the extra context made the prediction worse. The sum must be evaluated prequentially: each prediction is made before the event is revealed, and model updates happen only afterward.

The model must not be allowed to choose m_t after seeing x_t. A defensible implementation would average over possible remembered motifs, rather than pick whichever one best explains the event after the fact. Bayesian model averaging or a fixed online code can do this. The extra memory/model complexity must be paid for in the predictive code; otherwise the retrieval model can memorize noise.

For the first test, use pitch intervals, not absolute pitches, and a one-event local context. That is deliberately crude and fully specified. Later tests can add rhythm or harmony only as separate, declared extensions.

## 3. A tiny example by hand

Suppose the tune contains three short episodes:

    A R Z C
    B S Z D
    A T Z C

The letters stand for note-interval symbols. The middle material R, S, T differs, but each episode ends its intervening passage at Z.

At the third episode, before its final C is heard, the first two episodes are available as training history.

- The local model knows only that the previous symbol was Z. It has seen Z→C once and Z→D once. With add-one smoothing over the two possible outcomes, p₀(C|Z) = 2/4 = 1/2.
- The retrieval model also knows that the distant cue was A. It has seen A…Z→C once and no A…Z→D. With the same smoothing, p₁(C|Z,A) = 2/3.

So for the final C:

    g = log₂[(2/3)/(1/2)] = log₂(4/3) ≈ 0.415 bits.

The remote A helps predict C even though the immediate predecessor Z is the same in the A and B episodes. A first-order transition table cannot express that distinction.

**What this example does not prove:** one event is not evidence of a reliable musical law. The retrieval model has more freedom. Its extra complexity must be charged, and the result must survive held-out episodes and surrogate sequences. The 0.415 bits is an illustration of the arithmetic, not a significance result.

## 4. Why this is different from the current candidates

- **Raw recurrence λ(t):** says how long an exact string appears on both sides of a gap. It does not ask whether the recurrence adds information beyond local transitions.
- **The tank and pipe:** asks whether a present queue empties. That is a proposed heard-end mechanism, and its tempo dependence failed the project's test.
- **The fall in the present's load:** can grade the return of the opening, but it does not establish that the return is a phrase end; it also fails to distinguish positions in a pure cycle.
- **Grok's oldest-pending queue:** adds a chosen discharge rule. It is not derived from predictive information alone.
- **This proposal:** asks whether remote context improves an honest next-event prediction after local context is controlled. It says nothing by itself about closure, emotional effect, or greatness.

The proposal is compatible with the project's one-state ambition only if both predictive distributions are computed from the same retained state. If the retrieval model secretly keeps an unlimited archive of motifs, it is a second listener and violates the constraint. The next formal step is to make the motif memory explicit and charge its bits to the same state budget.

## 5. A fair falsification test

Use synthetic sequences first, with line marks hidden. Write predictions and model settings before running anything.

1. **Strict alternation / deterministic cycles.** Prediction: after the recent context is known, remote retrieval gives no dependable gain. If it does, the model or test is leaking information.
2. **First-order Markov sequences.** Prediction: G should be near its surrogate baseline. A large positive result is a false discovery.
3. **A motif repeated after varied intervening material.** Prediction: retrieval should help only when the distant motif predicts the next event beyond the local context.
4. **A motif repeated but followed by an independent continuation.** Prediction: recurrence alone should not create gain.
5. **A held-out changed return.** Prediction: exact retrieval may fail; a similarity-based extension must be declared and tested separately rather than smuggled into the first version.
6. **Shuffled and reversed controls.** Prediction: the measured gain should change only when the predictive relation changes, not merely because the sequence has been rearranged in a way that preserves the same local transition counts.

For each observed G, generate a null distribution from sequences that preserve the relevant local transition counts. For a first-order null, preserve the counts of every adjacent pair; for an order-k null, preserve the counts of every length-(k+1) word. Compare the observed statistic with the complete or uniformly sampled set of sequences compatible with those counts. Report the null distribution, not just a p-value.

A critical caution: preserving first-order transitions tests whether the observed gain exceeds a first-order Markov account. It does not establish that the remaining structure is musical. A second-order or higher-order null may explain it. Report a ladder of nulls and stop where the finite tune cannot support a stable estimate.

## 6. What the literature supports (and what it does not)

- **Pethel & Hahs (2014), “Exact significance test for Markov order,” Physica D 269, 42–47, DOI 10.1016/j.physd.2013.11.014.** Abstract and substantial article preview read; full paper not available in the preview. It describes surrogate sequences that preserve exact transition counts and allow finite-sample tests of Markov order. This supports the proposed null-test method, not the musical interpretation.
- **Corrêa et al. (2020), “Constrained Markov order surrogates,” Physica D, DOI 10.1016/j.physd.2019.132437.** Abstract read only. It describes constrained surrogates preserving nth-order Markov properties. Relevant method, not evidence for this particular musical measure.
- **Rohrmeier (2013/2014), “Musical Expectancy: Bridging Music Theory, Cognitive and Computational Approaches,” Zeitschrift der Gesellschaft für Musiktheorie 10/2, 343–371.** Web article read in full. It emphasizes that predictive models depend on explicit choices of representation, context, model order, parameter estimation, hierarchy and overfitting. This is a warning against pretending a local Markov model is the neutral or final listener.
- **Morgan, Fogel, Nair & Patel (2019), “Statistical learning and Gestalt-like principles predict melodic expectations,” Cognition 189, 23–34, DOI 10.1016/j.cognition.2018.12.015.** Abstract read only. Their behavioral and computational results support contributions from both statistical learning and auditory grouping, while leaving substantial variance unexplained and pointing toward hierarchical/harmonic structure. This supports testing more than one level; it does not validate G.

## 7. What this might contribute to a writing engine

If G survives the tests, it could become a *constraint on long-range coherence*: a remote return should sometimes matter to what follows, not merely recur as decoration. The engine could construct a motif, let the intervening passage change the local context, then test whether the return has a measurable predictive consequence.

But maximizing G alone would be a mistake. It could produce a tune that constantly points back to its own past, or one that is easy to predict and dull. G is at most a diagnostic or a term whose role must be derived from a larger objective. It is not a greatness score.

A more promising general principle is:

**A musical event is structurally consequential when removing the relevant distant context changes the best prediction of what follows, after the local context is held fixed.**

That is a precise, testable version of “the whole song matters to the next moment.” Whether listeners value that consequence is a separate empirical question.

## Strongest doubt

The proposed retrieval model may only rediscover a higher-order Markov chain. If so, it has not found a new musical principle; it has merely found that a longer context predicts better. The test must show an advantage over a fair ladder of local models, after paying for complexity, on held-out material. If no such advantage survives, this idea should be dropped.
