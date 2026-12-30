# A40 predictive-prior stress test: models can split the twins, but disagree about their order

**29 Dec 2026. Simulation only. No human participants, ratings, or real-song results.**

## Question

Can a listener model based on conditional note probabilities distinguish A40's 505 songs, even though they share the same A-A-B-A form and the same line-cost profile? And does this distinguishability give a defensible quality ranking, rather than merely rewarding familiarity?

## Exact test family

Rebuilt from A40 and the existing `wall_nearness.py` definition:

- Each line is a permutation of six pitch heights, 0 through 5.
- `dear(p)` is the number of pairs of positions i<j where the later note is higher.
- The five A-lines have dear=1; the 101 B-lines have dear=7.
- A song is A-A-B-A, giving 5 × 101 = **505 songs**.

The 106 distinct line identities that occur in these songs were held out completely from model training. Because the form and A returns are identical by construction, the score counts the two distinct line identities (A and B) once each. It conditions on the known dear-cost class, so the score measures the identity/order information beyond the cost that A40 already knows.

## Four synthetic listener priors

For each model, 3,000 six-note training lines were generated from a known synthetic distribution, excluding all 106 target lines. Parameters were estimated from that training sample; the 505 songs were scored only afterward.

1. **Uniform permutation:** every order of the six notes is equally likely.
2. **Stepwise:** the next unused pitch is more likely when it is close to the current pitch; the exponential distance parameter was fitted by maximum likelihood.
3. **Contour inertia:** the next movement is more likely to continue the preceding up/down direction; the persistence probability was fitted from training transitions.
4. **Home-ending:** the final note is more likely to be pitch 0; the endpoint probability was estimated from the training sample.

These are deliberately simple *synthetic priors*, not fitted models of actual listeners. The point is to test whether the conclusion survives different plausible assumptions about what a listener expects.

## Results

<text>All values are model-generated bits, not measured human responses.</text>

| Prior | Distinct song-score classes | Song pairs distinguished | Mean conditional surprisal | SD |
|---|---:|---:|---:|---:|
| Uniform | 1 | 0.00% | 8.980 | 0.000 |
| Stepwise | 474 | 99.97% | 10.946 | 2.616 |
| Contour inertia | 212 | 99.43% | 10.062 | 1.873 |
| Home-ending | 3 | 45.24% | 10.332 | 1.966 |

Fitted synthetic parameters: stepwise distance coefficient λ=0.8188; contour persistence q=0.7880; home-ending probability p(0)=0.7183.

The non-uniform models' song rankings barely agree:

| Model pair | Spearman rank correlation |
|---|---:|
| Stepwise vs contour | 0.212 |
| Stepwise vs home-ending | 0.203 |
| Contour vs home-ending | −0.194 |

A concrete reversal makes the issue plain. Both songs below have exactly the same A-A-B-A form and dear-cost classes:

- Song 1: A=(4,5,3,2,1,0), B=(2,5,0,4,1,3)
- Song 2: A=(5,4,3,1,2,0), B=(3,4,1,2,0,5)

The stepwise model assigns Song 1 16.293 bits and Song 2 7.798 bits (Song 1 is much less expected). The contour model reverses them: 7.944 versus 14.632 bits (Song 1 is more expected). Under the uniform prior they tie exactly. The home-ending model also ties this particular pair.

## What has been learned

**Yes: a non-uniform conditional expectation model can distinguish almost all A40 twins on held-out line identities. But the distinction comes from the listener prior, not from a universal property that orders the songs.**

Three implications follow.

1. **A40's wall is real.** Under a uniform prior over note orders, even a fully specified conditional-probability model gives every A40 twin the same score once the known cost class is conditioned on. The notes and cost labels alone do not force a preferred order.
2. **A listener model can shrink the wall, but its learned style matters.** Stepwise, contour and cadence priors produce very different rankings. The rank correlations (0.21, 0.20, and −0.19) are too low to treat these rankings as interchangeable estimates of one underlying quality.
3. **Surprisal is not a goodness function.** A low surprisal score means “expected under this model”; it does not mean “better.” Minimizing surprisal alone rewards conformity to the training prior. Maximizing it alone rewards atypicality, potentially noise. Neither direction is justified as a measure of greatness.

This is consistent with the neural evidence in the companion report: Sankaran et al. (2024) found that melodic expectation is encoded by music-selective auditory-cortical populations, whereas pitch and pitch-change share neural coding with speech. It is evidence that expectation is a genuine listener process, not that the most expected melody is the best one.

## What the test does not establish

- It does not show that human listeners use any of these four synthetic priors.
- It does not show that the 505 artificial songs differ in preference, pleasure, memorability, emotional force, or quality.
- It does not test the full MelodyRNN/IDyOM models or a real music corpus.
- It does not establish a universal listener prior. The uniform case shows why that cannot be assumed.
- It does not identify the correct objective for an engine. A model that predicts listeners is not automatically a model that pleases them.

## Next falsifiable step

Freeze one real listener model before collecting outcomes: for example, a style-conditioned model trained on a declared, licensed corpus, with its training set, vocabulary, transposition policy and hyperparameters published. Generate held-out A40-like matched pairs and ask listeners separately for (a) next-note continuation, (b) tension/expectation ratings over time, and (c) preference or “which would you keep?” judgments. Keep those outcomes separate.

The critical test is whether the model predicts **preference among twins** after controlling for mean surprisal and familiarity, and whether its prediction generalizes across listener groups with different musical exposure. If it predicts continuation but not preference, it has learned expectation, not greatness. If it only predicts one group's preferences, it is a group-conditioned craft model, not a universal law.

## Reproduction

The complete deterministic script is in `SIMULATION_A40_predictive_prior_stress_test.py` in this directory. It uses NumPy and SciPy, fixes the seed, regenerates the training samples, fits the three non-uniform parameters, conditions each line probability on its dear class, and prints the table and rank-reversal example. It reads no external data.

**Strongest doubt:** the experiment demonstrates how easy it is to create a numerical discriminator once a prior is supplied. It does not yet demonstrate that the prior is psychologically correct or that its ranking corresponds to what listeners value. That is the next gap, not a detail to be waved away.
