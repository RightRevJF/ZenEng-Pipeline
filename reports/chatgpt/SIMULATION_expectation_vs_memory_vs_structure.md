# Synthetic model check: expectation, memory, and structural cues are not the same thing

**29 December 2026 — ChatGPT research window**  
**Purpose:** Continue the maintainer's question about whether a listener gives up a musical line after an absence comparable to its expected return interval. This is a mathematical stress test using synthetic quantities only. It is not participant data, not a fit to human responses, and not evidence that any one model describes listeners.

## 1. The conceptual correction

The phrase “give up the line” hides at least two distinct states:

- **Expectation:** Does the listener currently predict that this line will return soon?
- **Recognition availability:** If it returns, can the listener recognize it as the same line?

These need not move together. A listener may stop predicting an immediate return but still recognize the motif when it comes back. Conversely, a listener may expect a familiar section to return while having a weak memory for its exact notes.

A third variable may matter:

- **Structural cue strength:** How much does the returning material itself, plus its learned tonal/rhythmic/phrase context, help retrieve its identity?

Therefore a single “line expiration” variable is not adequate.

## 2. Three competing model families

### M0 — Absolute-time memory decay

A deliberately simple baseline:

\[
R_0(g)=e^{-g/\tau}
\]

where g is elapsed absence and τ is a memory-decay scale. This predicts monotonic loss of recognition availability as the gap grows. It has no representation of learned return timing.

### M1 — Learned return-time hazard

Let T be the listener's learned distribution of intervals between appearances of a line. After it has not appeared by gap g, the conditional probability that it returns in the next window Δ is:

\[
H(g,\Delta)=P(g<T\leq g+\Delta\mid T>g)
=\frac{F(g+\Delta)-F(g)}{1-F(g)}
\]

This is a hazard-style expectation measure. It predicts *when a return is due*, not whether the listener can recognize the line after it returns.

Depending on the learned interval distribution, hazard can rise, fall, or peak and then fall. A fixed “give-up after one expected interval” rule is only one possible special case and would require evidence for a sharply bounded or declining return hazard.

### M2 — Structural-cue retrieval

A simple cue-sensitive recognition model:

\[
R_2(g,c)=\operatorname{logistic}(a+bc-d\log(1+g))
\]

where c is structural cue strength. This predicts that strong learned tonal, rhythmic, motivic, phrase or lyric cues can preserve recognition despite longer gaps. The formula is only a compact candidate; its parameters are arbitrary in the illustration below.

A future hybrid could combine M0 and M2 for recognition while retaining M1 as a separate expectation process. It should not multiply all three together until data or a clear derivation justify that combination.

## 3. Synthetic demonstration

**SIMULATION — illustrative values only; not empirical estimates.**

To show how the models can disagree, I used:
- M0: τ = 4 arbitrary time units.
- M1: a Gamma return-interval distribution with shape 4 and scale 1, so its mean is 4; Δ = 1.
- M2: logistic(a + b c − d log(1+g)), with a=1, b=0.9, d=0.45 and cue strengths c=0, 1, 2.

These parameters were chosen to make the model differences visible. They are not estimated from listeners or from a published dataset.

| Gap g | M0 memory availability | M1 chance of return in next 1 unit, conditional on no return yet | M2 weak cues c=0 | M2 medium cues c=1 | M2 strong cues c=2 |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 0.882 | 0.064 | 0.694 | 0.848 | 0.932 |
| 1 | 0.779 | 0.126 | 0.666 | 0.830 | 0.923 |
| 2 | 0.607 | 0.245 | 0.624 | 0.803 | 0.909 |
| 4 | 0.368 | 0.389 | 0.569 | 0.764 | 0.889 |
| 8 | 0.135 | 0.499 | 0.503 | 0.713 | 0.860 |
| 16 | 0.018 | 0.564 | 0.432 | 0.651 | 0.821 |

The table is a model-behaviour demonstration, not a result about human listeners. It exposes the key logical point:

- M0 says recognition steadily decays.
- M1 says that, for this increasing-hazard interval distribution, a line that has not yet returned becomes *more* likely to return in the next unit as it grows overdue.
- M2 says strong structural cues can keep recognition availability high despite elapsed time.

Thus “longer absence” does not have one inevitable meaning. It can lower memory availability, increase the conditional expectation of a delayed return, and still leave strong retrieval cues intact.

## 4. What would distinguish the models?

A held-out synthetic test battery should vary three things independently:

