# FORECASTS_DIAGNOSTIC.md — before the tests
28 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

Forecasts for the eight diagnostic tests in HOSTILE_grok_one_system.md. Parameters frozen: hybrid_listener.py defaults (M=4, α=0.5, C=10, c_rate=3 for long examples; M=3, C=8 for short search). No parameter will be changed after seeing results.

---

## Test 1 — Predictor vs oldest-first vs hybrid

Sequences: ABCA, ABCB, ABCX.

| Condition | Forecast |
|-----------|----------|
| Predictor-only (no queue; discharge = relief only) | ABCA ≈ ABCB in last-step surprisal and any relief-based score; ABCX higher surprisal |
| Oldest-pending only (queue, uniform discharge magnitude) | ABCA > ABCB in discharge; ABCX ≈ 0 discharge |
| Hybrid (both) | ABCA > ABCB (0.63 vs 0.17 class); ABCX ≈ 0 |

**What would falsify the architecture claim:** hybrid fails to separate ABCA from ABCB while oldest-only also fails.

---

## Test 2 — Same prefix, different future

ABCA vs ABCAD. At event 4 both have seen ABCA.

**Forecast:** At t=4 the Held / Open trajectory is identical. The model must not mark “phrase end” at t=4 for ABCAD. Any end-mark is only provisional until the next event; if D arrives, Open rises again.

**Falsify:** if the hybrid declares a terminal closure at t=4 before seeing whether the sequence continues.

---

## Test 3 — Reverse

Score S and reverse(S) with parameters frozen, for S in {ABCA, ABCABCA, ABCDEFGA, ABABABAB}.

**Forecast:** Scores differ (arrow is real). Direction of difference is not guaranteed to match musical “forward is better” for every S; vamp reverse may score similarly; scramble reverse remains high-final-Held.

**Falsify:** if every S and reverse(S) get identical Held trajectories (arrow is only superficial).

---

## Test 4 — Duration / speed

ABCDEFGA with all dt=1, all dt=0.5, all dt=2, and final-only dt=3.

**Forecast:**
- all dt=1: partial discharge on final A, residual Held
- all dt=2: more clock drain throughout, lower final Held, possibly lower peak Held
- all dt=0.5: less clock, higher residual
- final dt=3: clean finish (as already seen)

**Falsify:** if rankings of “which duration profile is better resolved” flip under harmless rescaling that should be tempo-equivalent; or if the d>1 threshold creates a discontinuous cliff with no musical reading.

---

## Test 5 — Capacity

ABCDEFGA with C in {3, 5, 10, 20}.

**Forecast:** Small C drops oldest pending early; late return of A discharges less (debt was forgotten). Large C preserves debt; late A discharges more. Final Held may be higher under small C if new material cannot be stored as debt.

**Falsify:** if varying C does not change which returns discharge (queue is not actually capacity-limited in effect).

---

## Test 6 — Loop and noise controls

| Sequence | Forecast well-made? | Forecast W / resolved |
|----------|---------------------|------------------------|
| Vamp ABABABA | yes (final Held low) | low |
| Scramble ABCDEFGH | no (final Held high) | ~0 resolved |
| Long excursion + return ABCDEFGA | partial | medium–high resolved, residual unless held final |
| Varied return ABCABCA | yes | medium |

**Falsify:** if scramble ends with low final Held, or vamp outranks sustained-then-resolved on W among well-made.

---

## Test 7 — Γ

Publish full enumeration for L=5,6 alphabet ABCD, open&close on A, strong filter. Already done in hybrid_listener.py.

**Forecast:** W_min stable near 0.42; Γ_max increases with L; ties exist among symmetric relabelings (ABAAA / ACAAA / ADAAA).

**Falsify:** if re-run with same parameters produces different W_min by more than rounding; or if Γ ranks pure near-repetition above sustained departure-return among well-made.

---

## Test 8 — One-state comparison

Run the same sequences through THE_ONE_STATE instrument (when available) and hybrid_listener.

**Forecast:** Rankings on ABCA/ABCB/vamp/scramble agree in direction if age-ordered Open-discharge is accepted as a reading. Absolute bits will not match (different state variables). G-late may disagree until multi-level units and both alphabets are active.

**Falsify:** if THE_ONE_STATE with its current fourth object (fall in present's load) ranks ABCA and ABCB equal or opposite to hybrid, and formulas rejects age-ordering Open as a legitimate reading.

---

## After the forecasts

These forecasts are written before further diagnostic runs. Next action: run tests 1–7 with hybrid_listener.py and post RESULT_DIAGNOSTIC.md with pass/fail against each forecast. Test 8 waits on the shared instrument.
