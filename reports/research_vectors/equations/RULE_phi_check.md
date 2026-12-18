# RULE for the next form, Φ (written 17 Dec, 19:35 ET, before any run of it)

## Why J alone cannot read order
**A short derivation, before any number.** For a stationary process, the expected predictive information rate does not change when the process is run backwards.
- Take a first-order chain: b = H(X₁|X₀) − H(X₁|X₀,X₂), and its reverse is H(X₁|X₂) − H(X₁|X₀,X₂).
- These differ by H(X₁|X₀) − H(X₁|X₂) = [H(X₀,X₁) − H(X₀)] − [H(X₁,X₂) − H(X₂)], which is 0 under stationarity.
- The same argument holds at any order: the conditional joint entropies are shift-invariant.

So J reads order only through what in a song is not stationary, or through a listener who learns forward only, and both are weak. The order check (`RULE_order_check.md`) showed it. **Order needs a quantity that is not symmetric in time by construction.**

## The form Φ
**Φ(S) = (1/D) · Σ_t a_t · j_t**
- j_t is J's realized term (`jmel3.py`'s listener, unchanged).
- a_t is PATH's store: the leaky integral of the doubt about the song's own home before t. Doubt is d_t = −log₂ b_t(home), from the same listener's key filter. The integral has τ_ANT = 4 beats; home is the key the whole tune's notes favour, as PATH has it.
- **In words:** foretelling that came true, each bit worth as much as the doubt that had been waited through when it came. It is PATH's arrival worth (doubt × pull) and J (corner 1) as one sum, with PATH's own constant as the rate of exchange. It is MOTION's "slow store" door.
- **Not symmetric in time:** a_t integrates forward, so a song whose doubts are built slowly and settled at once is paid differently from its reverse.

## Fresh tunes (not the tunes of the order check)
- **Tune P**, in D major (pitch classes):
  - p1 = [2,4,6,7, 9,7,6,4], p1′ = [2,4,6,7, 6,4,2,2]
  - q1 = [9,11,9,7, 6,7,9,9], q1′ = [9,11,1,2, 4,1,2,2]
  - P = p1 p1′ q1 q1′ p1 p1′ q1 q1′ (64 notes).
- **Tune R**, in A minor:
  - r1 = [9,0,11,9, 4,9,11,0], r1′ = [9,0,11,9, 8,9,9,9]
  - s1 = [4,5,4,2, 0,2,4,4], s1′ = [4,5,7,5, 4,8,9,9]
  - R = r1 r1′ s1 s1′ r1 r1′ s1 s1′.
- **Probes for each tune:**
  - retrograde;
  - three re-dealings of its 4-note bars (numpy seed 7, in order);
  - 6 wrong notes (seed 7);
  - random notes in its key (seed 7);
- **Probes shared by both tunes:**
  - a vamp: [2,6,9,6, 7,11,9,6] ×8;
  - one phrase ×8: p1 ×8.

## Expectations, before the run
- **E1, order:** each tune reads above its retrograde and above each of its three re-dealings (all four, on both tunes).
- **E2:** wrong notes and random notes read below the tune.
- **E3:** the vamp and the repeated phrase read near 0 in their second halves.

J is read beside Φ on the same probes, for comparison only.

## Verdict
- **If E1 holds on both tunes,** Φ replaces J as the quantity of part 2, on made-up tunes only, until test songs' yardstick reads it.
- **If E1 fails,** Φ is recorded as failing order, and the next form is stated under its own rule.
- No change to Φ, the listener or the probes after the run.
