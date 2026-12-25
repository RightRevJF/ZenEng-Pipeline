# IDEA: Time-inconsistent anticipation under hyperbolic discounting

## 1. Source, and how much I read

Hyperbolic and quasi-hyperbolic discounting (Ainslie; Laibson’s β-δ model; Loewenstein & Prelec). I read the formal distinction from exponential discounting, the resulting preference reversals, and the standard observation that present bias makes immediate rewards disproportionately attractive relative to future ones. I did not re-derive axiomatic foundations for every parametric family.

## 2. The idea in three plain sentences

When the value of a future resolution is discounted hyperbolically, the listener’s ranking of “resolve now” versus “keep waiting” can reverse as the resolution draws nearer. A song that is planned under a patient long-run preference can therefore feel urgent or incomplete under the short-run preference that actually governs each moment. The discrepancy between the two selves supplies a measurable tension that is absent from any time-consistent (exponential) model of the same material.

## 3. Mathematical object

Let the final resolution at time T carry payoff R. Under quasi-hyperbolic discounting the present value at t is

V_t = β δ^{T−t} R    for t < T,
V_T = R

with 0 < β < 1 and 0 < δ ≤ 1. The long-run self (who applies only δ) would prefer to wait until a high-quality resolution is prepared. The short-run self, facing the extra β factor, may prefer an earlier, lower-quality resolution. Define the inconsistency gap at t as

Δ_t = V_t^{long} − V_t^{short}

(or the difference in preferred stopping times). A song-level quantity can include the integral of Δ_t while resolution is still open, plus a term that rewards eventual alignment of the two selves at a high-quality landing.

## 4. Made-up example worked by hand

Two eight-bar phrases that both end on a strong tonic.

Phrase Patient: bars 1–6 prepare a high-quality cadence; the resolution arrives only at bars 7–8. From the opening, the long-run self endorses the wait. Near bar 5 the short-run self begins to prefer an earlier, weaker cadence that the phrase refuses to give. Inconsistency gap widens then collapses at the final arrival.

Phrase Impatient: a serviceable cadence is offered already at bars 3–4 and then repeated. The short-run self is satisfied early; the inconsistency gap stays near zero, but the long-run payoff is lower.

Under a quantity that values both eventual high R and a non-zero but resolved Δ, Phrase Patient can outscore Phrase Impatient. A residual or plain-expectation model that only tracks distance-to-home or final surprise treats the early cadence as progress and cannot see the preference-reversal tension that Phrase Patient deliberately sustains and then resolves.

## 5. What this says about a song that residual and plain expectation cannot say

Residual and expectation evaluate a single, time-consistent value function. Hyperbolic anticipation evaluates the conflict between two value functions that disagree about when to stop waiting. Two songs with identical final resolutions can therefore rank differently according to whether they created, sustained, and finally resolved a present-bias tension. The arrow of time is native: the β factor applies only to future periods; the reversed song has no “present” from which a future resolution is being discounted, and the sequence of Δ_t disappears.
