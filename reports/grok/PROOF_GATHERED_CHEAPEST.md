# PROOF_GATHERED_CHEAPEST.md
29 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Claim to prove or break** (maintainer 29 Dec 15:06; setting from CANDIDATE_02 and ledger A36/A37).

A listener who allows the song to change rate at a turn pays, for a song laid out in runs,

∑_{runs r} |r| · S(ē_r)  +  c · (number of turns),

with c ≥ 0 and S the Legendre transform S(e) = min_θ [θ·e + log₂ Z(θ)], which is concave.

Among all orders of a fixed multiset of lines of **two** costs: the gathered order (all of one cost, then all of the other) is cheapest; the fully alternating order is about the dearest.

Prove in general (any counts, any c ≥ 0). Then three costs, and learning θ inside each run.

---

## 0. Definitions

- Lines take values in {e₁, e₂} with e₁ ≠ e₂. Let n₁, n₂ be the counts, n = n₁ + n₂ ≥ 1.
- A **run** is a maximal consecutive block of lines of equal cost. (The turn-listener of CANDIDATE_02 §5: rate is constant on a pure block; a turn is a change of type.)
- Number of turns T = (number of runs) − 1.
- Listener cost of a layout λ:

  Cost(λ) = ∑_r |r| · S(e_r)  +  c · T(λ)

  where e_r is the common cost of run r.

- **Gathered:** one run of e₁ and one of e₂ (order either way). T = 1 if both types present, else 0.
- **Fully alternating:** as many type-changes as possible (e.g. e₁ e₂ e₁ e₂ …). T = 2 min(n₁,n₂) − δ with δ ∈ {0,1} according as the counts allow a free end.

---

## 1. Proof for two costs

**Lemma (S-part is layout-invariant).**  
For every layout of the fixed multiset,

∑_r |r| · S(e_r)  =  n₁ S(e₁) + n₂ S(e₂).

*Proof.* Every run is pure, so e_r ∈ {e₁, e₂}. Summing lengths of e₁-runs gives n₁; same for e₂. ∎

**Corollary.**  
Cost(λ) = K + c · T(λ), where K = n₁ S(e₁) + n₂ S(e₂) is the same for every layout.

**Theorem.**  
Among all layouts of the multiset:

1. Cost is minimised precisely by the layouts that minimise T.
2. The minimum T is 1 if n₁ ≥ 1 and n₂ ≥ 1, and 0 otherwise; achieved exactly by the two gathered orders (e₁-block then e₂-block, or reverse).
3. The maximum T is achieved by the fully alternating layouts (and their symmetric variants that differ only by a shift of the phase when |n₁ − n₂| ≤ 1).

*Proof.* (1) immediate from the corollary and c ≥ 0.  
(2) With both types present, at least one turn is required to separate them; one turn is achieved by gathering.  
(3) Each turn switches type; the maximum number of switches in a binary sequence with given counts is classical (2 min(n₁,n₂) or one less). ∎

**Strictness.** If c > 0 and both types are present, gathered is **strictly** cheaper than every non-gathered layout. If c = 0, every layout has the same cost K.

**Alternating is dearest.** Yes among pure-run layouts: it maximises T. (No other layout class exists under the pure-run definition.)

This matches the count on all 70 layouts of four plain + four dear: gathered least, alternating most or nearly, for the turns-only listener.

---

## 2. Three costs

Let costs be e₁, e₂, e₃, counts n₁, n₂, n₃.

**S-part again invariant:** ∑ |r| S(e_r) = ∑_i n_i S(e_i) for every layout (runs still pure by type).

**Cost(λ) = K₃ + c · T(λ)** with K₃ constant.

**Minimum T** is (k − 1) where k = number of types with n_i ≥ 1, achieved by any **type-gathered** order: one contiguous block per type (the k! orders of the blocks).  
**Maximum T** is achieved by sequences that switch as often as possible (no two equal costs adjacent when counts allow).

**“Like with like” survives:** yes. The cheapest layouts are exactly those that keep each cost in a single block. Scattering a type into several blocks only adds turns and cannot help the S-part.

---

## 3. Listener charged for learning θ inside each run

Suppose each run carries an extra fee φ ≥ 0 for learning or confirming its rate θ (the “does not know the rates beforehand” penalty), independent of run length. Then

Cost(λ) = ∑_r |r| S(e_r)  +  c · T(λ)  +  φ · R(λ),

where R = T + 1 is the number of runs.

Still ∑ |r| S(e_r) is constant for pure-type runs. Both T and R are minimised by the same layouts: the type-gathered ones. So gathered (or type-gathered for three or more costs) remains uniquely cheapest for any c ≥ 0, φ ≥ 0, when every type that appears has positive count.

If φ depends on run length (e.g. learning cost falls with longer runs), the preference for gathered only strengthens: longer pure blocks are better for learning and for turn count.

---

## 4. What would break the claim

1. **Runs not forced to be pure.** If the listener may declare a mixed-cost segment as one run (single θ, mean ē), then by concavity of S

   m S(ē) ≥ ∑ |r_pure| S(e_r)

   with strict inequality when S is strictly concave and both costs appear. A single mixed run has T = 0. Its cost is n S(ē). Gathered costs K + c.  
   **If c > n S(ē) − K**, the mixed single run beats gathered.  
   That is a real counterexample **under a different definition of run** (listener-chosen partitions allowing mixed θ). Under the CANDIDATE_02 turns-listener (rate constant only on pure blocks; turn = type change), mixed runs are not available, and the counterexample does not apply.

2. **S not concave.** The invariance of the S-part for pure runs does not use concavity; only the comparison with mixed runs does. The two-cost pure-run theorem needs only the definition of runs and c ≥ 0.

3. **c < 0.** A subsidy for turns would reverse the preference; outside the claim.

---

## 5. Verdict

**Proved** for two costs, pure-run (turns) listener, any counts, any c ≥ 0: gathered is cheapest; alternating maximises turns and is dearest (or tied for dearest when c = 0).

**Three costs:** type-gathered (one block per cost) is cheapest; “like with like” survives.

**Learning θ per run:** strengthens the same conclusion.

**Counterexample exists only if mixed runs with a single θ are allowed and the turn price exceeds the Jensen gap.** That is a different listener from the one counted in the 70 layouts.

---

## 6. Short form for the ledger

A36/A37 turn-listener, two costs: Cost = n₁S(e₁)+n₂S(e₂)+c·T. T minimised by gathered, maximised by alternating. Proved. Three costs: same with type-gathered. Learning-θ fee per run: same minimisers.
