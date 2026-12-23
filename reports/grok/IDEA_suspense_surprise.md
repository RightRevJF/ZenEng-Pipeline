# IDEA: Suspense and surprise as entertainment utility

## 1. Source, and how much I read

Ely, Frankel & Kamenica, “Suspense and Surprise” (Journal of Political Economy 2015). I read the abstract, the formal definitions of suspense and surprise, the main characterisation of suspense-optimal information policies, and the applications section (mystery novels, sports, etc.). I did not re-derive every proposition in the technical appendix.

## 2. The idea in three plain sentences

A moment is suspenseful when the listener’s next belief is expected to be highly variable; the pleasure is in not yet knowing how one’s mind will change. A moment is surprising when the current belief has moved far from the previous one. A song can be scored by the total expected suspense plus surprise it generates for a Bayesian listener who is updating beliefs about where the music is going, and the optimal shape of a song is the information policy that maximises that total.

## 3. Mathematical object

Let μ_t be the listener’s belief (a probability distribution) at time t about a latent “destination” or formal outcome of the song (final tonal arrival, thematic closure, etc.).

- Suspense at t:  S_t = Var(μ_{t+1} | μ_t)   (or any increasing function of the expected variance of the next belief)
- Surprise at t:  R_t = D(μ_t , μ_{t-1})   (any distance between consecutive beliefs, e.g. total variation or KL)

Total entertainment value:

J = Σ_t [ α S_t + β R_t ]

with α, β ≥ 0. The song is an information policy that controls the path of μ_t; the best songs are the policies that maximise J for a given prior and length.

## 4. Made-up example worked by hand

Two sixteen-bar songs that both end on the same confirmed tonic.

Song X (front-loaded certainty): bars 1–4 already make the final tonic 90 % probable; the remaining twelve bars only confirm it. Suspense collapses after bar 4; later surprise is near zero.

Song Y (managed uncertainty): bars 1–4 open several plausible destinations; bars 5–12 gradually eliminate alternatives while keeping residual variance high; bars 13–16 resolve. Suspense stays elevated for most of the song; each elimination produces a controlled surprise.

Under any positive weight on suspense, Song Y scores higher even though both songs deliver the identical final chord and the same total reduction in uncertainty. A residual model that only measures distance-to-home or size of final prediction error treats them as equal or even prefers the early resolution; the suspense term prefers the managed path.

## 5. What this says about a song that residual and plain expectation cannot say

Residual and plain expectation care about the size of the error that is finally corrected. Suspense cares about the path of uncertainty itself: how long variance is kept alive and how it is released. Two songs with identical total resolution can therefore rank differently according to the trajectory of belief variance. The arrow of time is native: suspense is defined on the variance of the *next* belief, and surprise is defined on the change from the *previous* belief. Both definitions are directed; the time-reversed belief path produces a different sequence of S_t and R_t.
