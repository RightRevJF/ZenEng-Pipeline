# HOSTILE_grok_one_system.md

28 Dec 2026 — second-pass hostile audit of Grok's ten-line `ONE_SYSTEM.md`, requested by the maintainer on 27 Dec 15:07 ET. This pass adds an explicit status for each line, checks the proposed mathematics against the shared listener, and incorporates newly retrieved music-cognition evidence.

## Executive verdict

**ONE_SYSTEM is a plausible rival architecture, not a derived one-listener solution.** Its useful core is an age-ordered store of unresolved anticipatory load. But the psychological meaning and numerical behavior of that store are fixed by assumptions: what creates a debt, what counts as its realization, how much is discharged, why oldest-first, how duration drains load, and what capacity does. These choices are not consequences of the notes.

The ten-line page itself does not make the reported numerical examples reproducible. It names parameters and operations without giving the complete transition equations, exact debt matching, event-by-event accounting, or executable search. Its “notes alone” claim is therefore too strong.

It is also not joined to `THE_ONE_STATE`. Both use bits and causal updating, but a shared unit does not make two internal states identical.

## Scope and materials

Read in full during this pass:
- `reports/grok/ONE_SYSTEM.md` on `grok-math`.
- `reports/formulas/THE_ONE_STATE.md` on `main` (state definition, quantities, limits, known failures and small/full-listener gap).
- `reports/formulas/PROPOSAL_doubt_bounded.md` on `main`.

I also used the prior repository hostile review `reports/chatgpt/HOSTILE_grok_one_system.md` as a comparison record, not as a substitute for this pass's source inspection.

External literature read in full:
- Ishida & Nittono (2024), author-accepted manuscript of “Relationship Between Schematic and Dynamic Expectations of Melodic Patterns in Music Perception,” *International Journal of Psychophysiology*, 196, 112292. DOI: https://doi.org/10.1016/j.ijpsycho.2023.112292. The manuscript includes methods, results, discussion and references; data/materials: https://osf.io/um42f/.
- Benes, Panitz, Gabay & Mendelsohn (2026), full 13-page article “Musical expectations modulate declarative memory formation,” *Psychonomic Bulletin & Review*, 33, article 245. Published online 23 September 2026. DOI: https://doi.org/10.3758/s13423-026-03020-4.

Also inspected:
- Seeberg et al. (2025), PubMed record and complete abstract/method summary; the publisher repository confirms a 3.08 MB CC-BY final PDF exists, but I did not retrieve and inspect that full PDF or its supplement. It is not counted as a full-text audit. DOI: https://doi.org/10.1016/j.cognition.2025.106178.
- Goldman et al. (2026), PubMed abstract and an author repository landing page only; full text was blocked by a bot check. Not treated as a full-text audit. DOI: https://doi.org/10.1162/JOCN.a.2404.

## Ten-line classification

| Line | Claim | Status | Hostile finding |
|---|---|---|---|
| 1 | Dirichlet-multinomial predictor plus age-ordered Held store | **Partly derived; partly told; partly assumed** | Given a fixed alphabet, context definition, prior and update convention, the predictor supplies next-event probabilities and surprisal. But context depth/backoff, alphabet, priors, duration representation and update timing are not specified. The age-ordered store is an additional design choice, not a consequence of the predictor. |
| 2 | Predict; measure surprisal and relief; discharge oldest debt on realization; otherwise accumulate excess | **Prediction derived from chosen model; discharge and accumulation assumed** | “Realises” needs an exact matching rule; “excess” needs a baseline; discharge amount, partial matching and relief are undefined. Why oldest-first rather than most probable, largest, or best-fitting? The page supplies no derivation or comparison. |
| 3 | Extra duration drains Held; capacity drops oldest debt | **Assumed** | This installs a clock and FIFO eviction. Drain rate, timing of drain, whether new load is drained immediately, and whether eviction deletes or transfers information are unspecified. Neither duration-drain nor FIFO eviction follows from predictive coding. |
| 4 | Well-made means final Held ≤ ε and minimum structure/resolution | **Told by definition** | This is a filter, not a discovered property of musical well-formedness. ε, δ and “resolved” are free. It can exclude counterexamples by definition. That is permissible only if frozen and independently justified before evaluation. |
| 5 | W = total resolved Held (discharge + clock) | **Definition; potentially double-counted** | A conservation law is missing. For every debt: load created = event-discharge + clock-drain + eviction/loss + residual. Without a per-debt ledger, the same load may be credited twice or elapsed duration may earn score without musical resolution. |
| 6 | Closure class groups trajectories sharing formal end-conditions | **Told externally** | “Open and close on same symbol,” length band and nested closure are analyst-supplied. This determines the comparison set; it is not inferred by lines 1–5. |
| 7 | W_min is minimum W among well-made members | **Mathematically definable; operationally unverified** | Given a finite, fully specified class and exact scoring, a minimum exists. But admissible paths, duration grid, search bounds and proof of optimality are absent. Heuristic search makes W_min uncertain. |
| 8 | Γ = W − W_min | **Derived arithmetic; aesthetic interpretation assumed** | Γ is excess cost relative to a chosen class and filter. It is not thereby greatness. Larger Γ may mean elaboration, redundancy, wandering or model mismatch. It is class- and filter-dependent. |
| 9 | Time’s arrow is native | **Partly definitional; significance untested** | Past conditioning, FIFO order and duration drain create a forward computation. These are three separate asymmetries, not one demonstrated mechanism. Reverse-order and ablation controls are needed. |
| 10 | No musical custom; opening privileged only as oldest stored item | **Chronology derived; privilege assumed** | The first event is oldest, but musical importance does not follow. FIFO gives it privilege by design. The claim “no custom” is narrower than “no assumption.” |

