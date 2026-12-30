# THREE_ORDERINGS.md
30 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Three orderings of look-alike songs (twins): when do they agree, when must they disagree, and is one a function of another?

| Label | Formula | Source |
|-------|---------|--------|
| **(a) W** | W(x) = −∑_places (unsureness at place) × (surprise there) | reading window; Cheung et al. 2023 |
| **(b) G** | G(x) = log₂(W_orbit / w(x)) — how few twins do as well | first principles |
| **(c) says** | says(x, s) = log₂[P(s\|x)/P(s)] | dictionary (frozen as one-line math) |

Also noted: the second book B = log₂(1/h) + S(e)·[c + (1−c)·aʲ] (schematic vs veridical wear-off).

Dictionary cataloguing stops; this page uses only the one-line definition of says and the structure of W and G.

---

## 1. Domains

- **Twin class T** = orbit under G_cost = ∏_τ Sym(X_{c(τ)}) (A40): fixed form, fixed costs place by place; only the choice of order inside each cost class varies.
- W and says are real-valued functions on songs; G is defined from a weight w on the orbit (often w = rank-weight under another score, or uniform).
- “Same order on T” means: for all x, y ∈ T, score(x) ≥ score(y) ⇔ score′(x) ≥ score′(y) (ties included).

---

## 2. When W and says induce the same order on a twin class

**W’s ingredients.**  
Unsureness u_t and surprise r_t at place t are functions of a predictive distribution p_t over continuations (notes, intervals, or events). Typically:

- u_t = H(p_t) (entropy / unsureness)
- r_t = −log p_t(x_t) (surprisal)
- W(x) = −∑_t u_t · r_t   (or a monotone of that; sign conventions vary — “people like what they can foretell, and a surprise costs less where they were sure” implies high W for low surprisal in high-certainty regions, i.e. the negative sum as written)

On a twin class, form and costs are fixed, so schematic (style-wide) expectations that depend only on form/cost are constant. What still varies is **veridical** structure: the actual order, which changes local transition probabilities, ending height, contour, etc.

**says(x, s)** depends on whatever features shift P(s|x). Under the frozen dictionary line, those features are the measured signs (ending height, mode, …).

**Agreement conditions.**

1. **Same sufficient statistics.** If the predictive model underlying (u_t, r_t) is a function of the same signs that drive P(s|x) — e.g. both are monotone in ending height and mean step size on T — then W and says(·,s) are functions of one common map φ: T → ℝ^m. They then induce the same order iff both are monotone in the same linear (or common) direction on φ(T).

2. **Single dominant sign.** On four-note equal-cost twins, ending height already moves “happy” by ~0.5 bit and also changes the final surprisal under any pitch model that treats high and low differently. If ending height is the dominant varying coordinate on T, both W and says rank high-ending above low-ending for s = happy, and agree.

3. **Formal criterion.** Let φ be the joint map x ↦ (sign vector, predictive path features). W = f_W ∘ φ and says(·,s) = f_s ∘ φ. Same order on T ⇔ f_W and f_s induce the same total preorder on φ(T).

**When they must disagree.**

- **Different meaning axes.** says(·, happy) and says(·, scary) already disagree with each other when height rises (happy up, scary down in Eerola). W is a single scalar (foretellability / surprise structure). It cannot match both axes at once. So W and says(·,s) disagree for at least one s whenever the twin class varies a sign with opposite loadings on two axes.
- **Surprise vs affect.** A twin that is highly predictable (high W) may be affectively neutral; a less predictable twin may be the one that lands high and is read as happier. If predictability and the dominant affect sign anti-correlate on T, W and says disagree.
- **Schematic vs veridical.** If W is computed from a fixed schematic model (same for all twins), then u_t and the schematic part of r_t are constant on T; only the veridical match of the actual note to schematic p_t varies. says can still move with ending height even when schematic surprisal does not. Disagreement is then generic.

---

## 3. Is G a function of either?

**Definition.** G(x) = log₂(W_orbit / w(x)), where W_orbit is the size of the twin class (or a fixed reference) and w(x) is a positive weight. If w is uniform, G is constant on T. If w(x) is a decreasing function of a score ρ(x) (e.g. w = rank or w ∝ 2^{−ρ}), then G is an increasing transform of ρ and **induces the same order as ρ**.

Therefore:

- **G is a function of W** on T ⇔ the weight w is a function of W (e.g. w = e^{−W} or rank by W). Then G and W agree as orders.
- **G is a function of says(·,s)** on T ⇔ w is a function of says(·,s). Then G and says agree as orders.
- **G is not, by itself, a third independent order.** It is a re-expression of whatever score supplies w. Choosing w from W makes G ≡ W as a ranking; choosing w from says makes G ≡ says. Choosing w uniform makes G trivial on T.

**First-principles reading of G.** “How few twins would do as well” means: fewer twins score as high as x under a hidden quality. That quality must be specified; G does not invent it. So G is always a function of an underlying ρ, and on a twin class it cannot part songs that ρ does not part.

---

## 4. The second book in the comparison

B = log₂(1/h) + S(e)·[c + (1−c)·aʲ]

- log₂(1/h) depends on form (and on veridical context if h is learned from the song).
- S(e) is constant on T.
- aʲ / j depend on form (how often the line has been heard).

If h is purely schematic (form-only), B is constant on T — same wall as A40.  
If h is veridical (continuation probabilities from the actual order), B moves on T and becomes a cousin of W: both reward being able to foretell the next event. Then B and W tend to agree when both use the same predictive model; they disagree when one is schematic and the other veridical, or when the surprisal weighting differs (B uses −log h once per line; W weights surprisal by local unsureness).

---

## 5. Summary table

| Pair | Same order on T when | Must disagree when |
|------|----------------------|--------------------|
| W vs says(·,s) | Both monotone in the same dominant signs on T (e.g. ending height for s=happy) | s has opposite sign loadings from W’s predictability; or W schematic while says uses veridical ending height |
| G vs W | w is a monotone function of W | w from another score, or uniform |
| G vs says | w is a monotone function of says | w from another score, or uniform |
| B vs W | both veridical, same predictive kernel | B schematic (constant on T) or different weighting of surprisal |

**Bottom line.** On a twin class there are not three independent orders. G is always a re-ranking of an underlying score. W and says agree only when predictability and the chosen meaning axis move together; they are forced apart as soon as one asks about an axis anti-aligned with foretellability, or mixes schematic with veridical kernels. The second book B joins W when it is veridical and sits on the A40 wall when it is schematic.

**Falsifiable claim.** On the four-note equal-cost set of Mednicoff/Ho–Chubb, rank by ending height (says-happy) and rank by a veridical W (note-level surprisal × entropy) will agree on a majority of pairs; rank by a purely schematic W will not part them at all.
