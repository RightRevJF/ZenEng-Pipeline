# HOW_MUCH_THE_OUTSIDE_SETTLES.md
1 Jan 2027.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Accounting for outside facts (what the song says; who sings). Bits each fact removes; when k facts single out a tune vs leave a crowd; two songs sharing all k facts; maker freedom (A47). One line on enough-but-not-too-many.

PROVED / KNOWN / BROKEN. Mathematics only.

---

## 0. Setup

- After the walls (gates), **N** tunes remain, treated as equally sound candidates.
- An **outside fact** is a constraint that does not come from the notes alone: e.g. where a sentence’s decision falls relative to the tune’s high point; who sings which line (crowd vs one voice → bounds on leaps, extremes, long endings, entrances after rests).
- Each fact is modelled as selecting a subset of the N candidates (those compatible with the fact).

---

## 1. Bits removed by each fact

### General

If a fact is compatible with a fraction p of the N candidates (0 < p ≤ 1), it removes

    log₂(1/p)  bits

of choice (information-theoretic content of the constraint under uniform prior on the N). After the fact, **pN** candidates remain (in expectation, or exactly if the fact is a sharp cut).

For **k independent** facts with fractions p₁,…,pₖ,

    remaining  =  N · Πᵢ pᵢ
    bits removed  =  Σᵢ log₂(1/pᵢ)

If facts are **not independent** (overlapping constraints), the joint fraction p_joint ≥ Π pᵢ under positive dependence, and remaining is larger than the independent product.

**PROVED** as elementary information / counting.

### Muse’s two counts on a small space

**Space.** Lines of 8 notes over 7 pitches; one distinguished maximum (a unique highest note in the line, or in the tune). Abstract size before gates is 7⁸ = 5 764 801; after walls we take a working **N** of survivors — for illustration let N = 1024 (2¹⁰) equally sound candidates, a round number consistent with “handfuls to low thousands” after strong gates.

**Fact W (words / decision placement).** “The sentence’s decision turns before the tune’s highest note” (binary: before vs after). If the maximum’s position is roughly uniform among the 8 slots, and “before” means in the first half of the decision’s window, a crude balanced cut gives p_W ≈ 1/2. Bits ≈ 1. Remaining ≈ N/2.

More refined: if the decision is a single locus and the max is unique, the constraint “decision before max” is a half-plane in (decision-slot, max-slot) space; still order-1 bit when both are free among O(1) places.

**Fact S (who sings).** “This line is for the crowd” → penalties on leaps, extremes, long endings, entrances after rests. Model as: among the N, a fraction p_S satisfy the crowd-constraints (e.g. leap count ≤ ℓ*, no extreme held over a rest entrance, …). From Muse-style counts, crowd-safe lines are a proper subset; take p_S ∈ {1/4, 1/2, 1/8} as scenarios.

| Fact | p (scenario) | Bits removed | Remaining from N=1024 |
|------|--------------|--------------|------------------------|
| W alone | 1/2 | 1 | 512 |
| S alone, mild | 1/2 | 1 | 512 |
| S alone, strict | 1/4 | 2 | 256 |
| S alone, very strict | 1/8 | 3 | 128 |
| W and S independent, mild | 1/4 | 2 | 256 |
| W and S independent, strict | 1/8 | 3 | 128 |

**PROVED** as arithmetic on the model; the numerical p’s are scenarios, not measured.

---

## 2. When do k facts single out a tune?

**Condition.** Under uniform prior on N candidates and independent facts with fractions pᵢ,

    remaining = N · Π pᵢ  ≤  1

⇔  Σ log₂(1/pᵢ)  ≥  log₂ N.

So **k facts single out** (in expectation) when their total information reaches log₂ N bits.

- If each fact is a balanced binary cut (p=1/2), need **k ≥ log₂ N** independent bits.
- For N=1024, need ≥10 independent balanced facts to expect a unique survivor.
- For N=64, need ≥6.

**When they leave a crowd.** If Σ log₂(1/pᵢ) < log₂ N − log₂ m, at least m candidates remain in expectation. Independence fails upward (positive dependence) → larger crowd.

**PROVED.**

**Not independent in practice.** Word-placement and singer-constraints both care about high notes, long notes, and rest entrances; dependence is the rule. Then k nominal facts remove fewer bits than k independent ones, and a crowd is more likely.

---

## 3. Two songs that share all k facts — maker freedom (A47)

**A47 form.** What a judge decides + what is left to the maker = what there was to choose.

Let the walls leave N candidates for a song of a given shape. Outside facts F₁…Fₖ (the same for two songs that share “what it says” and “who sings” at the level of those facts) cut to a set R of size r = |R| ≥ 1.

- **Hard gates:** both songs are assigned a tune from R. If the engine takes “the first past the gates,” and generation order is song-independent, **both songs receive the same tune** whenever R is processed in the same order. Clones. Bits left to the maker: **0** inside R if the engine is deterministic on R.
- **If the engine draws uniformly in R:** each song gets log₂ r bits of residual choice. Two songs sharing all k facts still **share the same residual pool R**; they may draw different elements, so they need not be identical, but they cannot leave R. Distinctness probability 1 − 1/r if one draw each with replacement, etc.
- **Maker freedom in A47 terms:**  
  log₂ N  =  bits fixed by walls+facts  +  bits left in R.  
  After k facts, bits left = log₂ r.  
  **PROVED.**

**Danger.** If k is large enough that r=1, every song sharing those facts gets the **same** unique tune. The outside has over-determined the notes. If r stays ≥2, songs can still differ inside R.

---

## 4. One line — enough but not too many

**There is no single number of outside facts that is always enough and still leaves room:** enough means Σ bits ≈ log₂ N − log₂ r* for a chosen residual r* ≥ 2 (e.g. r*=4 → 2 bits of maker room); that number depends on N and on how sharp and independent the facts are. As a rule of thumb, for N in the hundreds to low thousands, **a handful (3–6) of order-1-bit outside facts** typically leave a crowd of tens to hundreds if mildly dependent, and can single out only if driven hard toward independence and balance — so **prefer soft weights or draws inside the residual pool** rather than stacking hard gates until r=1.

**PROVED** as the counting identity; the numerical “handful” is the arithmetic consequence of N ~ 2⁸–2¹² and p ~ 1/2 per fact.

---

## 5. Ledger

| Item | Status |
|------|--------|
| Bits per fact = log₂(1/p); product under independence | **PROVED** |
| Muse-style W and S on N=1024: order 1–3 bits each | **PROVED** as scenario arithmetic |
| Uniqueness when Σ bits ≥ log₂ N | **PROVED** |
| Shared facts → shared residual pool R; r=1 forces clones | **PROVED** |
| A47: log₂ N = fixed + left to maker | **PROVED** |
| Enough-but-room | No universal k; handful of soft facts + residual draw | **PROVED** as counting |
