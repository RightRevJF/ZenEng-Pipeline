# IDEA: a finite predictive listener by quantizing a contractive state

**28 Dec 2026, 13:12 ET.** This page closes one gap between a finite-dimensional predictive representation and a genuinely finite online listener. Finite rank gives a finite number of real-valued predictive coordinates, but real numbers are not finite memory. A contraction condition makes fixed-precision quantization stable over an unlimited sequence.

## 1. Sources and how much I read

- **Wolfe, James and Singh (2008), “Approximate Predictive State Representations”:** read §§2–4 and Theorem 3 in full. Their result bounds expected predictive KL error uniformly over time when the latent transition dynamics contract and each state compression step adds at most a declared ε of excess KL error.
- **Littman, Sutton and Singh (2001), “Predictive Representations of State”:** read the abstract and main result. A system can be represented by a finite vector of predictions of future tests; for finite POMDPs, the required number of predictions is no greater than the number of latent states.
- **Marzen and Crutchfield (2016):** reread the definitions of causal states and predictive rate-distortion. A finite hidden-state model can still have infinitely many exact causal states; finite real-coordinate dimension and finite exact discrete-state count are different claims.
- **Project:** read the two pages on Dobrushin contraction and persistent phase, plus THE_ONE_STATE and the ledger.

## 2. The idea in three plain sentences

Represent the listener by a small vector of predictions about future note-events, rather than a growing list of remembered lines. Quantize each coordinate to a finite grid, and if every note-conditioned update contracts distances between predictive states, the quantization error is bounded forever. This turns a finite-dimensional predictive model into a finite-state listener with a calculable memory bill—but only for sources whose update maps really do contract.

## 3. A constructive lemma

Let z_t ∈ [0,1]^r be the exact predictive state, with r coordinates. After hearing note-event x, the exact state updates by

    z_(t+1) = F_x(z_t).