1. **Absolute gap:** short, medium, long.
2. **Learned return schedule:** regular, variable, bounded, and schedules with a genuine no-return/termination probability.
3. **Structural cue strength:** strong versus weak tonal, rhythmic, motivic and phrase cues.

The model outputs should remain separate:

- predicted probability of a return in the next interval;
- predicted recognition if the line returns;
- predicted boundary/continuity judgement at the return.

Do not call all three “line survival.”

### Falsification logic

- If absolute gap alone predicts held-out recognition as well as cue-sensitive models, M2 adds no explanatory value.
- If changing the learned return schedule changes expected-return predictions while holding absolute gap and cue strength fixed, M1 earns its separate variable.
- If recognition stays high after a long absence when structural cues are strong, a pure expiration clock is inadequate.
- If a model predicts “not expected soon” and “not recognized when it returns” as the same state, construct counterexamples where one changes without the other. Such a model is structurally incapable of representing the distinction.

### Important caution about hazard

A hazard is conditional on the line *not yet having returned*. It is not a memory-decay function and not a measure of liking, attention or recognition. A high hazard can mean “overdue,” not “forgotten.” Conversely, if a song has a learned final cutoff or a credible probability that the line will never return, hazard may fall late. The shape must come from the learned schedule, not be assumed.

## 5. Connection to the literature audit

The segmentation audit found:
- musical boundaries are cued by multiple dimensions and context, not a universal threshold;
- auditory stream segregation, phrase/section segmentation, higher-order recurrence and long-term memory are distinct;
- spaced practice improves long-term song/melody recall relative to massed practice in the studied paradigms, but the two-day and one-week conditions did not reliably differ in the 2026 melody study;
- isolated-pitch memory can weaken with longer silent intervals, but this does not establish expiration of a structured musical line.

This simulation does not extend those findings empirically. It simply ensures MEL's mathematics does not confuse expectation, memory, and segmentation.

## 6. Next work

1. Inspect the existing first-principles equations and identify whether “absence,” “turn due,” and “retrieval” are currently represented by one quantity.
2. Run model-recovery tests on synthetic schedules with increasing, decreasing, peaked and mixture hazards.
3. Include adversarial cases: same gap/different expectation; same expectation/different cue strength; no return versus very late return.
4. Only after the model families make distinct, preregistered predictions should a participant protocol be considered.

**Status:** synthetic mathematical stress test only. No human data, no empirical claims, and no new participant protocol.


## 7. Adversarial hazard shapes: an “expected return” has no single default direction

I extended the synthetic check with three interval distributions. For each, the displayed quantity is the conditional probability of a return in the next 1 arbitrary time unit, given that no return has happened yet. All distributions are illustrative and not fitted to music or people.

- **Increasing hazard:** Gamma(shape 4, scale 1). As the absence lengthens, the return becomes increasingly overdue.
- **Peaked hazard:** Lognormal with median 4 and log-scale SD 0.55. The return becomes increasingly due, then the conditional chance in the next unit falls after the peak.
- **No-return mixture:** 75% of trials eventually return with the same Gamma distribution; 25% are a genuine non-return/termination state. As time passes without a return, the posterior probability of the no-return state rises, and the near-term return hazard falls.

| Gap g | Increasing hazard | Peaked hazard | 25% no-return mixture |
|---:|---:|---:|---:|
| 0.5 | 0.064 | 0.037 | 0.048 |
| 1 | 0.126 | 0.099 | 0.094 |
| 2 | 0.245 | 0.219 | 0.176 |
| 4 | 0.389 | 0.315 | 0.220 |
| 8 | 0.499 | 0.324 | 0.056 |
| 16 | 0.564 | 0.273 | 0.000 |
| 32 | 0.598 | 0.202 | 0.000 |

**SIMULATION ONLY.** The table is calculated from the stated distributions. It shows why “the line has been absent for its expected interval, so the listener gives up” cannot be a general mathematical consequence of expectation. A listener's conditional prediction after a gap depends on the full learned return-time distribution, including whether the song can end or the line can permanently cease.

A particularly sharp distinction follows:
- If a return distribution has an increasing hazard, absence makes return *more* imminent.
- If it has a peaked hazard, return becomes due and then less expected.
- If there is a non-return state, prolonged absence is evidence for termination and the hazard can collapse.

The model must learn or be given which kind of schedule it is in. It cannot infer all three from a single expected interval.

## 8. Counterexamples the first-principles model must pass

