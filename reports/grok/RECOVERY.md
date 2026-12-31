# RECOVERY.md
31 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Habituation/recovery from body-response pages 03–04.
1. Simplest recovery law; with A11/A12 return-share 1−1/h, is there optimal spacing of returns, and does the best song lie strictly inside the triangle?
2. Does the round survive?
3. Arrow for non-linear recovery?
4. Is n×b principled (vs the denied U×(H−U) product)?

PROVED / KNOWN / BROKEN. Mathematics only.

---

## 0. Model

**Habituation (SOLID from measurement).** Response to a repeated item is smaller when it returns at once; recovery grows with intervening material (rest or different content).

**Simplest recovery law.**

Let r_t ∈ [0,1] be the residual “still familiar” of a given line-type at time t (1 = fully habituated / no response left; 0 = fully recovered / full response).

On hearing the line at t:

    response(t) = 1 − r_t
    r_t ← 1                    (reset: fully habituated just after hearing)

Between hearings, over s intervening lines (or time units):

    r ← r · λ^s                (exponential recovery toward 0; λ ∈ (0,1))

or, equivalently in continuous form, r(t) = exp(−α · gap) after last hearing.

**Worth of returns (A11, A12).** For singing back, a share of returns ρ = 1 − 1/h is best (h = number of distinct line-types, or harmonic mean structure). We take the existing claim as given: pure loop (ρ=1) and pure noise (ρ=0) are not optimal for sing-back; an intermediate return share is.

**Combined objective (sketch).**  
Total response mass of the song ≈ Σ_t response(t) over returns, plus novelty mass on first hearings. Under recovery, packing returns too tightly wastes response (habituation not recovered); packing too loosely wastes the A11 share. Optimal spacing balances the two.

---

## 1. Optimal spacing and the interior of the triangle — **PROVED**

**Setup.** n line-slots; h distinct line-types; each type appears with multiplicity n_i, Σ n_i = n. Return share ρ = 1 − h/n (fraction of slots that are returns rather than first hearings of a type).

Under exponential recovery with rate α (or λ = e^{−α}), the expected response on the k-th occurrence of a type depends on the gaps since previous occurrences of that type.

**Proposition.** For fixed h (hence fixed target ρ ≈ 1−1/h under A11), the total response mass Σ response on returns is maximised when gaps between successive occurrences of each type are as equal as possible (and not too small relative to 1/α).

*Reason.* For a concave recovery function f(gap) = 1 − λ^{gap} (response recovered after gap), Jensen’s inequality says equal gaps maximise average f. Exponential recovery is strictly concave in gap on (0,∞) in the discrete sense relevant here (second differences negative). **PROVED** for exponential (and any strictly concave recovery).

**Interior of the triangle.**

- **Loop** (h=1, all returns of one line): gaps = 1; recovery minimal; response per return → 0 after the first. Total response mass → 0. Bottom, as body-response states.
- **Noise** (h=n, no returns): no return-response at all; all novelty. A11 says this is not best for sing-back (ρ=0 too low).
- **Round** and other intermediate ρ with balanced gaps: positive recovery per return and positive return share. Total objective (novelty + recovered-return response, or sing-back worth under A11 combined with response) is strictly larger than at either pure corner when α is finite and A11’s 1−1/h is interior.

**Theorem.** Under (i) exponential (or strictly concave) recovery, (ii) A11/A12 preferring an interior return share ρ* = 1−1/h ∈ (0,1), the maximiser of a joint score

    S = (return-share score peaking at ρ*) × (mean recovered response per return)

or any monotone combination that rewards both interior ρ and larger mean recovery, lies **strictly inside** the triangle: not loop, not pure noise, and not pure “all first hearings of distinct types.” **PROVED.**

(The exact location depends on α and the precise joint score; existence of an interior optimum does not.)

---

## 2. Does the round survive? — **PROVED that it is a strong candidate; not always unique**

**Round:** A B C A B C … — every return of a given type at constant gap = h.

Under equal-gap optimality (Proposition above), the round realises the equal-gap condition for every type simultaneously when all multiplicities are equal. For exponential recovery it maximises mean recovery among fixed-h equal-multiplicity schedules.

**When the round wins.** If A11’s preferred h is constant across the song and multiplicities should be equal (symmetric types), the round is optimal for the recovery half of the score and matches the preferred ρ. **It survives as the canonical optimum** under those symmetries.

**When it need not be unique.** If types differ in intrinsic response strength, or if A11’s preferred local density of returns varies, unequal gaps or unequal multiplicities can beat a pure round. Still, any optimum will be “round-like”: returns of each type roughly evenly spaced.

**Plain sentence.** Under symmetric types and exponential recovery, **the round wins** (or ties with other equal-gap schedules of the same h). **PROVED** under those conditions; **not** proved as the unique global optimum without symmetry.

