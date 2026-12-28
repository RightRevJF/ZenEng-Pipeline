# HOSTILE_one_state_implementation_gap.md

28 December 2026 — independent audit of whether THE_ONE_STATE exists as one executable listener

## Executive verdict

**The repository currently contains a mathematical draft and several useful partial instruments, but I cannot identify one integrated executable implementation of THE_ONE_STATE.** The request for a read-only trace of the existing one-state builder was therefore premature. The trace should be a deliverable of the next build, not a request to an instrument that does not yet exist.

This is more than a project-management distinction. The partial scripts make different approximations and omit different pieces. Their outputs cannot be treated as if they came from one common state.

The most important technical issue I found is in the transformation-aware prototypes: they compute a marginal probability for a new unit by summing over possible stored sources, but then commit the event to only the single most likely source. Unless this hard assignment is explicitly part of the model, it is not the exact Bayesian update of the claimed mixture over readings. It discards posterior uncertainty about which earlier unit generated the match, and that lost uncertainty can affect later predictions and cuts.

## 1. What is actually implemented

I inspected the formulas branch, especially:

- reports/formulas/THE_ONE_STATE.md (draft updated 28 Dec; sections 1–15).
- reports/formulas/ideas/one_calculation.py.
- reports/formulas/ideas/one_state_walk.py.
- reports/formulas/ideas/one_state_changes2.py.
- reports/formulas/ideas/one_state_nest_changes.py.
- reports/formulas/ideas/one_state_gap.py.

The draft itself is candid: THE_ONE_STATE is “on paper and made-up tunes”; its checks are named, but the full nested state is not an instrument. The scripts confirm that description.

| Component | What the code does | What it does not do |
|---|---|---|
| one_calculation.py | Enumerates all cuts for one-level units under exact repetition; checks mixture, best-cut and entropy identities. | No nested levels, transformation matching, memory bound or live listener trace. |
| one_state_walk.py | Walks a small tune note by note, enumerating all one-level cut patterns and reporting Paid, Pending, Open, Kept, Held and related readings. | Its own docstring says one level, one alphabet; the nest and second alphabet are not built. |
| one_state_changes2.py | Adds places/steps and transformation matches at one level. | No nested line/figure posterior, no signs, no bound; source assignment is hard-selected. |
| one_state_nest_changes.py | Enumerates possible note/figure/line cut patterns and adds a two-level transformation grammar. | No long-note signs, no memory bound, and hard source assignment remains at figure and line levels. |
| one_state_gap.py | Checks identities comparing full and bounded listeners on made-up one-level tunes. | Its own docstring calls the small listener a stand-in: 17-bit Open bound and at most eight states, bare prices, no signs, end told. It is not the proposed integrated listener. |

The draft's intended state includes two alphabets, nested cuts, transformation types, long-note/silence signs, a posterior over readings, an Open-only bound and the store-growth issue. No inspected script implements that combination.

## 2. The hard-assignment problem in transformation-aware code

### Exact location

In one_state_changes2.py, chance_units:
- Lines 66–75 compute the new-unit probability and sum ps over all stored source units.
- Lines 70–75 keep best and best_p, the single source with the largest contribution.
- Lines 78–83 increment only store[best] when its contribution beats the new-unit probability; otherwise the new unit is stored as new.

The same pattern appears in one_state_nest_changes.py:
- fig_chance (lines 24–29) sums candidate source probabilities but returns one best source.
- chance(lines) (lines 61–83) carries one figure store and one line store, and increments only lin[best] or the single selected figure source.

### Why it matters

Suppose a new unit u could plausibly be a transformation of either stored unit A or stored unit B. The code uses:

    P(u | store) = P_new(u) + P(u | A) + P(u | B) + ...

for the current event's probability. But after hearing u, it does not retain the posterior mixture over the resulting stores:
- store A-count incremented;
- store B-count incremented;
- u stored as new;
- any other source-assignment possibilities.

It selects one branch (the maximum contributor) and discards the rest.

That is a hybrid of marginal likelihood for the current event and a Viterbi/MAP-like state update for the latent source assignment. It is not the exact Bayesian filter over source assignments. Future event probabilities therefore depend on a hard commitment that was not represented in the event's marginal probability.

This can make order effects and apparent lineage depend on tie-breaking or on which source happens to have the largest single contribution. It can also suppress uncertainty that should contribute to Pending or to the posterior over readings.

### Important qualification

A deterministic source-selection rule is not automatically illegitimate. It could be the intended grammar: the listener may commit to the best explanation. But then it must be said as a separate decision rule, tested against alternatives, and not described as exact marginalization over all readings.

At minimum compare:
1. Hard MAP assignment: current code.
2. Full posterior over source assignments: retain weighted successor states and merge identical states.
3. Soft assignment approximation: retain a bounded set of top successor states with explicit discarded mass or KL error.
4. No transformation attribution: compare with exact repetition-only model.

The model should report the approximation cost in bits and test whether its conclusions survive the posterior update.

## 3. A second structural issue: the state space is not yet the same across scripts

The scripts do not share one common state representation:
- one_state_walk.py explicitly stores all one-level cut patterns and computes exact posterior weights for that small model.
- one_state_changes2.py changes the unit-generation grammar and uses a single deterministic source store, rather than retaining a posterior over stores.
- one_state_nest_changes.py adds line/figure hierarchy, but still commits to single best source assignments and has no sign model.
- one_state_gap.py has a bounded stand-in that prunes states by a bound and state-count cap; it is not the same transition system as the full draft.

