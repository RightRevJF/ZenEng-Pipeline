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
