# ADDITIVE_DICTIONARY_MATH.md
30 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Mathematics of a dictionary whose signs ADD. If what a line says is a sum of independent sign contributions: capacity in bits a line; how many distinct meanings twins can carry; least interaction that breaks additivity.

Dictionary rule (DICTIONARY_first_edition): says(x, s) = log₂[P(s|x)/P(s)]. Eerola et al.: signs add; 84 interaction tests null after correction.

---

## 1. Additive model

Let a line x carry k signs σ₁(x), …, σ_k(x), each σ_i taking values in a finite set A_i.

**Additivity.** For each meaning coordinate s (happy, sad, …),

    says(x, s)  =  ∑_{i=1}^k  φ_i(σ_i(x), s)   +   ε(x, s)

with ε = 0 in the ideal additive dictionary. In vector form, the meaning vector

    m(x)  =  ∑_{i=1}^k  m_i(σ_i(x))   ∈  ℝ^d

where d is the number of meaning axes kept.

The signs are the code; m is the decoded message. Additivity means the code is a sum of unary contributions — no cross terms.

---

## 2. Capacity in bits a line

**Combinatorial capacity (distinct sign-vectors).**  
If every combination of sign values can occur, the number of distinct sign-vectors is

    N_σ  =  ∏_{i=1}^k |A_i|

so at most log₂ N_σ bits per line can be written in the sign pattern itself.

From the first-edition table, treating the main measured axes as binary or ternary for a lower bound:

| Sign | Rough |A_i| |
|------|------------|
| Speed | 2–3 |
| Major/minor | 2 |
| Height | 2–3 |
| Loudness | 2 |
| Touch (articulation) | 2 |
| Ending height | 2 |
| Step size | 2 |

Product on the order of 2^7 to 3^2·2^5 ≈ 10²–10³, i.e. **about 7–10 bits a line** of raw sign-pattern capacity. That is an upper bound on what the additive code can *label*; not all combinations need yield distinct m.

**Information capacity under a distribution.**  
Let X be random under a measure on lines, S a meaning variable. Under exact additivity and independent signs,

    I(S; X)  ≤  ∑_i I(S; σ_i)

with equality when the σ_i are independent given S (or when m is a sufficient statistic built by sum). Each sign’s contribution is bounded by log₂ |A_i|. The Eerola additive model explaining 77–89% of rating variance is consistent with a large fraction of the available I(S; X) being captured by the sum of main effects.

**Practical capacity for the dictionary.**  
With five binary signs and approximately independent effects on one primary axis (happy–sad), distinguishable levels on that axis are on the order of 2^5 = 32 bins before noise, i.e. ~5 bits on that axis, less after rating noise and correlation. Multi-axis (happy, scary, peaceful, …) multiplies the message space but shares the same signs, so total capacity stays O(∑ log |A_i|), not larger.

**Summary:** additive dictionary capacity is **Θ(∑_i log₂ |A_i|) bits a line**, empirically on the order of **5–10 bits** for the measured sign set, of which a substantial fraction is already visible in rating experiments.

---

## 3. How many distinct meanings twins can carry

Twins (A40): same form, same cost sequence, different note-orders inside cost classes.

Under a purely cost-and-form judge they carry **one** meaning. Under an additive dictionary that includes cost-refining signs, they can carry more.

**Which signs part twins?**  
Cost E (dear-pair count) is fixed inside a twin class. Signs that are functions of E alone cannot part twins. Signs that refine cost can:

| Sign | Parts twins? |
|------|----------------|
| Speed, loudness, touch | No (not determined by note order of fixed length) |
| Major/minor (third) | Only if the order changes the third’s availability; often fixed by the pitch set |
| Height (mean register) | **Yes** if transposition class is not fixed |
| Ending height | **Yes** (Mednicoff/Ho–Chubb: equal-E orders with different endings lean differently) |
| Step-size distribution | **Yes** (same E, different interval widths) |
| Place×height sum (grammar line) | **Yes** |

