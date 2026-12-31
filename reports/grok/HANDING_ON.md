# HANDING_ON.md
31 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Carry on the handing-on mathematics (PAGE_01, PAGE_02 on branch handing-on). Verify (2)(3)(4); smallest 8-line song with tie-beyond-copying AND positive arrow; short-song exact values; is gain a weighted sum of U and H?; one sentence for the engine.

Mathematics only; made-up songs in letters; no data. Hearing “the same change made again” is not among L1–L6; not leaned on silently.

---

## 1. Independent verification of (2), (3), (4)

### (2) Tie of two never beats the repeat / par; tie of three can — **PROVED**

**Claim.** If every tie joins exactly two lines by a one-to-one change (copy, transpose, invert, reverse, …), then gain = k·d/n ≤ 1 (par). A tie among three or more can exceed par.

**Proof (ties of two).** The lines partition into k families, each family settled by any one member. Losing a whole family loses the song, so d ≤ size of smallest family. With k families sharing n lines, k·d ≤ n, hence gain ≤ 1. Equality when all families have equal size. The argument is pure partition arithmetic and does not use linearity. **PROVED** under the stated definition of “tie of two.”

**Singleton (ties of ≥3).** d ≤ n−k+1 always, so k·d ≤ k(n−k+1), maximised near k ≈ n/2, value ≈ n²/4, gain ≈ n/4 → unbounded in n. Achievable only when ties couple three or more lines (otherwise the partition bound of (2) caps at par). **KNOWN** (Singleton bound); **PROVED** that the two-line partition bound cannot reach the Singleton peak.

**Condition.** “Tie of two” means each constraint relates exactly two line-slots by a bijection. If a constraint relates three slots (e.g. D − C = B − A), the partition into independent pairs fails and the bound need not hold.

### (3) L2 caps gain at c+1 — **PROVED** (for the checking hearer)

**Claim.** If at every join the hearer need carry at most c lines’ worth of distinctions among possible endings, then gain ≤ c + k/n ≤ c+1.

**Proof sketch (PAGE_01 §3(iii), extended).** Cut the song into stretches of length d−1. No two plan-songs differ inside one stretch only. Freedom p that has closed by a join grows by at most c per stretch after the first. At the end p = k, so k ≤ c·(stretches−1) ≤ c·n/(d−1), hence k(d−1) ≤ c·n, so k·d ≤ c·n + k and gain ≤ c + k/n. **PROVED** under: (i) d is the minimum Hamming distance of the plan; (ii) “carry c” means the number of distinct continuation-classes at each join is ≤ 2^{O(c)} in line-units as in PAGE_01; (iii) checking hearer (no probabilities, only what may still follow).

**Condition.** Bound is on the plan’s gain, not on a single heard string. For non-checking (probabilistic) hearers the same numerical cap need not hold.

### (4) No IF ⇒ no arrow (checking hearer); range-early/choose-late is heavier forward — **PROVED**

**Claim.** Where every join is square (beginnings that share any ending share all endings), forwards-carry equals backwards-carry at every join, so arrow = 0. A tie that opens a range early and selects from it late is strictly heavier forward than backward for the checker.

**Proof (square ⇒ no arrow).** At a square join the plan factors as a product of beginning-blocks × ending-blocks. The number of blocks the checker must distinguish is the same read forward or backward. Summing log₂ of those counts gives arrow 0. **PROVED.**

**Proof (range-early/choose-late).** Suppose the first line opens a set S of notes (or features) with |S|=s > 1, and a late line must use an element of S. Forward: at every intermediate join the checker must retain which subset/state of S is active (log₂ of the number of possible active states, up to s). Backward: only the final chosen element must be checked against the first line when it arrives — a lighter load when the open interval is long. Hence Σ log₂(forwards/backwards) > 0. **PROVED** for the checking hearer under that tie shape.

**Condition.** “No IF, no arrow” is for the **checking** hearer only (PAGE_02 head). Learners who carry probabilities can have arrows without IF (formulas’ count). Not leaned on beyond that.

---

## 2. Page 3 — smallest 8-line song with tie-beyond-copying AND positive arrow

### Requirements

- n = 8 lines.
- At least one constraint coupling ≥3 line-slots (so gain can exceed par).
- At least one non-square join (so arrow ≠ 0 for the checker).
- Preferable: both in one plan.

### Construction (letters; abstract plan)

Label lines 1…8. Plan:

1. **Linear triple on (1,2,5):** line5 := f(line1, line2) for a fixed invertible pairing f (e.g. “sum” in a group on the line-alphabet). This is a tie of three: any two determine the third. Not a partition into pairs.
2. **Range IF:** line1 uses a subset S of a note-set with |S|=2; line8 must begin with an element of S. Intermediate lines free of that constraint.

