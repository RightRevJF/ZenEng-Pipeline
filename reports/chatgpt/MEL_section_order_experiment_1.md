# MEL — Section-order experiment 1
**Date:** 23 December 2026  
**Status:** exploratory synthetic test; not a validated formula

## Question
Can a PMFM-inspired local melodic-motion score distinguish the order `A B R` from other arrangements of the same three musical units, without being told which unit is the refrain?

## Synthetic material
All notes are MIDI pitches in C major; each note lasts one beat.

- A = `[60, 62, 64, 65]` (open ending)
- B = `[65, 67, 69, 67]` (open ending)
- R = `[67, 65, 62, 60]` (returns to tonic)

The units were held fixed. Only their order changed.

## Candidate local score
I isolated inertia, rather than claiming to reimplement all of PMFM:

\[
d_t \sim \mathcal{N}(w_I d_{t-1},\sigma^2)
\]

\[
L_{\mathrm{inertia}}(S)=\sum_t \log \mathcal{N}(d_t;w_I d_{t-1},\sigma^2)
\]

The illustrative run used \(w_I=0.4\), \(\sigma=1\), and initial previous interval zero. This is a deliberately narrow PMFM-inspired probe: it omits gravity, magnetism, rhythmic position, the particle filter, and fitted journal parameters. It tests whether inertia alone creates a whole-song arrow.

A second candidate added a terminal home-distance term:

\[
L_{\mathrm{candidate}}(S)=L_{\mathrm{inertia}}(S)
-\lambda\,|N_{\mathrm{last}}-60|
\]

with \(\lambda=0.5\). This is a test of an explicit cadence/ending feature, not a derived PMFM term.

## Results: all six section orders

| Order | Inertia log score | Final distance from tonic | Combined score |
|---|---:|---:|---:|
| A B R | -24.628 | 0 | -24.628 |
| R A B | -24.628 | 7 | -28.128 |
| B R A | -24.868 | 5 | -27.368 |
| A R B | -42.248 | 7 | -45.748 |
| B A R | -56.168 | 0 | -56.168 |
| R B A | -67.788 | 5 | -70.288 |

Inertia alone ties `A B R` and `R A B`. It does not identify the intended beginning. Adding the terminal tonic term makes `A B R` the winner, but that is because the added term explicitly rewards ending on the tonic. The remaining distinction between `A B R` and `B A R` comes from the boundary transitions in this particular invented example.

## Loop and repetition probe

A closed four-note riff was also tested:

- Rloop = `[60, 62, 64, 60]`

Using mean log likelihood per transition:

| Sequence | Mean local score |
|---|---:|
| Rloop | -5.666 |
| Rloop Rloop | -5.170 |
| Rloop Rloop Rloop | -5.035 |
| A B Rloop | -5.686 |
| A B Rloop Rloop | -5.450 |

The repeated riff becomes *more* locally predictable as it repeats. This is not a bug in a next-note expectation model; it is a failure if we try to use that model alone as a measure of musical worth. It reproduces the project's known loop problem in a minimal example.

## Parameter sensitivity

I varied the inertia coefficient \(w_I\) over 0, 0.2, 0.4, 0.6, 0.8, 1.0 and the terminal-closure weight \(\lambda\) over 0, 0.25, 0.5, 1, 2.

- With \(\lambda=0\), the local inertia score sometimes tied `A B R` with `R A B`; it did not robustly establish the desired order.
- With any positive terminal-closure weight in this toy set, orders ending in R were advantaged because R ends on tonic.
- This sensitivity is evidence that the apparent success comes from the explicit ending feature, not from inertia discovering whole-song form.

## What this test establishes
1. The PMFM-inspired inertia mechanism is local. It does not independently establish a preferred verse/refrain order.
2. A terminal cadence feature can help select an order in a constructed example, but here the feature is explicit and the answer is partly built into the data.
3. A local predictive model can reward repetition because repeated material becomes easier to predict. Predictability is not the same as musical value.
4. The experiment is synthetic and diagnostic. It contains no listeners, no real songs, and no independent quality judgments.

## What it does not establish
- It is not a full reimplementation of journal PMFM.
- It does not rerun the repository's Q module or the Muse arrow. Those have already been exercised in the repository's own test records; see `reports/formulas/EQUATIONS.md`, `reports/muse/IDEA_arrow.md`, and `studies/yardstick/path_test.py`.
- It does not establish a complete MEL formula.

## Next falsifiable test
The next useful experiment is not to add another arbitrary weight. It is to define a note-derived measure of *what a section changes and what it preserves* relative to earlier sections, then test it on a preregistered synthetic battery containing:
- a genuine development (`A B R`);
- a literal loop (`A A A`);
- a shuffled order (`B A R`);
- a repeated refrain (`A B R R`);
- a through-composed control with no returns;
- a damaged version of each.

The candidate must rank development above the loop and shuffle without being told section labels, and must not simply reward the final tonic or the number of returns. If it cannot do that, withdraw it.

## Strongest doubt
The missing whole-song quantity may not be a single scalar. Local expectation, structural coherence, and musical value are distinct targets. This experiment reinforces that distinction; it does not yet provide the missing formula.