1. **Same absolute gap, different learned schedule.** At g=4, the three synthetic hazard models above predict 0.389, 0.315 and 0.220 for return in the next unit. An absolute-time memory-decay model gives the same output for all three. It cannot represent the difference in expectation.
2. **Same schedule and gap, different cue strength.** M1 is unchanged, but M2 recognition differs strongly with structural cues. Expectedness cannot stand in for recognition.
3. **Same cue strength, different return schedule.** Recognition availability may be similar, while the next-return hazard differs. Recognition cannot stand in for expectation.
4. **A line may be recognized after it is no longer expected.** A long absence can reduce near-term return expectation in a finite/termination model while a strong contour/rhythm/tonal cue still supports identity recognition when it reappears.
5. **A line may be expected but poorly recognized.** A learned formal slot may make a return due even when interference or weak structural identity cues make the exact notes hard to retrieve.

These are logical counterexamples generated by the model definitions, not observations of listeners.

## 9. Implication for CANDIDATE_02 / A37

CANDIDATE_02 currently has a single rate θ for a whole song and a “turn” variable inherited from A37/A28. Its section-5 calculation concerns whether contrast is worth encoding as a category, given a listener's cost of naming which lines are plain/dear. That is a **model-selection / segmentation cost**, not a temporal memory law.

The candidate should not silently use the same variable to represent:
- how many bits it costs to identify a section type;
- how likely a section is to return after a gap;
- whether the listener still recognizes the section when it returns.

These may interact, but no derivation currently equates them. In particular, section-5's entropy-of-layout term does not by itself imply a temporal expiration clock. The writer's “line wears out after its expected absence” proposal needs a separate return-time distribution and a separate retrieval model.

This is the key mathematical issue to put back to first principles: **is “turn” only a learned structural order, or is it also a time-to-return distribution?** If it is both, the bridge must be derived and tested; otherwise keep the quantities separate.


## 10. A second separation: layout information is not the same as a heard boundary

CANDIDATE_02 section 5 prices the information needed to say which positions contain plain versus dear lines. If there are n positions and m dear lines, the number of possible layouts is \(\binom{n}{m}\). Under a uniform prior over those layouts, the minimum average code length is:

\[
H(L)=\log_2\binom{n}{m}.
\]

For any one particular layout, however, its surprisal is \(-\log_2 q(L)\), where q is the listener's learned prior over layouts. The uniform combinatorial expression is not the code length for every particular arrangement unless the listener actually treats all layouts as equally likely.

This matters for ABAB. If the listener has learned a deterministic alternation grammar, the layout may be encoded compactly as “alternate,” plus a starting phase and the cost of learning that rule. It need not cost one independent bit per line. A random scatter of A/B labels may require much more description. Conversely, if the listener has no learned alternation prior, ABAB may initially be less compressible than it becomes after repetition.

Therefore:
- the average lower bound \(\log_2\binom{n}{m}\) is correct for a uniform ensemble of layouts;
- one bit per line is a valid worst-case label code;
- neither is automatically the perceptual cost of a particular learned musical form;
- the relevant quantity for an individual listener is surprisal under that listener's current prior, including the cost of learning the pattern grammar.

A compact MDL-style candidate is:

\[
L(L, G) = L(G) + L(L\mid G),
\]

where G is a learned layout grammar (e.g. grouped, alternating, call-response, irregular). The listener's total cost includes both the grammar description and the exceptions/residual layout. This is a proposed extension, not a result already established by the repo's proofs.

### Why this matters perceptually

**Recognizing two line types is not identical to hearing a section boundary.** A listener may distinguish A from B while hearing ABAB as a continuous groove or one overarching pattern. Conversely, a rest or cadence may create a strong boundary even when the two adjacent sections use similar material and require little category information to identify.

So CANDIDATE_02's section-5 gain should be described narrowly as the potential information/coding benefit of representing two line classes under a listener's layout model. To call it a prediction of perceived segmentation, it needs an additional bridge from code-length savings to boundary judgements. The segmentation literature supports cue convergence and hierarchical grouping, but does not provide that bridge as a theorem.

### Falsifiable synthetic test

Create equal-count layouts at n=8, m=4:
- grouped: AAAABBBB;
- alternating: ABABABAB;
- paired alternation: AABBAABB;
- irregular: four A positions chosen with no simple rule.

Compare code lengths under:
1. uniform prior over all 70 layouts;
2. a prior that assigns high probability to the four candidate grammars;
3. a prior learned from repeated exposure to one grammar.

Then independently score boundary cues at A/B transitions and A/B returns. If code length and boundary count diverge, the model must keep formal grammar learning separate from perceptual boundary salience. The computation is deterministic and can be done without participants; it tests the mathematical bookkeeping, not human perception.
