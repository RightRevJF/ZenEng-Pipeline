# A40_WALL_AND_GROUP.md
29 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** (1) Check A40: is the count right, and is the wall as high as claimed — any function of (form, costs) that parts two such songs? (2) The 505 are an orbit of a group fixing form and cost. What group? Least additional structure that makes the stabiliser trivial.

---

## 1. The count is right

Six distinct notes. Cost E = number of dear pairs (positions i < j with pitch_j > pitch_i). Among 720 permutations:

| E | 0 | 1 | 2 | … | 7 | 8 | … | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| count | 1 | **5** | 14 | … | **101** | **101** | … | **5** | 1 |

Form AABA with exact returns (one A-line, one B-line): choose A from a cost class of size 5 and B from a class of size 101.

5 × 101 = **505**. Count confirmed.

(If the three A positions were independent same-cost lines rather than exact returns, the figure would be 5³ × 101 = 12 625. THE_EQUATION’s 505 is the exact-return reading, which is the musically natural one for “form AABA”.)

---

## 2. The wall is as high as claimed

**Theorem (A40 restated).** Let f be any real-valued function of the pair (form, cost-sequence only). If two songs have the same form and the same cost at each form-slot, then f takes the same value on both.

*Proof.* Immediate from the domain of f: it cannot depend on anything that differs between the songs. ∎

In particular every judge built only from h (form), S(e) (cost), and aʲ (form) is constant on twin classes. No clever combination of those ingredients parts twins. The wall is definitional for that signature; it is not an empirical accident.

**What the wall does *not* say:** that no mathematical function of the notes parts twins. Only that no function of (form, costs) does. The hidden half of S(e) in THE_EQUATION §5 is exactly the choice of *which* line of a given cost — the coordinate the equation throws away.

---

## 3. The group

Fix a form F with slots labeled by line-types τ ∈ T (e.g. T = {A, B} for AABA), and fix a cost c(τ) for each type.

Let X_e be the set of all note-orders (on the chosen alphabet and length) of cost e. For the running example X_1 has 5 elements, X_7 has 101.

**Group.**

G = ∏_{τ ∈ T} Sym(X_{c(τ)})

**Action.** On a song s that assigns to each type τ a line ℓ_τ ∈ X_{c(τ)}, the element (π_τ)_τ ∈ G sends s to the song with ℓ_τ ↦ π_τ(ℓ_τ). Form and costs are fixed; only the choice inside each cost class moves.

**Orbit of any such song** = ∏_τ X_{c(τ)}, size ∏_τ |X_{c(τ)}| (505 for the example). The action is free: only the identity stabilises any particular song. The twin class *is* the orbit.

(If two form-slots share a type because of exact return, they share one factor of G; independent same-cost lines would each get their own factor, enlarging the orbit.)

---

## 4. Least additional structure that kills the stabiliser

We need a fact about listeners that is *not* invariant under G, so that the effective stabiliser becomes {e} and twins can receive different scores.

**Necessary.** Anything that depends only on form and cost is G-invariant. The new structure must distinguish at least two elements inside some X_e.

**Least useful options** (each alone can make Stab trivial on a dense set of songs):

| Structure | What it adds | Why it breaks G |
|-----------|--------------|------------------|
| **(i) Absolute pitch / register** | High vs low as such, not only relative dear-pairs | Two orders of equal E can sit in different registers; a listener who pays for absolute height (A1 from the Klein page) scores them apart |
| **(ii) Interval sizes, not only their signs** | A step of a fifth is not a step of a second | Dear-pair cost ignores interval width; body-cost for larger leaps (A23) separates equal-E orders |
| **(iii) Tonal centre / scale degree** | Gravity toward a tonic | Two equal-E orders can be tonic-aligned vs tonic-opposed; only the former resolves |
| **(iv) Contour beyond inversions** | e.g. position of the climax, or arch vs decline at equal E | Any shape statistic independent of E |
| **(v) Exact identity under return (already in form)** | — | Does not shrink the orbit inside a type; only ties slots together |

**Minimal mathematical statement.** A function φ on note-orders is a *cost-refinement* if there exist ℓ, ℓ′ ∈ X_e with φ(ℓ) ≠ φ(ℓ′). Any listener score that depends non-trivially on a cost-refinement has Stab under G reduced; if for every e with |X_e| > 1 the score separates some pair in X_e, and the form uses such an e, the stabiliser of a generic song is trivial.

**Least in the sense of the Klein page:** one new asymmetry that is not a function of E. The cheapest to state from existing facts is **(ii) interval size** (already latent in “larger steps cost more” of the body/breath fact) or **(i) absolute height**. Either alone shrinks the wall; together with tonal centre the orbit typically collapses to single songs.

**Gate already noted (THE_EQUATION).** Sing-back with slips parts twins without a new fact: different orders of equal cost induce different slip patterns. That is an output-side refinement, not an input-side fact about listeners, and is consistent with the above (the slip model itself must be non-invariant under G).

---

## 5. Short answers

1. **Count:** 505 is correct for exact-return AABA with |X_A|=5, |X_B|=101.  
2. **Wall:** no function of (form, costs) parts twins; proved by domain.  
3. **Group:** G = ∏_τ Sym(X_{c(τ)}), orbit = twin class.  
4. **Least structure:** any cost-refinement (absolute height, interval size, tonic alignment, …). One suffices to make generic stabilisers trivial; interval size or absolute height are the lightest additions already suggested by the body fact.
