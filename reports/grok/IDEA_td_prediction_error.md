# IDEA: Temporal-difference reward prediction error as the carrier of time

## 1. Source, and how much I read

Schultz, Dayan & Montague, “A Neural Substrate of Prediction and Reward” (Science 1997), and the standard temporal-difference (TD) formulation in reinforcement learning (Sutton & Barto). I read the core experimental claims about dopamine neurons, the mapping onto the TD error δ_t = r_t + γV(s_{t+1}) − V(s_t), and several later reviews that confirm the bidirectional, quantitative match. I did not re-derive convergence proofs for every variant of TD.

## 2. The idea in three plain sentences

The brain does not wait for a final outcome to compute value; at every moment it computes the difference between what it just received (or just predicted) and what it had expected a moment earlier. That difference — the temporal-difference error — is itself the teaching signal and the momentary “worth” of the step. Because the error is defined with an explicit one-step lookahead and a value function that depends only on the past, the same sequence of events run backwards produces a completely different series of errors.

## 3. Mathematical object

Let the song be a trajectory of states s_t (pitch, harmony, rhythmic position, local expectation of closure). Let V(s) be the predicted remaining “return” (closure, emotional payoff) from state s onward. The instantaneous TD error is

δ_t = r_t + γ V(s_{t+1}) − V(s_t)

where r_t is any immediate local reward (alignment, consonance, stress match) and γ ∈ (0,1] is a discount. The total value of the song is a function of the sequence of δ_t — for example the sum of positive errors, or a signed sum that rewards well-timed positive errors and penalises large negative ones. Learning (or ranking) adjusts V so that δ_t is driven toward zero on average; a great song is one whose trajectory produces a characteristic, non-zero pattern of δ_t before settling.

## 4. Made-up example worked by hand

Three-note motif that ends on tonic.

Forward: leading-tone → dominant → tonic.  
After the leading-tone, V is high (tonic is expected soon). The dominant keeps V high. The tonic delivers r > 0 and drops V to near zero, generating a clean positive δ at the arrival.

Reverse: tonic → dominant → leading-tone.  
After the tonic, V is already low (nothing left to predict). The dominant now raises an expectation that cannot be fulfilled by the final leading-tone; the last step produces a negative δ. The total signed sum of δ is lower, and the pattern of errors is different even though the multiset of intervals is identical.

A residual model that only measures distance to a fixed home, or an expectation model that only scores final surprise, treats the two directions as equal or nearly equal. The TD error, because it is defined with an explicit temporal difference, cannot.

## 5. What this says about a song that residual and plain expectation cannot say

Residual and plain expectation evaluate states or final corrections. TD evaluates *transitions*: the value of a moment is the change in predicted remaining return. A song can therefore be good because of the shape of its prediction-error trajectory (early positive errors that build, a final positive error that confirms, few large negative errors) even when the absolute distance-to-home profile looks ordinary. The arrow of time is not added; it is the definition of the error. Reverse the song and the same V-function, applied to the reversed state sequence, yields a different sequence of δ_t; the mathematics itself refuses to be time-symmetric.