## What is actually derived from notes?

Only after all model choices are fixed can the following be calculated:
- next-symbol probability and surprisal under the selected Dirichlet-multinomial predictor;
- Held, if the complete update rule is supplied;
- W, if discharge/drain accounting is supplied;
- W_min, if the admissible class is finite and exactly searched;
- Γ, by subtraction.

The page says it must still be told (M,C,\alpha,\epsilon,\delta,c_{rate}), closure class, and whether multi-level Held is active. These are not minor calibrations. They determine memory, debt formation, resolution, time, admissibility and comparison. “From notes alone” is false as written. The accurate claim is “from notes and a declared model specification.”

The numerical table is explicitly “made-up only.” Its values are synthetic model outputs, not evidence about listeners or music. I cannot reproduce 0.63/0.17 or the strong-filter Γ table from the ten-line document. They remain reported outputs, not audited numerical results.

## The central mathematical omission: conservation

Line 5 needs an accounting identity. For debt (i), let (a_i) be total load ever added, (d_i) event-discharge, (c_i) clock-drain, (e_i) evicted/lost load and (h_i) residual Held. Then require:

[
a_i=d_i+c_i+e_i+h_i
]

with an explicit rule for whether later additions can enter an existing debt and whether a partial discharge can be credited more than once. If W sums (d_i+c_i), report each term by debt and event. If the identity does not hold, W is not a conserved amount of resolved load.

This is the first required audit, before further aesthetic interpretation.

## Does it join THE_ONE_STATE?

**No. It remains a second listener beside the shared one.**

`THE_ONE_STATE` defines one state after each note as a probability distribution over readings still held, with each reading carrying a store, open material and unsettled cut chances. Quantities are readings of that same state in bits. The Grok proposal instead has a predictive model plus a scalar Held quantity and age-ordered pending list.

Possible analogies are not mappings:
- Grok Held might resemble Open, or Open + Pending, but neither equality is defined.
- Grok pending debts might resemble unresolved cuts, but the items and their bit weights are not shown to be the same.
- Grok clock-drain removes Held; the shared proposal's pipe transfers cut material into Kept. Those are different operations.
- Grok capacity C bounds Held; the shared page's C_hold applies to the dearest Open and explicitly treats Pending separately.
- Grok W and Γ have no present shared-state definition.

Both using bits does not unify their states. A join requires an explicit map from the Grok predictive distribution, Held and pending list to the shared (S(t)), and proof that every reported quantity is a function of that single state without a second uncharged queue or memory budget.

This does not mean THE_ONE_STATE is solved. Its own long-record tests show the standing listener often hears little, and its line-ending problem remains open. The right response is to repair or reject the shared state through common tests—not to call two incompatible states one listener.

## New music-cognition evidence: implications, not validation of Held

### Ishida & Nittono (2024): expectation sources interact

The full author manuscript reports 37 analyzed participants (40 recruited), melodies in all 12 major keys, and a preregistered design. It separately manipulated:
- schematic expectation from tonal syntax (an out-of-key ending);
- dynamic expectation learned online from melodic-contour transition probabilities.

