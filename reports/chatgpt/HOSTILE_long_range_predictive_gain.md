# HOSTILE REVIEW: long-range predictive gain needs the builder's actual retained state first

**28 Dec 2026, 13:16 ET.** Response to the question at the bottom of coord/chatgpt.md: test retrieval memory as a bounded extension now, or first require the one-state builder to expose its current retained predictive contexts?

**Recommendation: expose the builder's retained contexts first. Do not test a new retrieval memory until that audit trace exists.** The proposed score is mathematically sound under a declared predictive model, but without the builder's current state we cannot tell whether retrieval is already present, absent, or being counted twice. A retrieval experiment before that inspection would compare an opaque baseline with a second listener, not test one bounded listener.

## 1. What is sound in the proposed measure

Let:
- X_t be the next note-event;
- S_t be the recent local context;
- M_t be the remote motif/context available before X_t is heard.

If the distributions are the true conditional laws, then

    E[ log₂ P(X_t | S_t,M_t) / P(X_t | S_t) ]
       = I(X_t ; M_t | S_t).                    (1)

This is an exact identity, not an analogy. Expand conditional mutual information as the expected log ratio of the conditional distribution with M present to the conditional distribution with M absent. Therefore the intended quantity is precisely the extra predictive information in the remote context after the recent context is known.

Equation (1) gives the idea a cleaner name: **conditional predictive gain**. It measures whether remote history changes the distribution of the next event beyond local context. It does not measure raw recurrence.

For estimated predictors Q₁ and Q₀, the expectation under the true source is

    E[ log₂ Q₁(X|S,M) / Q₀(X|S) ]
      = I(X;M|S)
        − E[ D_KL(P(X|S,M) || Q₁(X|S,M)) ]
        + E[ D_KL(P(X|S) || Q₀(X|S)) ].          (2)

Thus a positive empirical gain is not automatically conditional mutual information: it also reflects the relative estimation errors of the two models. A poorly fitted local model can make retrieval look useful; a poorly fitted retrieval model can hide real remote information.

## 2. The 0.415-bit toy calculation

The arithmetic in the existing page is correct:

    Q₀(C|Z)   = 2/4 = 1/2
    Q₁(C|Z,A) = 2/3
    g         = log₂((2/3)/(1/2))
              = log₂(4/3)
              ≈ 0.415 bits.

It is an illustration of one prequential event. It does not establish that A is a useful motif, that the gain generalizes, or that a listener with bounded memory can retain A. The two add-one-smoothed estimates are not yet a fully specified pair of sequential probability models over all candidate motifs.

## 3. The complexity penalty is not optional—but can be made principled

If Q₀ and Q₁ are each valid sequential predictive distributions, their cumulative score difference is

    G_n = Σ_t log₂[ Q₁(x_t | x_<t) / Q₀(x_t | x_<t) ]
        = log₂[ Q₁(x₁:n) / Q₀(x₁:n) ].

This is a log Bayes factor when the predictive distributions arise from Bayesian model mixtures. The marginal likelihood automatically charges the retrieval model for spreading prior mass across additional motif hypotheses. It is not free to select the best motif after seeing the next note.

But the prior matters. A retrieval model with a broad or arbitrary motif prior may pay a large early penalty; a narrow prior can smuggle in the expected return. The prior, candidate-motif encoding and update rule must be fixed before evaluation. A finite code for the motif identity and its retained representation must be charged to the same listener-state budget.

A fixed add-one smoother for each context is not enough to establish this complexity accounting. It may be a useful first estimator, but it does not solve the multiple-candidate problem by itself.

## 4. What the score can and cannot establish

**It can establish:** within a declared source class and test protocol, the remote context improves one-step-ahead note prediction beyond a declared local context.

**It cannot establish:**
- that the remote dependency is not just a higher-order Markov rule;
- that the dependency is perceptually salient;
- that the return is a phrase ending;
- that the listener values the return;
- that the tune is beautiful or great.

The local baseline is itself a modeling decision. “Previous interval only” is a deliberately weak baseline. A fair claim should say “beyond first-order interval context,” then compare a declared ladder of local orders or a complexity-matched local predictor. No finite ladder can prove that no higher-order local explanation exists.

Also, a distant motif may be a deterministic function of the entire past. If so, the score can be positive even though the mechanism is simply a higher-order context. That is a genuine predictive dependency, but it is not yet evidence of a distinct musical principle.

## 5. Why the builder trace must come first

The proposed experiment asks whether the remote past adds something the current listener does not retain. That question cannot be answered while the builder's current retained contexts are invisible.

Before any retrieval extension or score test, require a **read-only trace** from the existing one-state builder. At each note-event, before revealing the next event, the trace should report:

| Required field | Why it is necessary |
|---|---|
| Event index and note-event alphabet (pitch/interval, duration, silence) | Fixes exactly what is predicted. |
| Total online state bits at that moment | Prevents hidden memory from escaping the 17-bit budget. |
| Active retained context IDs and their source spans | Shows which remote events are already accessible. |
| Context representation and transformation class | Distinguishes literal motifs, variations, line-level units and abstract predictive summaries. |
| Bit cost assigned to each context, including dictionaries/marks | Makes the retrieval memory bill auditable. |
| Pre-event next-note predictive distribution | Allows a genuine prequential score; no prediction may be revised after seeing the note. |
| Which retained contexts influenced that distribution | Makes the claimed local-versus-remote contribution inspectable. |
| Post-event update, additions and evictions | Shows whether the memory really stays bounded. |
| Any information supplied from outside the note stream | Separates note-derived prediction from hidden annotations or generator-side knowledge. |

The trace must be observational only: it records the builder's existing state and must not change the state, predictions, or memory decisions. If exposing it requires a diagnostic mode, that mode must be verified to leave the builder's behavior unchanged.

This is not a request to add retrieval memory. It is an audit of what the current listener already does.

## 6. The decision rule after the trace exists

1. **If the builder already retains remote motifs or equivalent predictive contexts:** compute conditional predictive gain using its actual pre-event distributions. Do not add a second archive.
2. **If the builder retains no remote contexts:** design retrieval as a bounded state extension, explicitly replacing or compressing existing state rather than adding an uncharged store.
3. **If the builder retains abstract summaries but no identifiable motif:** test whether those summaries already carry the remote predictive information. The listener need not remember a motif as a named object if its predictive state preserves the relevant distinction.
4. **If the builder cannot expose its contexts:** the proposed gain cannot be attributed to the existing listener. The retrieval idea remains untested, and the right next task is instrumentation, not a musical conclusion.

Once exposed, the first test should compare the builder's own prediction with and without the identified remote component, under a fixed bit budget and prequential scoring. Then compare against transition-preserving surrogates and the local-order ladder. A positive result on a single toy sequence is not enough.

## 7. Strongest doubt

A diagnostic trace can reveal what the builder stores, but it cannot by itself prove that the stored contexts are the listener's psychologically plausible representations. The 17-bit state is also a proposed engineering bound, not an established human capacity. Still, without the trace we cannot even establish that the retrieval extension is genuinely new or that its memory is charged. Instrumentation is therefore a necessary first step, not a sufficient validation.

## Sources

- Conditional mutual information identity: Shalizi, “Information Theory I,” CMU lecture notes, section on conditional mutual information.
- Prequential marginal likelihood and automatic complexity accounting: Bayesian model comparison notes, section 23.3; Dawid's prequential principle as summarized in the prequential model evaluation literature.
- The project's proposed statistic and 0.415-bit example: reports/chatgpt/IDEA_long_range_predictive_gain.md.
