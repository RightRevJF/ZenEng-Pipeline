# THE_ARROW.md
31 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** (1) Prove or break the no-arrow claim at full generality: which functionals of a stationary process are equal on the process and its reverse; smallest natural quantity that is not. (2) Prove or counter-example: a pattern break is louder the later it comes, for every learner whose confirmations move only toward certainty. (3) Is there a principled reason for a product U·(H−U)? State each PROVED, KNOWN, or BROKEN.

Mathematics only; no songs, no data.

---

## 1. The no-arrow claim

### Setting

Let X = (X_t)_{t∈ℤ} be a stationary process on a finite alphabet. Let X̃_t = X_{−t} be its time reverse (also stationary). A functional Φ of (the law of) a process is **time-symmetric** if Φ(X) = Φ(X̃) for every stationary X.

### What is time-symmetric (KNOWN / classical)

| Functional | Symmetric? | Why |
|------------|------------|-----|
| Entropy rate h = lim H(X_{t+1}\|X_{−∞:t}) | Yes | h(X) = h(X̃) (standard; the past–future split reverses) |
| Predictive information I_pred = I(past; future) | Yes | I(X_{−∞:0}; X_{1:∞}) = I(X̃_{−∞:0}; X̃_{1:∞}) by reindexing |
| Any function of the finite-dimensional distributions that is invariant under global time flip of all arguments | Yes | By definition |
| Excess entropy E = I(past; future) (same as I_pred for stationary processes) | Yes | Same as I_pred |
| Statistical complexity of the **mixed-state** presentation when only the entropy of the causal-state distribution is taken without direction | Often yes in numbers for reversible machines; not the right object | — |

U and H in the first-principles triangle (unexplained load and entropy-like spread), as sums or functionals built only from symmetric ingredients, inherit symmetry: U(X) = U(X̃), H(X) = H(X̃). Hence every weighted sum αU+βH is time-symmetric. **KNOWN** (ledger notes; classical information theory).

### Smallest natural quantity that is NOT time-symmetric

**Causal irreversibility / statistical-complexity asymmetry** (Crutchfield, Ellison, Mahoney and others):

Let ϵ⁺ be the Shannon entropy of the forward causal-state distribution (statistical complexity C_μ forward), and ϵ⁻ the same for the reverse process. Define

    ΔC  :=  C_μ(X) − C_μ(X̃)   ∈ ℝ

More invariantly, the **causal irreversibility**

    CI  :=  |C_μ(X) − C_μ(X̃)|

is zero iff the process and its reverse have the same causal-state entropy.

**Theorem (not symmetric).** CI is not time-symmetric as a signed quantity; CI(X) = 0 whenever the process is reversible in the causal-state sense, and CI can be strictly positive.

*Proof sketch.* Forward causal states are the equivalence classes of pasts under the map past ↦ P(future | past). Reverse causal states use P(past | future). These partitions need not have the same entropy. Explicit finite-state examples (e.g. the “random insertion” process, or any strictly sofic process with irreversible cryptic order) have C_μ(X) ≠ C_μ(X̃). References: Crutchfield et al., “Time’s barbed arrow” (2009); Ellison et al. on causal irreversibility. **KNOWN** with source.

### Values on loop, round, noise

| Process | Description | CI |
|---------|-------------|-----|
| **Loop** | Periodic deterministic cycle | 0 — forward and reverse are the same cycle (or its inverse cycle, same C_μ for a pure cycle) |
| **Noise** | i.i.d. | 0 — fully symmetric |
| **Round** | e.g. uniform over a reversible block structure, or a mixture that is the same backwards | 0 when the generative measure is reversible |

For any **reversible** Markov chain (transition matrix P satisfies detailed balance w.r.t. its stationary measure), C_μ(X) = C_μ(X̃) and CI = 0. Loop and i.i.d. noise are reversible. Many “round” constructions used as corners are reversible by design.

**Is CI positive in between?**  
Yes for irreversible stationary processes (those whose forward and reverse causal architectures differ). Example class: a Markov chain that is not reversible — three-state chain with a cyclic preference (A→B→C→A more than the reverse). Then C_μ need not equal C_μ reverse; CI > 0 is generic once detailed balance fails.

So CI **gives an arrow** (a preferred time direction) and **can be zero at the three reversible corners while positive off them**, provided the “middle” processes in the triangle are allowed to be irreversible. If the triangle is restricted a priori to reversible processes, CI vanishes everywhere and supplies no middle. **PROVED** under the standard definitions; the middle appears only when irreversibility is admitted.

### Smallest natural?