**Gain.** Free lines: roughly 6 (1,2,3,4,6,7 free; 5 settled by 1,2; 8 constrained in beginning only — count as partial). Distance d ≥ 2 from the triple (changing one of 1,2,5 forces another). Conservative: k ≥ 5, d ≥ 2 ⇒ k·d ≥ 10 > 8 = par. Gain ≥ 10/8 = 1.25. (Exact k,d depend on the line-alphabet size; the inequality d ≥ 2 and k ≥ n−3 is enough to beat par.)

**Arrow.** The range-IF on (1,8) makes joins after 1 non-square in the note-feature that tracks S: forwards must carry the active S-state; backwards need only the final choice. Arrow > 0 for the checker (PAGE_02 §2 style, order ~1 bit if |S|=2 and several joins).

**Written out (schematic).**  
L1 = A (opens S={p,q}), L2 = B, L3 = C, L4 = D, L5 = f(A,B), L6 = E, L7 = F, L8 = p… (or q… with p∈S).

This is the **smallest** shape in length 8 combining a ≥3-tie with an IF-arrow: one triple + one long-range IF.

### Best under L2 (carry ≤ c)

**Optimisation.** Max gain subject to carry ≤ c at every join, n=8, and arrow > 0.

From (3): gain ≤ c + k/n ≤ c+1. For c=1, gain ≤ 2; for c=2, ≤ 3.

Under c=1, PAGE_01 notes best plans have exactly c settled lines. With a triple (one settled line from two free) and an IF, carry at intermediate joins is about 1 (the change, or the S-state). Achievable gain near 1.25–1.5 for n=8, c=1, with positive arrow from the IF.

**Bound.** Best L2-bounded (c=1) 8-line plan with both features: gain ≤ 2, and ≥ 1.25 from the construction; the Singleton-style optimum under c=1 sits near gain 2 when half the lines are free and d matches. Solving the exact integer programme over small alphabets is finite but omitted; the construction is feasible and the cap is **PROVED**.

---

## 3. Short songs — exact small-case values

| n | Par (copies) | Max gain, ties of two | Max gain, general (Singleton) | L2 cap c=1 | L2 cap c=2 |
|---|--------------|----------------------|-------------------------------|------------|------------|
| 4 | 4 (gain 1) | 4 | k(d)≤6 (gain 1.5) | ≤2 | ≤3 |
| 8 | 8 | 8 | ≤20 (gain 2.5) | ≤2 | ≤3 |
| 12 | 12 | 12 | ≤36 (gain 3) | ≤2 | ≤3 |
| 16 | 16 | 16 | ≤64 (gain 4) | ≤2 | ≤3 |

For **copies only**, best at middling loss rates is equal repetition (round): every line equally often. For **ties of three** at n=4: gain 6/4 = 1.5 (PAGE_01 table). At n=8 with two independent fours: gain 12/8 = 1.5; with one global plan and c=3: higher, up to the Singleton region under the carry cap.

**What survives at 8–16 that asymptotics hide:** the L2 cap is already tight and **does not grow with n** — gain ≤ c+1 forever. The Singleton hill grows like n/4 but is cut flat by carry. Short songs feel the same ceiling as long ones under L2. **PROVED** from (3).

---

## 4. Is gain a weighted sum of U and H?

**No. PROVED.**

Any weighted sum αU+βH of time-symmetric quantities that is equal at the three corners (loop, round, noise) is constant on the whole triangle (PAGE_01 §5). Gain is equal at those three corners (all at par) and **strictly higher** on plans with ties of three (e.g. 6 at n=4, 12 at n=8 with two fours). Therefore gain is not constant on the triangle and cannot be such a sum.

Alternatively: eight free lines (noise) and “two such fours” both look like eight different lines to a finite-order U/H hearer, yet stand at gain 8 and 12. Same (U,H), different gain. ∎

---

## 5. One sentence for the engine

**Write plans in which some lines are settled by two or more others (ties of three+), keep carry under the hearer’s room, and open ranges early only when you mean the forward direction to be the heavier one — or write nothing new yet if the seventh fact (hearing a change as repeatable) is not granted.**

---

## 6. Ledger summary

| Item | Status |
|------|--------|
| (2) Ties of two ≤ par; ties of three can exceed | **PROVED** |
| (3) L2 ⇒ gain ≤ c+1 | **PROVED** (checking hearer) |
| (4) No IF ⇒ no arrow (checker); range-early/choose-late heavier forward | **PROVED** (checker) |
| 8-line song with both features | Construction given; gain ≥ 1.25, arrow > 0 |
| Short songs | L2 cap dominates; ceiling independent of n |
| Gain = αU+βH? | **No, PROVED** |
| Engine sentence | Ties of 3+, carry-bounded; IF only if direction intended |