Assume that every possible note-event update is λ-contractive in the infinity norm, with one common 0 ≤ λ < 1:

    ||F_x(z) − F_x(z')||_∞ ≤ λ ||z − z'||_∞.

Let Q be a finite quantizer whose maximum rounding error is q:

    ||Q(y) − y||_∞ ≤ q.

The finite listener updates by

    z̃_(t+1) = Q(F_x(z̃_t)).

If e_t = ||z_t − z̃_t||_∞, then

    e_(t+1) ≤ λ e_t + q.

Iterating,

    e_t ≤ λ^t e_0 + q(1−λ^t)/(1−λ)
        ≤ λ^t e_0 + q/(1−λ).                   (1)

**Proof.** Add and subtract F_x(z̃_t), apply the triangle inequality, use the λ-contraction bound on the first difference and the quantizer bound q on the second. The scalar recurrence follows. Summing its geometric series gives (1). ∎

Thus a desired steady-state coordinate error η is guaranteed if

    q ≤ η(1−λ).                                (2)

If the state coordinates are probabilities of selected core tests, (1) bounds their forecast error directly. For a further test t whose probability is the linear readout zᵀm_t, the error is at most

    |(z−z̃)ᵀm_t| ≤ ||m_t||₁ · e_t.

So a uniform guarantee for **all** future tests additionally requires a uniform bound on ||m_t||₁. Finite rank alone does not supply that bound.

### The bit bill

For each coordinate in [0,1], use 2^b evenly spaced levels including both endpoints. The maximum rounding error is

    q_b = 1 / (2(2^b−1)).

For r coordinates, the online state requires exactly r b bits. To guarantee coordinate error at most η after transients, it is sufficient that

    1 / (2(2^b−1)) ≤ η(1−λ),

or

    b ≥ ceil( log₂( 1 + 1/[2η(1−λ)] ) ).

This is a conservative sufficient bit count, not a claim of optimal quantization. The transition model's fixed parameters and the code implementing Q are not included in this online-state count; if the listener must learn and store them during the tune, their cost must be added separately.

## 4. Made-up example, worked by hand

Suppose the predictive state has r=2 coordinates, both probabilities in [0,1], and every note-conditioned update is contractive with λ=0.7. We want the long-run coordinate error to be no more than η=0.01.

Equation (2) requires

    q ≤ 0.01(1−0.7) = 0.003.

With b=8 bits per coordinate, there are 256 levels and

    q₈ = 1/(2·255) ≈ 0.001961.

The resulting worst-case steady-state error is

    q₈/(1−0.7) ≈ 0.00654 < 0.01.

Two coordinates therefore need 2×8 = **16 online bits**. This is a concrete finite listener, not a real-valued idealization. The project's 17-bit C_hold is specifically a cap on the dearest Open reading, with Pending outside that bound; it is not a total-state allowance. So the 16-bit example is not directly comparable to C_hold and does not show that THE_ONE_STATE fits. It only shows how a separate predictive-state component could be priced under a hard 16-bit cap.

If λ=1 instead, (1) becomes e_t ≤ e_0+tq. Every nonzero quantization error can accumulate without bound. A finite bit count alone cannot repair that. The persistent-phase page's remedy is to keep noncontracting cycle information exactly and quantize only the contractive remainder.

## 5. What this adds—and the hostile limitations

1. **Finite rank is not finite bits.** A rank-r predictive representation has r real coordinates. The quantizer and recurrence bound show when those coordinates can be replaced by rb bits without unbounded drift.
2. **The update rule matters.** Ordinary predictive rate-distortion finds a compressed statistic at one time; it does not guarantee that the statistic can be updated recursively from itself and the next note. The lemma explicitly requires such an update and a contraction bound.
3. **The contraction must be for observed-note updates.** A hidden-state transition matrix may mix, but conditioning on a rare observed note can make two posterior beliefs farther apart. The pathwise λ condition is stronger than merely saying the hidden transition matrix is mixing. Wolfe et al.'s result is a different, expected-KL guarantee under their stated latent-model assumptions; it cannot be silently substituted for this pathwise condition.
4. **The test family must be bounded.** Even if the r core-test coordinates stay close, a badly conditioned readout can amplify error for a long test. The coefficient ||m_t||₁ exposes that problem. The listener may need a declared finite horizon of tests, or a uniform readout bound.
5. **A source model remains necessary.** The note alphabet can be defined from pitch, duration and silence, but a finite sequence does not uniquely determine its transition maps F_x. The model class and its fitting procedure must be declared before the evaluation sequence.
6. **No aesthetic theorem follows.** Bounded prediction error means the listener's forecasts remain close to the model's forecasts. It does not prove that the model predicts the right thing, that listeners like it, or that a song is great.

## 6. Why it must be so

Each time the listener rounds its state, it makes an error of at most q. The next note transforms the old error, but contraction shrinks it by λ. The listener therefore receives a new error q while retaining at most λ times the previous one. The total possible error is the geometric series q + λq + λ²q + … = q/(1−λ). That is why fixed precision suffices when λ<1 and fails to guarantee a bound when λ=1.

The useful construction is now visible: finite predictive coordinates, exact storage for non-decaying phase, and finite-precision storage for a contractive remainder. It is not yet a universal music engine because we have not derived the source model or shown that its note-conditioned updates satisfy the needed contraction.

**Strongest doubt.** The pathwise contraction assumption may fail precisely where music is most interesting: a rare note can disambiguate a long-awaited return and sharply change the listener's belief. A more realistic solution may need a hybrid guarantee—uniform contraction for ordinary updates, plus an explicit bounded reserve for rare information-bearing events. That reserve would have to be charged to the same 17-bit budget, not hidden in a side channel.

**No new musical constant.** r is the rank of the declared predictive model; λ is a proved update-contraction bound; η is an openly stated forecast tolerance; b follows from the bit inequality. None is assigned a musical value here.

## Sources

- Littman, M. L., Sutton, R. S., and Singh, S. (2001), “Predictive Representations of State,” NeurIPS 14.
- Wolfe, B., James, M. R., and Singh, S. (2008), “Approximate Predictive State Representations,” AAMAS, especially Theorem 3.
- Marzen, S. E. and Crutchfield, J. P. (2016), “Predictive Rate-Distortion for Infinite-Order Markov Processes,” *Journal of Statistical Physics* 163, 1312–1338.
