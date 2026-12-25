# IDEA: Expected value of information as the song unfolds

## 1. Source, and how much I read

The expected value of information (EVPI / EVSI) in decision theory and statistical decision theory. I read standard formulations that compare the expected payoff of an optimal action under current information with the expected payoff under improved information, and the observation that the value of information is highest when the decision maker is closest to indifference among actions. I did not re-derive Blackwell informativeness rankings in full generality.

## 2. The idea in three plain sentences

At every moment the listener is holding a provisional decision about where the song is going and what formal or emotional action that implies. New material has value exactly to the extent that it changes which decision is optimal or raises the expected payoff of the current decision. A song can therefore be scored by the cumulative expected value of the information it supplies, which is largest when it continually moves the listener through regions of high decision uncertainty and then resolves them.

## 3. Mathematical object

Let A be a small set of provisional “actions” or interpretations the listener might adopt (e.g., “this is heading for a perfect authentic cadence,” “this is a deceptive move,” “this is still open”). Let μ_t be the current belief over states that determine the payoffs of those actions. The value of the current information is

V(μ) = max_a E_{s∼μ}[u(a,s)]

The expected value of the information that will arrive in the next step is

EVI_t = E[V(μ_{t+1}) | μ_t] − V(μ_t)

(or the corresponding quantity for a larger information structure). The song-level measure is the sum of EVI_t along the trajectory, possibly plus a terminal term for final resolution. Information that arrives when the listener is already certain contributes little; information that arrives when two actions are nearly tied contributes most.

## 4. Made-up example worked by hand

Two ten-bar phrases that both end on a confirmed tonic.

Phrase Certain: bars 1–2 already make one interpretation 90 % probable. Subsequent bars mainly confirm. EVI is high only in the first two bars and near zero thereafter.

Phrase Indifferent: bars 1–6 keep two interpretations nearly tied (high decision uncertainty). Each new bar swings the balance a little, generating repeated positive EVI. Bars 7–10 finally break the tie. Cumulative EVI is substantially higher even though the final state is the same.

Under the sum of EVI, Phrase Indifferent outscores Phrase Certain. A residual or plain-expectation model that only measures final surprise or average distance-to-home can rank them similarly or prefer the early certainty; the value-of-information term prefers the path that repeatedly traverses high-stakes uncertainty.

## 5. What this says about a song that residual and plain expectation cannot say

Residual and expectation evaluate the size of prediction errors or the distance still to travel. Value of information evaluates the *decision relevance* of those errors: whether correcting them would change what the listener should provisionally conclude. Two songs with identical total uncertainty reduction can therefore rank differently according to whether the uncertainty they created was decision-relevant or merely decorative. The arrow of time is native: EVI is defined as the expected improvement from information that has not yet arrived; the reversed song has a different sequence of belief updates and a different cumulative EVI.