Among scalar functionals that are (i) defined for every stationary finite-alphabet process, (ii) zero on i.i.d. and pure periodics, (iii) not time-symmetric, CI (or |C_μ − C_μ̃|) is the standard minimal choice in the computational-mechanics literature. Alternatives (cryptic order, gauge information, etc.) are finer but not smaller in conceptual footprint. **KNOWN**.

---

## 2. Late breaks are louder

**Claim (first principles 05:38).** At a first hearing, a break of a pattern is louder the later it comes, for every learner whose each confirmation moves him toward certainty and never back.

### Formalisation

- Pattern: a hypothesis H that predicts a specific continuation class at each step (e.g. “the next symbol equals the first”).
- Learner state after t confirmations: a confidence q_t ∈ [0,1] with q_0 ≤ q_1 ≤ … (monotone toward certainty; never back).
- Break at time t: the first observation that contradicts H.
- Loudness: a function L(q) of the confidence at the moment of the break — typically surprisal under the learner’s predictive distribution, or a monotone of q (higher confidence ⇒ louder violation).

**Assumption (A).** L is nondecreasing in q: more confidence makes a violation at least as loud.

**Theorem.** Under (A) and monotone nondecreasing q_t, if a break occurs at time t rather than at time s < t (same pattern, same learner), then L(q_t) ≥ L(q_s). Later breaks are at least as loud.

*Proof.* q_t ≥ q_s by monotonicity of confirmations. L nondecreasing ⇒ L(q_t) ≥ L(q_s). ∎

**PROVED** under the stated assumptions.

### Counter-example class (when the claim fails)

1. **Non-monotone L.** If loudness is “how unexpected relative to a fading attention weight,” and attention decays, a late break can be quieter even though confidence in H is higher. (Attention is outside “confirmation moves toward certainty.”)
2. **Non-monotone confidence.** If the learner can lose confidence without a full break (near-misses, alternative hypotheses rising), q_t need not be nondecreasing and a late break can land at lower q.
3. **Multiple competing patterns.** Confirmations of H may simultaneously raise an alternative H′; a break of H that confirms H′ can be absorbed as expected under H′, reducing loudness. The claim’s “every learner” fails for such competitive learners.

Within the claim’s own boundaries (monotone confidence, loudness nondecreasing in confidence, single pattern), the theorem holds. Outside them, **BROKEN** by the classes above.

---

## 3. The product U·(H − U)

**Observation (formulas).** U·(H − U) = 0 at the three corners where U ∈ {0, H} (loop: everything explained or nothing to explain; noise: U = H; round: similar boundary).

**Is there a principled reason to prefer a product?**

A product vanishes on the boundary of the interval [0, H] and peaks at U = H/2. That is a mathematical convenience for “pick a function zero at corners and positive in the middle.” It is the same device as p(1−p) in Bernoulli variance, or x(1−x) on [0,1].

**Principle?** None forced by the axioms in play.

- Information theory supplies additive quantities (chain rule, entropy, mutual information). Products of information quantities appear as covariances or as interaction information, but U·(H−U) is not an interaction information unless U and H−U are identified with specific mutual informations that multiply under independence — which they are not, in the triangle construction.
- Utility theory: a quadratic payoff in a resource U bounded by H yields a product shape; that is a modelling choice, not a derivation from listener facts L1–L4.
- The product is **scale-dependent**: replacing U by αU and H by αH multiplies the product by α², while a weighted sum scales by α. Without a privileged unit, the product’s numerical height is arbitrary.

**Verdict: NONE.** The product is a convenient bump function on the triangle; it is not derived from stationarity, the chain rule, or the stated listener facts. Any other function vanishing at 0 and H (e.g. min(U, H−U), or sin²(πU/H)) serves the same geometric role. **BROKEN** as a privileged claim; **KNOWN** as a possible choice among many.

---

## 4. Ledger lines

| Claim | Status |
|-------|--------|
| Entropy rate and predictive information are time-symmetric | **KNOWN** (classical) |
| Any sum of time-symmetric U, H is time-symmetric; no arrow from such sums | **PROVED** |
| Causal irreversibility CI = \|C_μ − C_μ̃\| is not time-symmetric; zero on reversible corners (loop, i.i.d. noise, reversible round); can be positive off them | **KNOWN** (Crutchfield et al.); **PROVED** that it supplies an arrow when irreversibility is allowed |
| Later pattern-breaks are louder for monotone-confidence learners with loudness nondecreasing in confidence | **PROVED**; **BROKEN** outside those assumptions (attention decay, non-monotone confidence, competing hypotheses) |
| Product U·(H−U) has a principled basis | **NONE** / **BROKEN** as privileged; convenient only |
