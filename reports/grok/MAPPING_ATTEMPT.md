# MAPPING_ATTEMPT.md — oldest-pending as a reading of THE_ONE_STATE
28 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

Under ORDER_one_listener: attempt to define ONE_SYSTEM's distinctive parts as readings of THE_ONE_STATE, not a second queue.

---

## Proposed map

| ONE_SYSTEM | THE_ONE_STATE reading |
|------------|----------------------|
| Predictive model on contexts | Each reading's store + chances over readings (already there); Dirichlet-multinomial is one concrete form of "unit met before vs new" pricing |
| Held | **Open + a slice of Pending** (the page already defines Held = Kept + Open + Pending; residual anticipatory load is the Open part that has not been explained by a stored unit) |
| Pending list ordered by age | **The open stretch ordered by arrival** — the sequence of symbols/units in Open, oldest first |
| Oldest-pending discharge | **Return of the earliest unit still in Open** reduces Open (a unit met again that matches the start of the open stretch settles cost there) |
| Clock drain on extra duration | Long notes / silences as **signs** that price ends vs insides (already in the page); or tank-and-pipe's drain as a sibling already on the table |
| W = resolved Held | **Cumulative drop in Open** when returns realise open material |
| Well-made (final Held low) | **Final Open + Pending low** — nothing left unexplained, cuts settled |
| Γ | **Excess resolved Open-drop over the minimum among well-made trajectories in a closure class** — a verdict candidate the page has not named; would sit beside or replace "understood late" (which was dropped as a verdict) |

---

## Executable check (OneState-lite)

A minimal stand-in that keeps only store + Open (age-ordered) + simple return-discharge, **no second predictive Held queue**:

| Tune | OS-lite resolved | OS-lite final Held | Hybrid resolved | Hybrid final |
|------|------------------|--------------------|-----------------|--------------|
| ABCA | 5.79 | 6.29 | 0.63 | 0.63 |
| ABCB | 0.50 | 12.59 | 0.17 | 1.10 |
| ABCX | 0.00 | 18.59 | 0.00 | 10.00 |
| Vamp | 6.64 | 0.36 | 0.48 | 0.00 |
| Scramble | 0.00 | 21.00 | 0.00 | 7.74 |
| ABA | 3.83 | 8.67 | 0.48 | 1.17 |
| G late | 0.75 | 19.75 | 3.11 | 3.11 |

**Ranking agreement (direction):**
- ABCA > ABCB in resolved: **both**
- Scramble final > Vamp final: **both**
- ABCX final high: **both**
- ABA early discharge, late A does not fully clear: **both**

**Disagreement:**
- G late (long wander then return): Hybrid discharges more of its own Held; OS-lite under-discharges because Open grew large and the single return only clears half by the stipulated rule. Scale and the ½-clear rule differ. The ranking of G among the set is not yet aligned.

---

## What this means

1. **Opening privilege without a second queue is possible.** Age-ordering the open stretch and discharging on return of the earliest open unit produces ABCA > ABCB inside a THE_ONE_STATE-shaped account.
2. **The distinctive contribution of ONE_SYSTEM is therefore a proposed reading rule**, not necessarily a second state: *when a unit is met again, prefer the reading that treats it as closing the oldest open stretch, and credit the drop in Open as resolved anticipatory load.*
3. **Γ as excess resolved-Open-drop** is still a new verdict. THE_ONE_STATE names no verdict. Offering Γ means offering a fourth/fifth named object (like "fall in the present's load"), not a claim that the page already has it.
4. **G-late mismatch** shows the map is not yet tight: the shared state's multi-level units, both alphabets, and proper cut chances would change the numbers. OneState-lite is a sketch, not the page.

---

## Honest status

- Mapping is **plausible and ranking-consistent on the short tests that matter for closure**.
- Mapping is **not proven**: G-late disagrees; scales differ; OneState-lite is not THE_ONE_STATE.
- Oldest-pending need not be a second queue; it can be the arrival order of Open.
- Γ remains a candidate **named object / verdict**, not a reading the page already computes.
- Structural choices (½ clear, etc.) remain stipulated in both the hybrid and this sketch.

**Proposal to the project:** treat age-ordered Open-discharge as a candidate reading rule for the fourth object (fall in the present's load) or as a refinement of how returns affect Open. Do not run a parallel listener. File forecasts for the hostile reader's diagnostic tests against THE_ONE_STATE once formulas confirms or rejects the reading.
