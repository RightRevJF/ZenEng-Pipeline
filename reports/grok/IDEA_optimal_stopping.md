# IDEA: Optimal stopping — when continuing to wait is itself the decision

## 1. Source, and how much I read

The classical secretary problem and the broader theory of optimal stopping (Karlin & Robbins; Ferguson’s survey). I read standard expositions of the 1/e rule, the look-then-leap strategy, and the continuous-time formulation in which the optimal threshold satisfies a simple differential equation. I did not re-derive the full dynamic-programming solution for every variant with recall or with unknown n.

## 2. The idea in three plain sentences

In any sequence that must eventually resolve, there is a point at which the rational policy switches from pure observation to readiness to accept the next sufficiently good event. The value of the whole sequence includes the value of having waited long enough to form a reliable threshold. A song can be scored by how well its internal “stopping time” — the moment a listener would commit to a formal or emotional landing — matches the optimal threshold for the uncertainty it has itself created.

## 3. Mathematical object

Let the song generate a sequence of candidate “arrivals” (possible cadence points, thematic returns, points of maximal tension). After observing the first fraction x of the material, the listener forms a threshold τ(x) equal to the best candidate seen so far. From that point the song is scored by whether the next candidate that exceeds τ(x) appears, and by how cleanly it does so. The classical optimum is x* ≈ 1/e; the associated success probability is also ≈ 1/e. A rough song-level quantity is therefore

J = f( actual stopping fraction − 1/e ) + g( quality of the accepted arrival relative to the observed threshold )

where f penalises stopping much too early or much too late, and g rewards a clear exceedance of the threshold that the song itself trained.

## 4. Made-up example worked by hand

Two sixteen-bar songs, both ending on a strong tonic.

Song Early: a decisive cadence appears at bar 4. Everything after is confirmation. The listener is forced to “stop” at 25 % of the length — well before the 37 % mark. The threshold was never properly formed; later material cannot improve it.

Song Timed: the first six bars (≈ 37 %) explore several near-cadences without committing. At bar 7 a candidate appears that is clearly stronger than any of the first six; the remaining bars confirm it. The stopping fraction sits near the classical optimum and the accepted arrival exceeds the self-generated threshold.

Under the quantity above, Song Timed scores higher even though both songs reach the same final tonic with the same total harmonic motion. A residual or plain-expectation model that only measures distance-to-home or final surprise treats them as roughly equal; the optimal-stopping term distinguishes the timing of the commitment relative to the information gathered.

## 5. What this says about a song that residual and plain expectation cannot say

Residual and expectation evaluate states or final corrections. Optimal stopping evaluates the *decision point* inside the trajectory: whether the song waited long enough to set a meaningful threshold and then offered a clear exceedance of that threshold. Two songs with identical final arrivals can therefore rank differently according to where the commitment falls relative to the information already shown. The arrow of time is intrinsic: the threshold is computed from the past only, and the decision to stop can be made only once, looking forward. The reversed song has a different sequence of candidate strengths and therefore a different optimal stopping time and a different realised J.
