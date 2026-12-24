# IDEA: The asymmetry of savoring and dread

## 1. Source, and how much I read

Loewenstein, “Anticipation and the Valuation of Delayed Consumption” (Economic Journal 1987), plus later empirical and theoretical work on the asymmetry between positive and negative anticipation (Hardisty & Weber 2020; related neural models). I read Loewenstein’s original formulation of anticipatory utility, the classic kiss-from-a-movie-star and electric-shock examples, and the modern finding that dread is typically stronger and more linear in delay than savoring, which is weaker and often non-monotonic.

## 2. The idea in three plain sentences

Anticipation of a pleasant resolution produces positive utility (savoring) that can make delay itself desirable; anticipation of an unresolved tension or threat produces negative utility (dread) that makes delay costly. The two effects are not symmetric: dread is usually stronger per unit of time than savoring. A song can therefore be scored by the signed anticipatory stream it generates — positive while a desired landing is held open, negative while an undesired tension is prolonged — and the asymmetry supplies a natural preference for resolving threats sooner than pleasures.

## 3. Mathematical object

Partition the song’s unresolved material into two latent classes: “desired arrival” (tonic, thematic return, emotional release) and “undesired tension” (dissonance, harmonic threat, formal instability). Let A⁺(t) be the intensity of still-open desired arrival at t, and A⁻(t) the intensity of still-open undesired tension. Instantaneous anticipatory utility is

U_t^ant = σ · φ⁺(A⁺(t)) − δ · φ⁻(A⁻(t))

with σ, δ > 0 and typically δ > σ (dread outweighs savoring). φ⁺, φ⁻ are increasing functions; φ⁻ may be closer to linear while φ⁺ may saturate or even decline at very long delays. Total anticipatory contribution is the integral of U_t^ant. The song’s value includes this integral alongside any terminal resolution terms.

## 4. Made-up example worked by hand

Two eight-bar phrases that both end on the same confirmed tonic.

Phrase Threat-first: bars 1–5 sustain a strong dominant (undesired tension high); bars 6–8 resolve to tonic. Dread accumulates for five bars and is then extinguished. Net anticipatory utility is largely negative.

Phrase Pleasure-first: bars 1–5 keep a clear path to tonic open without heavy dissonance (desired arrival high, tension low); bars 6–8 deliver the tonic. Savoring accumulates for five bars. Net anticipatory utility is positive.

Even though both phrases have the same final chord and the same total harmonic distance travelled, the signed anticipatory integral ranks Pleasure-first higher whenever δ is not negligible. A residual or plain-expectation model that only tracks distance-to-home or final surprise cannot see the difference; the savoring/dread term can.

## 5. What this says about a song that residual and plain expectation cannot say

Residual and expectation are essentially unsigned with respect to the *kind* of anticipation they measure. The savoring/dread asymmetry distinguishes two species of waiting: waiting for something wanted versus waiting under something unwanted. A song can therefore be good not only because it resolves, but because the character of what it asks the listener to wait for is itself well-chosen — prolonging the desirable, shortening the threatening. The arrow of time is native: both savoring and dread are defined with respect to a future event that has not yet occurred. Reverse the song and every open anticipation becomes a closed memory; the integral of U_t^ant changes sign structure and magnitude.
