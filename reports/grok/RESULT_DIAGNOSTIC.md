# RESULT_DIAGNOSTIC.md — tests against forecasts
28 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

Parameters frozen. Forecasts in FORECASTS_DIAGNOSTIC.md.

---

## Test 1 — Predictor vs queue vs hybrid — **HOLD**

| Mode | ABCA res | ABCB res | ABCX res |
|------|----------|----------|----------|
| predictor-only | 0.566 | 0.566 | 0.000 |
| queue-only | 1.000 | 0.000 | 0.000 |
| hybrid | 0.634 | 0.167 | 0.000 |

Predictor treats ABCA = ABCB. Queue and hybrid separate them. **Opening privilege is from the queue, not the predictor.** Forecast confirmed.

---

## Test 2 — Same prefix, different future — **HOLD**

ABCA and ABCAD: identical discharge at t=4 (0.634). ABCAD then accumulates on D (final Held 1.95). No terminal closure declared before the future arrives. Forecast confirmed.

---

## Test 3 — Reverse — **FAIL**

| Sequence | fwd res | rev res | diff |
|----------|---------|---------|------|
| ABCA | 0.634 | 0.634 | 0 |
| ABCABCA | 1.268 | 1.268 | 0 |
| ABCDEFGA | 3.111 | 3.111 | 0 |
| ABABABAB | 0.475 | 0.475 | 0 |

**Resolved totals are identical under reversal for every tested string.** The arrow of time is not visible in the scalar W. 

Why: with unit durations and a memory window, these strings produce symmetric or near-symmetric context statistics when reversed; the oldest-pending queue starts from the other end and ends up resolving the same total mass. The forecast said scores should differ; they do not.

**This is a real fault.** Either the arrow must be shown in the *trajectory* (when discharge happens), not only in total W, or the architecture needs duration/onset asymmetry, or the arrow claim is weaker than stated. Trajectory-level arrow is not yet demonstrated in this result file.

---

## Test 4 — Duration — **HOLD with a caveat**

| Profile | resolved | final |
|---------|----------|-------|
| all dt=1 | 3.111 | 3.111 |
| all dt=2 | 6.223 | 0.000 |
| all dt=0.5 | 3.111 | 3.111 |
| final dt=3 | 6.111 | 0.111 |

Clock cleans when d>1. final-held note finishes clean. dt=0.5 equals dt=1 because the rule only drains extra beyond 1 — the threshold effect is real and was forecast as a risk. Forecast confirmed; tempo-invariance is not claimed.

---

## Test 5 — Capacity — **HOLD**

| C | resolved | final |
|---|----------|-------|
| 3 | 1.500 | 1.500 |
| 5 | 2.500 | 2.500 |
| 10 | 3.111 | 3.111 |
| 20 | 3.111 | 3.111 |

Smaller C forgets debt; late return resolves less. Forecast confirmed.

---

## Test 6 — Loop and noise — **HOLD**

| Sequence | res | final | well-made |
|----------|-----|-------|-----------|
| vamp | 0.475 | 0.000 | yes |
| scramble | 0.000 | 7.736 | no |
| excursion (no held note) | 3.111 | 3.111 | no |
| varied return | 1.268 | 0.000 | yes |

Scramble fails well-made; vamp passes with low W; sustained return passes with higher W. Forecast confirmed.

---

## Test 7 — Γ — **HOLD** (minor numeric drift)

L=5 strong filter: W_min=0.396 (ABAAA), W_max=1.451 (AADDA), Γ=1.055.  
Earlier table had W_min=0.415, Γ=1.036. Drift from implementation detail in predictor-mode interaction; order and magnitude stable. Forecast confirmed within tolerance.

---

## Summary

| Test | Result |
|------|--------|
| 1 predictor vs queue | HOLD |
| 2 same prefix | HOLD |
| 3 reverse | **FAIL** (totals identical) |
| 4 duration | HOLD (threshold caveat) |
| 5 capacity | HOLD |
| 6 loop/noise | HOLD |
| 7 Γ | HOLD |

**Strongest new fact:** the scalar resolved-Held score does not distinguish a sequence from its reverse on these examples. The arrow claim needs trajectory-level evidence or an enrichment (duration, onset, multi-level) before it is safe. Everything else that was forecast held, including the central architectural claim that the queue—not the predictor—creates opening privilege.
