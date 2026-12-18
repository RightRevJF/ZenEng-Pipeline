# RULE: where variation pays, and where a unit's direction is read, under the join (18 Dec, 03:50 ET, before the run)

## Two derivations, from the join's own terms
**D1. Variation pays at the landing.** The join's worth of a return is (σE)^p with 1 < p < 2.
- Two returns that each pay half the store pay 2·(E/2)^p = 2^(1−p)·E^p.
- One return that holds the store back and pays it all at once pays E^p.
- At p = 1.3, holding back is worth about 2^0.3 ≈ 1.23 times as much, before memory's fading and the foresight terms.

So a phrase that comes back **open** the first time (landing short of home: a half close on the fifth over V) and **closed** the second time is worth more than the same phrase closed both times. **This is antecedent and consequent, paid by the store's convexity.**
- Variation at the landing pays.
- Variation inside a unit, which leads nowhere, is only charged. That is what A3 found, and A3 varied a note that was not a close.

**D2. A unit's direction is read only where the unit has one.** A2 turned the free notes of each unit round. On made-up songs whose lines are drawn at random, a unit has no arrow to lose, so a coin is what the join should give. On songs the solver writes to the field, the line has the derived shape (quick rise, long fall), and turning it round should cost.

## The checks (made-up and solver songs only; the join as refrozen at 7c6fc5e2, unchanged)
- **C1 (D2):** songs from `equations.write(order, seed)`, orders A B A B and A A B A, seeds 1 to 10 (20 songs). Apply the formulas window's `variant(song, "inside_out")` (attack_jj.py, unchanged, seed 1717).
  - **Expected:** lowered on 0.8 or more.
- **C2 (D1):** the same 20 songs. In the first section, the last line's last sounding note is moved to the nearest fifth degree of the key, and the chord under it to V. Every later hearing is unchanged.
  - **Expected:** Q rises on 0.7 or more.
- **C2′ (control):** the same change made instead to the *last* hearing of that section (the song ends open).
  - **Expected:** Q falls on 0.8 or more.

**Verdict:**
- D1 stands if C2 rises on 0.7 or more and C2′ falls on 0.8 or more.
- D2 stands if C1 falls on 0.8 or more.
- One run; nothing changed after it.
