# IDEA_scaling — seed 10: no β term; depth pays rent on one frontier

## Source, honestly

Search-result excerpts and abstracts only; no primary text read in full, no music
data fetched, nothing invented. Voss & Clarke (1975/1978) 1/f in music/speech
and generated 1/f melodies judged most music-like; Nettheim's criticism and
later melody spectra 1 < β < 2 (mean 1.57 in the excerpt); Beauvois synthetic
fractal melodies preferred near β ≈ 1.50, a later abstract preferring the most
predictable 1/f sequences — preference does not converge on β = 1. Nelias &
Geisel (2024, abstract): pitch spectra follow 1/f^β only down to a cutoff
frequency, then plateau; autocorrelation power-law only to a cutoff of
4–100 quarter-note units. Bialek, Nemenman & Tishby (2001) predictive
information; PPM (Cleary & Witten 1984), IDyOM (Pearce), context-tree weighting
(Willems, Shtarkov & Tjalkens 1995) — variable-order prediction already exists.
Cowan on ~4 chunks; Hasson et al. (2008) temporal receptive windows; multiscale
entropy and its bias critique. Degenerate numbers below are my own script
checks on the project's made-up lines, independently recomputed.

## The idea in three plain sentences

A term scoring closeness to β = 1 is empty: 1/f in music is a fitted
description with a cutoff, β ranges 1–2, and preference optima disagree, so
scoring it would fit existing songs against the writer's ruling. What scaling
legitimately gives the one-bound system is accounting: coarse levels must
replace fine ones on a single frontier charged once against C, never each get
their own copy of the bound. Context depth is then bought with predictive gain
per unit charge at the same shadow price μ that already governs forgetting, and
the correlation cutoff the literature keeps finding is what bounded depth-rent
predicts.

## The exact quantity

Line kinds x₁…xₙ (likeness rule inherited, not solved). For context depth m,
prequential backoff prediction, past only:

- K_t = (distinct kinds before t) + 1, the +1 a new-kind slot, so the alphabet
  is never retrospective.
- p₀(x_t) = (count₀(x_t) + α/K_t) / (t − 1 + α).
- p_m(x_t) = (count_m(x_t) + α·p_{m−1}(x_t)) / (N_m + α), count_m past
  occurrences of x_t after this exact m-context, N_m past occurrences of the
  context; p_m = p_{m−1} when t ≤ m.
- α = 1, a named constant, not fitted; ordering below unchanged for
  α ∈ [0.5, 2] (checked).
- S_m = −Σ_t log₂ p_m(x_t), surprise in bits at depth m.
- Octave gain G_m = S_{m/2} − S_m for m = 1, 2, 4, … (S_{1/2} := S₀): bits
  bought by doubling context depth. The profile (G₁, G₂, G₄, …) is the
  quantity.
- Scalar Q = S₀ − S_mix, p_mix the online Bayesian mixture over depths
  {0,1,2,4,…} with prior weights w_m ∝ 2^{−m} — a named assumption, itself a
  scaling prejudice, stated not derived.

In the one state, retained context/chunk nodes form a frontier F, an antichain
cut through the context tree, and Held = Σ_{v∈F} s_v + log₂N_joint ≤ C, s_v the
inherited Kept charge, N_joint jointly consistent live readings across levels.
A parent replaces its children on F when the predictive loss ΔG is less than
μ × (charge freed). A depth-m context is retained iff its marginal gain per
charge exceeds μ.

## Which hole it fills

Not greatness, and not a new score. It replaces transition counts + phase
belief + calendar as separate registers with one depth-mixture state charged
once, and it prices three things the flat system does not: depth collapses
under load (lowest gain-density, typically deepest contexts, evicted first, so
long-lag closure discharge fails before local prediction); forgetting is
blockwise (evicting a parent loses its children together, so a chunk's
hysteresis loop area is its subtree sum); and there is a maximum useful depth
set by repeats, hence a correlation cutoff. The equal-per-octave derivation of
β = 1 — concave identical value per octave under ΣI_k ≤ C gives equal I_k by
KKT — is stated as a null: it needs octaves symmetric in value, power equal to
information, and levels independent, all three false here.

## Prediction on tiny examples, script-checked

| sequence | G₁ | G₂ | G₄ | Q |
|---|---:|---:|---:|---:|
| verse8 A B R A B R C R | 1.858 | −0.591 | −1.000 | 0.945 |
| scramble R A C B R A B R | 1.798 | −1.000 | 0.000 | 0.857 |
| pile A B A B C R R R | 1.213 | −1.000 | 0.000 | 0.476 |
| vamp R×8 | 0.655 | 0.098 | 0.016 | 0.353 |
| through-composed | 0.000 | 0.000 | 0.000 | 0.000 |
| ring A B C B A (length 5) | −1.000 | 0.000 | 0.000 | −0.366 |

Verse ranks first on Q, scramble a close second (separating them remains
conversion/appetite's job), through exactly 0, vamp positive (learning "R
again" is real gain; Q still needs the variety/appetite gate), ring negative.
Two findings against naive scaling: G₂ and G₄ are negative or zero on every
eight-line degenerate — eight lines exhibit one octave, not scaling — and
retrospective block-entropy profiles invert the ranking (through-composed
tops them), so any scale profile not charged prequentially is an estimator
artefact. On ABR repeated to 24 lines, gains are 29.35, 3.68, 0.97:
concentrated at the finest octave, nowhere near equal-per-octave.

## How it would be shown false

- Octave gains roughly equal across m on long songs counted prequentially
  revives equal allocation and kills the concentration claim.
- Load near C degrading local prediction and long-lag closure discharge
  equally kills μ-priced depth collapse, which predicts long-lag fails first.
- A coarse chunk not freeing fine charge — parent and children both held at
  full cost — kills frontier replacement.
- β ≈ 1 with no plateau over more than four decades, preference peaking at
  β = 1 with interval distribution controlled, revives β as law.
- Posterior depth weights unrelated to where closure load-falls occur makes Q
  bookkeeping, not mechanism.

## Strongest doubt

Renaming, severe. G₁ is transition predictive information the participant
already counts; the mixture is PPM/CTW with a geometric depth prior; frontier
is chunking in tree dress; calendar already prices nested cycles and loci
addresses. Added to the current score, Q double-counts. Its only non-renaming
content is as a replacement — one depth-mixture state charged once, μ pricing
retention — and even then suffix contexts cannot express phase structure
("three lines ago, whatever intervened"), which ring and second-cycle
phenomena seem to need. The depth prior smuggles in the scaling it tests.

## Why it must be so

Not because spectra slope. A finite participant covering a long song with one
bound must let coarse structure stand in for fine detail it cannot also hold,
and must stop buying depth where repeats stop paying for it. One frontier,
depth at rent μ, and a cutoff where the rent stops paying are arithmetic of
the bound, not customs of songs that exist.
