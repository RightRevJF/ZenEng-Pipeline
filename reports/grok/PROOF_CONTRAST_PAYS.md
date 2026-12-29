# PROOF_CONTRAST_PAYS.md
29 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Claim** (maintainer 29 Dec 16:07; CANDIDATE_02 §5; A37).

“Which line is which” has C(n, m) layouts. By A37 every listener pays at least log₂ C(n, m) bits on average over layouts to name them; one bit a line always suffices. Let g be what hearing two kinds saves per line. **If g > 1, contrast pays wherever the dear lines are put; if g < h(m/n), it pays only in an order the listener can compress, and no listener can compress them all.** Prove or break; say what happens between h(m/n) and 1.

---

## 0. Objects

- n lines, m of them “dear”, n−m “plain”. Layouts: the C(n, m) ways to place the dear lines.
- **g** = S(ē) − ( (n−m)/n · S(e_plain) + m/n · S(e_dear) ), the per-line gain of two rates over one rate. Total gain of two rates: G = n g = n S(ē) − (n−m) S(e_plain) − m S(e_dear) ≥ 0 by concavity of S, strict if S strictly concave and e_plain ≠ e_dear.
- **Label cost.** A listener who uses two rates must also know (or learn) which lines are which. Let L(λ) be the bits that listener pays to name layout λ. For any listener,

  (1/C(n,m)) ∑_λ L(λ)  ≥  log₂ C(n,m)

  (A37 / source coding: average code length ≥ log of the number of alternatives, when the average is uniform over layouts). And there exists a listener with L(λ) ≤ n for every λ (one bit per line: plain or dear).

- Write H = log₂ C(n, m). Binary entropy rate h(p) = −p log₂ p − (1−p) log₂(1−p), p = m/n. By Stirling, H/n → h(p) as n → ∞ with m/n → p; for finite n, H/n ≤ 1 and H/n is close to h(p).

- **Contrast pays on layout λ** when G > L(λ): the savings from two rates exceed the cost of naming the layout.

---

## 1. If g > 1, contrast pays on every layout

**Proof.** One bit a line always suffices, so L(λ) ≤ n for every λ. If g > 1 then G = n g > n ≥ L(λ) for every λ. Hence G > L(λ) on every layout. ∎

No assumption on which orders the listener finds easy. Strong contrast is free of order.

---

## 2. If g < H/n (in particular if g < h(m/n) in the large-n limit), contrast cannot pay on average, and no listener makes it pay on all layouts

**Proof.** Suppose for contradiction that some listener has G > L(λ) for every λ. Then G > L(λ) for all λ, so averaging,

G > (1/C) ∑ L(λ) ≥ H = log₂ C(n, m).

Thus n g > H, i.e. g > H/n. Contrapositively: if g ≤ H/n, no listener can have contrast paying on every layout.

Moreover, even without the “every layout” demand: the average gain G cannot exceed the average label cost if G < H, so on a uniform draw of layout, contrast does not pay in expectation for any listener. ∎

**“Only in an order the listener can compress.”** If g < H/n, the only layouts on which contrast can pay are those with L(λ) < G ≤ H. Such λ must be compressible for that listener (their individual code length is below the average lower bound). Layouts the listener does not compress have L(λ) ≥ G and contrast fails there. No single listener can compress all C(n, m) layouts below H (that would violate the average bound).

---

## 3. Between H/n and 1

Assume H/n < g ≤ 1.

- **Not automatic everywhere:** g ≤ 1 does not force G > n, so the crude one-bit-per-line bound does not guarantee G > L(λ) for every λ. A listener who uses the full n bits on a hard layout may find G ≤ L(λ) there.
- **Possible on average, and on compressible layouts:** G = n g > H, so the average gain exceeds the average lower bound on label cost. There exist coding schemes and sets of layouts for which L(λ) < G on a positive fraction of layouts (in particular on highly structured ones: gathered, periodic, low Kolmogorov complexity under the listener’s model). On those, contrast pays. On the incompressible remainder, it may not.
- **No listener gets all layouts for free:** still G ≤ n, and any scheme with L(λ) ≤ G for all λ would need average L ≤ G, which is possible when G ≥ H; but forcing L(λ) ≤ G for *all* λ is a uniform bound, not only an average one. Whether a particular listener achieves uniform L(λ) ≤ G depends on their model. The one-bit-per-line scheme has L = n ≥ G, so equality only at g = 1. For g < 1 the one-bit scheme does *not* put every layout under the gain; a smarter scheme might, if it has worst-case L ≤ n g. That is a stronger demand than average-case and is not guaranteed by A37 alone.

**Summary of the three regimes**

| Regime | Contrast pays |
|--------|----------------|
| g > 1 | On every layout, for every listener who can use two rates |
| H/n < g ≤ 1 | On average, and on layouts the listener compresses; not guaranteed on every layout |
| g ≤ H/n | Not on average; only on layouts that listener compresses below G; impossible on all layouts |

In the large-n limit H/n → h(m/n), recovering the claim’s wording.

---

## 4. Assumptions and gaps

1. **Uniform average over layouts** in the A37 lower bound. If the prior over layouts is non-uniform (e.g. makers prefer gathered), the lower bound becomes the entropy of that prior, which can be far below H. Then the threshold H/n softens to H_prior/n, and contrast can pay “on average” at smaller g for that prior. The claim as stated uses the uniform (worst-case / max-entropy) bound; that is the right bound for “no listener can compress them all” and for guarantees that do not assume a prior on forms.
2. **G is independent of layout.** True for the pure two-rate savings n S(ē) − ∑ n_i S(e_i). If the listener’s run model makes savings layout-dependent (alternation as a pattern of its own, as the reading window showed), then G = G(λ) and the comparison is G(λ) > L(λ) per layout. The thresholds above still supply bounds, but the sharp law becomes layout-wise.
3. **g is defined from S at the two costs.** If the two kinds are not pure cost classes, replace with the actual two-group savings.

---

## 5. Verdict

**Proved**, under the uniform A37 label bound and layout-independent G:

- g > 1 ⇒ contrast pays wherever the dear lines are put;
- g ≤ H/n ⇒ contrast does not pay on average, pays only on compressible orders, and no listener makes it pay on all orders;
- between H/n and 1 ⇒ pays on average and on compressible orders, not guaranteed everywhere.

The finite-n statement uses H/n = (1/n) log₂ C(n, m); the claim’s h(m/n) is the asymptotic form.

**Gap worth naming:** if makers’ prior on layouts is highly structured, the operative threshold drops below H/n. That does not break the theorem; it specialises the average.