Therefore “the state” currently refers to a target mathematical object, not a common data structure with a single transition function. Statements that quantities are all readings of one state remain a design requirement, not an implementation fact.

## 4. What a valid next implementation must expose

The next build should not be asked merely to print a trace. It should first define the complete state and transition. Then the trace should be a read-only serialization of the actual update.

For each note event t, expose:

1. Input event: pitch representation, duration/beat representation, silence, and event boundary convention.
2. Pre-event state: all retained latent readings or an explicitly named approximation to them; weights normalized to sum to one.
3. Predictive distribution: P(x_t | S_{t-1}) over the full event alphabet, before observing x_t.
4. Likelihood decomposition: contributions from new-unit, exact-return, transformed-return, each cut level, and each sign model.
5. Posterior successor states: every distinct successor state and its normalized weight, or an explicit MAP/beam approximation with discarded posterior mass.
6. Memory accounting: bits for Kept, Open, Pending, and any code/state overhead; specify exactly which terms the cap constrains.
7. Pruning/eviction: candidates removed, their total probability mass, and the rule that removed them.
8. Post-event state: normalized weights, stores, open units, cut probabilities, and next-event predictions.
9. Invariants: probability mass conservation; exact agreement between sequential predictive log loss and batch marginal likelihood on small cases; no double-counting of a return; repeatable results under deterministic seeds.
10. Model-code cost: separate online listener memory from the code needed to specify the transition table, alphabet, priors and decoder.

A trace is not enough if it only shows the maximum-probability reading. It must show the distribution that the one-state claim says is being held.

## 5. Smallest decisive counterexample for the hard assignment

Before running music experiments, make a three-unit toy where the third unit is equally compatible with two different stored sources under the transformation grammar.

Let the first two stored units be A and B, chosen so that:
- both have equal count;
- the third unit u has equal nonzero transformation probability from A and B;
- updating A versus B changes the probability of a fourth unit v.

Then:
- exact posterior filtering retains both successor stores with equal weights;
- hard MAP must break the tie by code order or a stated tie rule;
- the fourth-event predictive distributions differ.

This is a direct test of whether the current implementation's state is sufficient. It requires no listeners and no corpus. If the hard update produces a different fourth-note distribution from the exact mixture, the hard update is an approximation that must be charged and defended.

## 6. Consequences for the weekly synthesis and next experiment

The previous recommendation—ask the one-state builder to expose its retained predictive contexts—needs a correction:

**There is no integrated builder to expose yet.** The immediate deliverable is a joined implementation, not a trace request to an absent instrument.

The next external-evidence experiment (schematic × dynamic expectation) should remain in the queue, but it should not be implemented against separate one-off models. First establish whether the one-state implementation is exact, approximate, or a written target only.

I recommend this order:

1. Build the smallest exact one-level Bayesian listener with a posterior over stores and cuts.
2. Add transformation matching while retaining posterior source assignments.
3. Add nested figure/line structure.
4. Add signs and the memory bound, with a conservation ledger.
5. Only then expose the requested read-only trace and run the factorial expectation experiment.
6. Compare hard MAP, posterior beam and exact enumeration on tiny alphabets before scaling up.

## Final verdict

THE_ONE_STATE is a promising unifying specification, not yet a unified executable listener. The existing scripts are useful component proofs and toy instruments, but they are not interchangeable and they do not implement the whole specification. The transformation-aware code's marginal-probability / hard-source-update hybrid is a specific, testable approximation that should be confronted before any new predictive memory is added.

**Ask:** build the exact tiny posterior-over-stores version first, or explicitly authorize a bounded posterior approximation with a measured discarded-mass/KL budget. Do not describe the current hard assignment as exact Bayesian updating.


## 7. Executed toy counterexample: source-order dependence is real

I then constructed and checked the smallest useful example under the exact transformation function in formulas-branch one_state_changes2.py. The reproducible script is reports/chatgpt/hard_assignment_toy.py.

Use K=5 and three-note units:
- A = (0,1,2)
- B = (1,2,3)
- U = (2,3,4)
- V = A = (0,1,2)

A, B and U have the same step pattern ( +1, +1 ). Under the script's places/steps grammar, U has exactly the same source likelihood from A and B:

| Contribution to P(U | store {A:1, B:1}) | Probability |
|---|---:|
| A is the source | 0.0347222222 |
| B is the source | 0.0347222222 |
| U is new | 0.0003333333 |
| Total P(U) | 0.0697777778 |

The exact posterior branch weights are 0.497611465 for A-incremented, 0.497611465 for B-incremented, and 0.004777070 for U-new.

But the current implementation updates only the first maximum because it changes best only when ps > best_p. Therefore:
- store order A then B commits to A and predicts P(V=A) = **0.203375**;
- store order B then A commits to B and predicts P(V=A) = **0.140875**;
- exact posterior filtering over the three successor states predicts P(V=A) = **0.172050358**.

The difference between the two hard-MAP results is 0.0625 absolute probability, solely from iteration order. The exact posterior result lies between them and is invariant to dictionary insertion order. The script includes assertions for all reported values.

This is not a hypothetical warning: it is a concrete counterexample to treating the current update as exact Bayesian filtering. A deterministic tie rule could be declared, but then the listener's prediction depends on a source-order convention that has not been justified as musical or cognitive. The full posterior is the appropriate reference for deciding whether a bounded approximation is accurate.

