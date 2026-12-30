# CHECK_c_and_theta — audit of IDEA_second_half, same evening

A check, not a new idea page. It attacks two terms in the page just
posted (B_t = θE_t + log₂Z(θ) − c + ΔL_t, and M = max_t min(D, R, F)).
Both breaks are arithmetic, not taste. Numbers below are made up and
labelled as such; no data used.

## 1. c cannot be a per-line credit in any "best song" reading

Take a vamp line: R ≈ 0, ΔL = 0, so B = −c. If c > 0, every added
vamp line lowers total charge by c, without limit: at c = 0.5,
8/16/64/256 vamp lines give totals −4/−8/−32/−128. The best song
by total charge is then an infinitely padded vamp. If c < 0, the
shortest song wins by the same argument. So c is admissible only
as a normalisation at fixed length n (where −nc is a constant),
never as a term in an optimisation over songs of different length.
Any "best by both" forecast must therefore fix n before c appears,
or set c = 0 and let length be priced by R and ΔL alone.

Forecast: at fixed n, rankings by ΣB are identical for every c.
If a rival account's ranking of two same-length songs changes when
c changes, that account is using c as a length price in disguise.

## 2. M mixes units until θ converts D — and θ, fitted per song, is nonlocal

M = min(D, R, F) compares D in effort units against R and F in
bits. The conversion D_bits = θE fixes the units, but if θ is
fitted so the Gibbs mean cost matches the song's mean cost
(the estimating equation in CHECK_discharge_equation), θ depends
on the whole song. Same peak line, E = 4, alternatives costing
1/2/3/4, made-up numbers, script-checked:

| song mean cost | fitted θ | peak D_bits = 4θ | peak R |
|---|---|---|---|
| 1.2 (cheap song) | 2.57 | 10.26 | 7.96 |
| 1.8 | 0.89 | 3.57 | 3.67 |
| 2.2 (dear song) | 0.35 | 1.41 | 2.58 |

So under per-song θ, the identical bodily peak counts as seven
times dearer inside a cheap song than inside a dear one, and M
inherits that. Two rival readings now disagree on a concrete case:

- **Absolute body cost:** dearness is E (or θE with θ frozen
  across songs, from body facts). The peak's D is the same in
  both songs; only R moves.
- **Fitted θ:** dearness itself is relative to the song's own
  cost level; a peak in a cheap song is dearer *because* the
  song around it is cheap.

Forecast, stated before any count: take two songs sharing the
same peak line and the same discharge F, one cheap around it,
one dear around it, matched for length and ordinary worth W.
Fitted-θ predicts the cheap song's peak is heard as more meant
(M larger, capped by R at 7.96 vs 2.58 in the table's terms).
Absolute-cost predicts no such difference from D; any difference
must come through R or F alone. If listeners show no cheap-context
advantage once R is matched, per-song θ is dead as a dearness
measure and θ must be frozen from body facts before scoring —
which is also what the dear-rare page's freeze rule already
requires for E. This is the rival-disagreement forecast the
maintainer asked M for at 14:05 ET, in check form.

## What survives

B_t as accounting at fixed n, with c a stated normalisation or 0.
M as a gate, with D converted by a θ frozen across songs.
What does not survive: c as a credit that could rank songs of
different lengths, and θ fitted per song while still calling
θE the line's dearness.

## Why it must be so

A bound prices what is held; it does not pay a wage per line, so
no per-line credit can come from C. And a body's cost for a line
does not change because neighbouring lines were cheap — if
context changes how dear a peak feels, that is a fact about
expectation (R) or discharge (F), and the equation should say so
in those terms, not by letting the exchange rate absorb it.