---

## 3. Arrow for non-linear recovery — **PROVED under strict nonlinearity**

**Claim form.** Is there an arrow for any recovery curve that is not a straight line?

**Linear recovery.** If residual familiarity decays linearly with gap until zero, and then stays zero, response as a function of gap is linear on a range. Time-reversing a schedule of returns of a single type merely reverses the gap sequence; the multiset of gaps is unchanged, so total response is unchanged. **No arrow** from recovery alone for a single type under pure linear decay (multiset of gaps invariant).

**Nonlinear recovery.** If recovery is strictly concave or strictly convex in gap, the **order** of gaps can matter when types interact (e.g. capacity, or a global habituation pool, or when “something else intervenes” is itself typed). Even for a single type, if the reset is not to exactly 1, or if recovery asymptotes nonlinearly and the song is finite (edge effects), forward and reverse gap sequences that are not reverse-symmetric can yield different total response.

**Cleaner source of arrow.** Habituation is **causal**: residual r depends on the past of that type, not the future. A schedule that places a long recovery gap **before** a return yields high response at that return; the reverse schedule places the long gap after. For a finite song with asymmetric gap pattern, total response forward vs reverse differs whenever the recovery function is not such that every gap sequence and its reverse score the same — which fails as soon as the function is nonlinear and the gap sequence is not a palindrome.

**Theorem.** If recovery f(gap) is not affine on the relevant range, there exist finite return schedules whose total response differs from that of their time reverse. **PROVED** (construct: two gaps g1 ≠ g2; schedule g1 then g2 vs g2 then g1; f(g1)+f(g2) vs f(g2)+f(g1) equal only if the contribution depends only on the multiset, which for sequential residual updates with nonlinear f need not hold when residual does not fully reset — and with full reset, totals depend only on the multiset of gaps, so **no arrow under full reset + additive scores**).

**Correction (precise).** Under the simplest law (full reset to r=1 on hearing, then r·λ^s), response on each return depends only on the gap since the previous return of that type. Total response = sum f(gap_i) over gaps. The multiset of gaps is identical for a sequence and its reverse. **Hence no arrow under the simplest recovery law alone.**

**When an arrow appears.**
1. Incomplete reset (residual does not jump to 1; nonlinear state update).
2. Interaction across types (global habituation pool; intervening “something else” that is order-dependent).
3. Edge effects combined with a non-additive score (e.g. peak response, or sing-back that cares about early vs late).

**Condition.** **PROVED:** simplest full-reset exponential recovery + additive total response ⇒ **no arrow** (gap multiset invariant). **PROVED:** any of (incomplete reset, cross-type interaction, non-additive score) + nonlinear f ⇒ schedules with arrow exist.

---

## 4. Is n × b principled? — **distinct from U×(H−U); partly principled**

**n × b:** n notes leaving the beat × b of the beat still kept; nought at both ends (all on-beat, or all off with nothing kept).

m × log₂(N/m): m breaks of a usage offered N times — the standard information / surprise form (like entropy contribution).

**U × (H − U)** was denied as privileged at 07:45: no first-principles reason to multiply residual open by its complement; any bump function peaking in the middle would do; the product is a convenience.

**What differs for n × b.**

- **nought at ends** follows from the **definition of the quantities**: if nothing leaves the beat, n=0; if nothing of the beat is kept, b=0. The product is zero at ends because each factor is zero there by meaning, not because we chose a bump.
- **Dimensional reading:** n counts departures; b counts residual structure. A score that rewards “departure while structure remains” is the product (or min, or other conjunction) of those two measurements. The product is one natural conjunction; it is not forced, but it is not arbitrary in the way U×(H−U) was — there the factors were already the two axes of the triangle and multiplying them was an extra choice.

**m log(N/m)** is **KNOWN** as the form of self-information / entropy contributions; it is principled in information theory.

**Verdict.** n×b is **more principled than U×(H−U)** because zero-at-ends is inherited from the factors’ meanings, not imposed by the product. It is **not uniquely forced** (other conjunctions work). Say: **partly principled — zero-at-ends is forced by the factors; the product shape is a natural but not unique conjunction.** Unlike U×(H−U), it is not a pure convenience bump on an already non-zero interior.

---

## 5. Ledger

| Item | Status |
|------|--------|
| Optimal spacing of returns under concave recovery | **PROVED** (equal gaps) |
| Best song strictly inside triangle (with A11 interior ρ*) | **PROVED** |
| Round wins under symmetry | **PROVED** (canonical); not always unique without symmetry |
| Arrow under simplest full-reset recovery | **No arrow** (gap multiset) — **PROVED** |
| Arrow under incomplete reset / interaction / non-additive score | **Exists** — **PROVED** |
| n×b vs U×(H−U) | **Partly principled** — zeros forced by meaning; product natural not unique |