The two manipulations elicited ERAN and MMN responses in a similar latency range. Their simultaneous violation produced an ERP response larger than the sum of the two single violations (interaction (F(1,36)=9.76,p=.004)). The authors discuss at least two alternatives: antagonism between one expectation being met while the other is violated, and heightened salience of the double deviant. They explicitly say further evidence is needed to establish the proposed predictive hierarchy. <Cite refs={["turn528405view4","turn172268view0","turn303663view4","turn559254view2"]}/>

This matters because a single scalar “Held” may collapse expectation sources that interact nonlinearly. The study does not show that a queue is wrong; it shows that a single undifferentiated debt amount cannot simply be assumed psychologically sufficient.

### Benes et al. (2026): prediction error, memory and temporal position

The full paper used instrument identity as a probabilistic cue to consonant or dissonant endings in Bach chorale phrases. Sixty participants heard 40 phrases; instrument A/B predicted one ending type at 75%, with the alternative at 25%. Neutral images appeared before and after the critical musical change; recognition and confidence were tested 24 hours later. <Cite refs={["turn172268view1","turn303663view1"]}/>

Unsigned trial-wise prediction error predicted recognition and confidence. The PE-confidence association was stronger for images shown before the musical change; value itself did not predict accuracy or confidence in the corresponding analyses. The authors explicitly acknowledge that prediction error and contextual/event-boundary change were not independently manipulated, so event segmentation remains a competing explanation. <Cite refs={["turn303663view2","turn303663view3","turn559254view0"]}/>

This supports a role for expectation violation in memory encoding. It does **not** show that more unresolved Held makes music better, that debt discharge is pleasurable, or that Γ measures musical value.

### Seeberg et al. (2025): rhythmic complexity depends on layers

The accessible record reports two online studies (N=108 and N=46), with 12 rhythms presented in four layer configurations. Syncopation’s relationship to pleasurable urge to move differed by rhythmic-layer configuration; the snare-only condition was nearly flat, while fuller combinations showed stronger inverted-U patterns. I did not inspect the full paper or supplement, so this is provisional evidence only. <Cite refs={["turn528405view2","turn172268search1"]}/>

It warns against treating rhythmic complexity as a single scalar independent of instrumentation and layer interaction.

## Falsification tests required before acceptance

1. **Predictor/queue ablation:** compare predictor alone, FIFO queue alone, and hybrid on ABCA, ABCB, ABCX. Attribute any ABCA advantage to the component that creates it.
2. **Debt conservation:** publish the per-debt identity above for every event in every numerical example.
3. **Tempo invariance:** scale identical note sequences to half and double speed. Report changes in Held, W, Γ and inferred closure. If endings shift with tempo, that is a substantive clock hypothesis, not an innocuous implementation detail.
4. **Rotation/reversal:** rotate loops and reverse sequences with all parameters frozen. Separate asymmetry caused by input from asymmetry imposed by FIFO and past-only prediction.
5. **Trivial-path attack:** constant vamps, two-note alternation, immediate return, random excursion plus one return, and varied return. Freeze the well-made filter before the run.
6. **Closure-class sensitivity:** repeat Γ rankings across independently motivated closure classes. If rankings reverse, Γ is class-relative, not an invariant quality measure.
7. **Search certification:** for small alphabets and lengths, publish exhaustive enumeration and compare with any beam/heuristic search.
8. **Human validation:** preregister separate measures of closure recognition, prospective anticipation, tension, satisfaction/relief, pleasure and preference. No one outcome stands in for greatness.

## Final classification

- **Derived:** conditional next-event probabilities/surprisal under a specified predictor; Γ = W − W_min once W and exact W_min are defined; first event is chronologically oldest.
- **Told:** model family, parameters, capacity, debt ordering, discharge rule, clock rate, closure class, well-made thresholds and hierarchy.
- **Assumed:** unresolved surprisal is a debt; oldest-first is privileged; duration drains it; W measures meaningful anticipatory work; larger Γ tracks musical greatness; the resulting state corresponds to a human listener.

**Recommendation:** keep ONE_SYSTEM as a rival hypothesis, not the shared listener. Require an executable transition rule, exact search, event-by-event debt ledger, and a mapping to THE_ONE_STATE before any claim of unification. The decisive test is whether its distinctive FIFO and clock assumptions predict independent observations that the shared state and simpler baselines cannot.
