**Mantra: engine checked (Part IV-B the Wundt-Berlyne curve; Window 99; Module 11.23's repeat discount of 0.6; PR05's page; the maintainer's forward form and its failure, `studies/information/PR05/RESULT.md`); goal (a law for repetition and novelty over a whole song, derived and not fitted, so sameness can be judged from the notes); mathematics first (this page, and `reports/research_vectors/code/pr05b_pir.py`, whose built-in checks use made-up sequences only; no song has been read with it).**

# PR05b. Learning progress, done properly: the information each event gives about what comes next

## Why PR05 failed, plainly
PR05's page scored a window by how much shorter its code became after the model had learned **that same window**. A model can memorise noise, so that form rewards noise (the maintainer saw this). His forward form (the next window's code before and after) can go negative and rose under the repeat probe. Neither is a progress measure.

## The form
Take the textbook quantity the maintainer named: the information an event gives about the future, given the past (Abdallah and Plumbley 2009, "predictive information"). For each sung event x_t:

**IPI_t = KL( P(x_{t+1} | past, x_t) ‖ P(x_{t+1} | past) ) bits**, where P(x_{t+1} | past) = Σ_m P(m | past) · P(x_{t+1} | past, m).

- **Never negative**: it is a divergence.
- **Zero for noise**: if events are independent, x_t changes nothing about x_{t+1}, so the two predictions are equal.
- **Zero for a cell fully learned**: if x_t was certain given the past, hearing it changes nothing.
- **Positive only while the song teaches something learnable.** The inverted U between too simple and too complex is a consequence (both ends give zero), not a curve fitted to liking.

The model that makes P must not be able to "learn" noise. It is **Bayesian averaging over Markov orders 0 to 3**, each order with Dirichlet rows (one pseudo-event a row, spread evenly), each weighted by its prequential evidence (how well it predicted the events heard so far). Noise is best explained by order 0, so the weight goes there and the prediction stops depending on x_t. Occam's razor comes from the evidence, not from a tuned penalty.

Events: the voice's notes as (interval clipped to ±12 semitones, inter-onset ratio class among ¼, ½, 1, 2, 4); 125 symbols. Readings: **LP by tenth of the song** (mean IPI); **LATE_LP** (the last 30%); **DEAD** (share of the song's seconds with IPI under 0.01 bit).

## Constants, from the listener (H)
Memory weights each heard event, after PPM-Decay (Harrison, Bianco, Chait and Pearce 2020, fitted to listeners detecting regularity in tone sequences): **weight 1.0 while among the last 15 events; then 0.6, decaying with a half-life of 3.5 s** toward a floor w∞. The authors fit w∞ = 0 for fast tones and say the values "may well be task-dependent". A song's listener knows a refrain minutes later, so song-scale memory needs **w∞ > 0**; its value is not yet read from listeners, so **two values are fixed now, 0.1 and 0.3, and both are reported**. The order limit (3) is not a listener figure either; it is stated.

## The model's own checks (made-up sequences only; in the code)

| sequence | w∞ | LP by tenth |
|---|---|---|
| noise (random pitch and rhythm) | 0.1 | 0.07, 0.08, 0.02, 0.00, 0.00, 0.00, 0.03, 0.11, 0.04, 0.01 |
| one 8-note cell repeated 30 times | 0.1 | 0.33, 0.27, 0.21, 0.18, 0.16, 0.14, 0.13, 0.12, 0.11, 0.10 |
| the cell under a 6-step transposition rule | 0.1 | 0.44, 0.82, 0.92, 0.56, 0.71, 0.46, 0.57, 0.40, 0.46, 0.34 |
| noise | 0.3 | 0.07, 0.08, 0.01, 0.00, 0.00, 0.00, 0.02, 0.02, 0.03, 0.00 |
| one cell repeated | 0.3 | 0.32, 0.22, 0.13, 0.10, 0.09, 0.07, 0.06, 0.06, 0.05, 0.05 |
| the cell under the rule | 0.3 | 0.43, 0.79, 0.83, 0.44, 0.61, 0.37, 0.46, 0.26, 0.23, 0.15 |

Never negative; near zero for noise; falling toward zero for the learned cell (more slowly at w∞ 0.1, which forgets more); highest and sustained for learnable variation.

## What it forbids
1. A last third with LATE_LP near zero (DEAD high): the same cell repeated with nothing new to learn.
2. Material that is never learnable (near-zero IPI with high surprise): noise.
It permits early repetition and predicts varied returns once material is learned.

## Prediction (written now) and what would kill it
- **B2:** P05_repeat (the first 16 bars to length) reads **lower** LATE_LP than the original on 6 or more of 7 songs at both w∞; P05_shuffle (pitches shuffled within bars) **lower** mean LP; the tempo control unchanged (ratios are kept) on 7 of 7.
- **B1:** at P1's places, the set-aside side has the lower LP at the place.
- **Killed if** the repeat probe fails again (fewer than 6 of 7) at both w∞, or the tempo control moves.