**Count.** Let R be the set of cost-refining signs active in the dictionary. The map

    twin class  →  (σ_r(x))_{r∈R}

partitions the twin class into at most ∏_{r∈R} |A_r| meaning-bins. For the measured ending-height effect alone (binary high/low end), twins split into **2** meanings; with ending height and step-size both binary, at most **4**; with a continuous place×height score, many more, limited by listener noise.

Empirical anchor (dictionary §5): equal-cost four-note orders already differ by ~0.5 bit on “happy” from ending height alone. So twins carry **at least two** distinguishable meanings under the present dictionary, and **O(1) to low tens** under the full additive sign list — not the full 505, because many twin pairs share ending height and step profile.

**Formula.** Number of distinct additive meanings inside a twin orbit ≤ ∏_{r∈R} |A_r|, and ≤ the number of distinct values of ∑_{r∈R} m_r(σ_r) in ℝ^d, whichever is smaller.

---

## 4. When additivity fails — least interaction that breaks it

Additivity fails when there exists a measurable interaction: the effect of one sign depends on the level of another.

**Least interaction (mathematical minimal).**  
A single cross term in one meaning coordinate:

    says(x, s)  =  ∑_i φ_i(σ_i, s)  +  ψ(σ_j, σ_ℓ, s)

with ψ not separable as ψ_j(σ_j,s)+ψ_ℓ(σ_ℓ,s). The smallest such ψ is a 2×2 contrast:

    ψ(a,b) − ψ(a,b′) − ψ(a′,b) + ψ(a′,b′)  ≠  0

for one pair of signs and one meaning s. That single nonzero tetrachoric difference is necessary and sufficient to break pure additivity for that (s, {j,ℓ}) margin.

**Empirical least candidates** (from the dictionary and its sources):

1. **Height × major/minor** — the nearest misses in Eerola’s 84 tests; dictionary notes this pair. A high line in minor may not shift “happy” by the sum of high and minor alone.
2. **Speed × major/minor** — the other near miss.
3. **Ending height × mode** — plausible: a high ending on a minor line may signal something other than “happy.”

**Structural least failure of the grammar line.**  
The place×note sum assumes place weights and note weights multiply and then add across places. It fails when:

- order interactions exist beyond the weighted sum (e.g. a rise into the last note matters differently from a fall into the same last note — the dictionary finds the end’s height dominates the last leap, which is still additive in a reduced sense), or
- sign values are not defined independently of order (major/minor may depend on the whole set, not a local σ).

**When capacity formulas break.**  
If interactions are present, I(S; X) can exceed ∑ I(S; σ_i) (synergy) or fall below it (redundancy). The combinatorial upper bound ∏ |A_i| still caps the number of input patterns; the number of distinct *meanings* can only be smaller or equal once interactions fold the image of m.

**Least test that would break the dictionary’s additivity claim.**  
A single pre-registered 2×2 of (height: high/low) × (mode: major/minor) on one meaning axis, with a significant interaction term after correction. Until that appears, the additive model stands as the measured first edition.

---

## 5. Short answers

| Question | Answer |
|----------|--------|
| Capacity (bits a line) | Θ(∑ log₂ \|A_i\|), empirically ~5–10 bits of sign pattern; ~5 bits on a primary affect axis after noise |
| Distinct meanings twins can carry | ≤ ∏_{r∈R} \|A_r\| for cost-refining signs R; ≥ 2 from ending height alone; not the full twin-class size |
| Least interaction that breaks additivity | One nonzero 2×2 contrast ψ(σ_j, σ_ℓ, s); empirically height×mode or speed×mode is the first place to look |

---

## 6. Link to the wall

The additive dictionary shrinks A40’s wall exactly to the extent that it includes cost-refining signs (ending height, step size, absolute height). The group G of §3 in A40_WALL_AND_GROUP is respected by pure cost signs and broken by any cost-refinement. Additivity does not by itself shrink the wall; the *choice of signs* does. The dictionary’s measured ending-height effect is already such a refinement, and is additive with the other main effects in the first edition.
