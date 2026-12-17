**Mantra: engine checked** (the design layer's Departure Units, the Tradeoff Rule, registered DU and the peak at the hook, Windows 19.5 to 19.10, `studies/production/SPEC_FOR_THE_DESIGN_LAYER.md`; the summit and turn entries, `songs/DESIGN_FORM.md`; Windows 45 and 46 in TRIED.md (four peaks together move listeners; melodic surprise moved nothing, chord surprise in a clear context did); the arena's "mean surprise under a learned predictor" (failed); way 2 (order at every scale, a floor) and way 4 (surprising then inevitable, failed six times); FRAMEWORK's F5, the anticipated arrival); **goal** (a mathematical framework by which we know from the notes alone that the music works, and an engine that writes by it, not imitation); **mathematics first** (made-up songs only; no song read; the formulas window's page not read, as the order says).

# PATH. What makes a path through time a good one: the mathematics of expectation (FRAMEWORK, part III)

*Research vectors, under ORDER_the_path. First whole piece 17 Dec early afternoon; second piece (sections 2 restated, 11) later that afternoon. Code: `path/expectation_path.py`, `path/demos.py`, `path/one_journey.py`, `path/form_by_scale.py`.*

## 0. The answer in one paragraph
The listener is carried along the song as a predictor, and what it predicts slowly is not the next note but **where it is**: the song's home (its tonic, its downbeat). Melody, harmony and rhythm are each evidence about home, and they can disagree. Leaving home raises the listener's doubt about home; the expectation of return builds while home is withheld; the return pays it out. **Any value made of the steps of one state telescopes to its two ends and cannot see order, so the value of a path must be an area:** the area traced by doubt about home against the expectation of return (the JOURNEY), and the areas traced by one part against another (the PULL). These are the first order-sensitive terms of the path's signature. They change when the same material is walked in another order, they are exactly unchanged by transposition and by silence before the song, they change when the harmony under a tune is replaced, and they are not a count of anything. Under memory's leak and the frame's limit, each time scale has a best journey, with a depth and a length set by the listener's constants, so a good path is a nest of journeys at the scales of memory.

## 1. What the engine already holds
- **Departure Units (Windows 19.5 to 19.9):** every departure from expectation is priced in DU by dimension (harmonic, melodic, rhythmic, arrangement), summed within a ceiling set by the song's type (4 to 9). **A sum of prices is a level-one quantity: it sees how much is spent, not in what order.** Order enters only through placement rules (peak at the hook, verses below the ceiling).
- **The Tradeoff Rule:** two departures at one moment mask each other; heavy spending in one dimension takes the others down.
- **Registered DU:** a departure registers by the precision of the context just heard (nominal × 0.4 to 1). The listener's confidence weights the departure.
- **Window 45:** four kinds of peak together (tessitura, unstable degree, harmonic tension, heavy word) raise listeners' arousal sharply; tension alone does not.
- **Window 46 and the arena:** mean melodic surprise moved nothing; chord surprise in a clear context did. Mean surprise under a learned predictor did not rank.
- **F5:** the anticipated arrival is rewarded (assumed, from Salimpoor et al. 2011).

What is missing is a derivation: why a ceiling, why staggering, why a peak at one place, what an arrival is worth after a journey. This page supplies the mathematics those rules are cases of.

## 2. What order needs (restated after test songs' check, 14:04)
- **True:** a sum of differences of one state telescopes to its two ends, and a sum of terms that each depend on one event alone cannot see order.
- **Too wide, withdrawn:** "any sum of per-event terms under a fixed model cannot see order". Under a predictor with context, each event's surprise depends on what came before, so mean surprise under a learned predictor does see order. The arena's failure was of ranking, not of order.
- **So what order needs is a state that carries history,** not areas as such. JOURNEY is itself such a sum: with x = d − d₀, y = a − a₀, JOURNEY = (1/τ)∫(d − d₀)(d − a) dt − ½ x(T) y(T) (test songs' integration by parts, checked).
- **What survives:** the signature's areas are one principled way to read order from a path. They are unchanged by reparametrising time, and they change sign when the path is walked backwards. They are a reading, not the only one.

## 3. The listener's state
For each part p (melody, harmony, rhythm), the listener holds a belief b_p,t over home: 24 keys for melody and harmony, the 8 half-beat phases of the bar for rhythm. It updates by Bayes' rule on each event (Krumhansl and Kessler's probe-tone profiles for pitch, a 4/4 metric weight profile for onsets), with a leaky memory (time constant τ beats: evidence fades, as F3's traces do).
- **Home** is the key and downbeat the whole song's evidence favours: the song's own. That is what makes everything below measured from the song's own home and equivariant under transposition.
- **d_p(t) = −log b_p,t(home):** how far part p has taken the listener's belief from home, in nats. **d(t)** is their mean.
- **a(t):** the anticipation of return, the leaky integral of d (time constant τ). It builds while home is withheld and drains after the return.
- The path is read from the end of the first bar, once the opening has set up what "away" means.

From these:
- **JOURNEY = the Lévy area of (d, a).** It is positive when anticipation builds while away and is high at the return. It is the hysteresis of expectation: leaving and returning by the same steps but at different moments of expectation encloses area.
- **PULL[p, q] = the Lévy area of (d_p, d_q):** which part leads away and which leads home. A part that comes home while another stays out encloses area.
- **LOCAL:** the same at the fastest home, the chord sounding: the melody's distance from the chord against its anticipation (τ = 1 beat). A suspension is a small loop here.
- **END = d at the end:** whether the song ends home. It is a level-one fact, so it is a floor, not part of the value.

## 4. What it does (made-up 8-bar songs, `path/demos.py`)
| case | JOURNEY | what it shows |
|---|---|---|
| I IV V I, twice | 0.198 | |
| I V IV I, twice | 0.257 | the same chords in another order read differently |
| IV V I I, twice (starts away, arrives) | 0.317 | an arrival after a start away is a journey |
| I I IV V, twice (ends away) | 0.140, END +0.52 | small, and fails the END floor |
| I IV V I twice, played backwards | 0.252 (PULL mel-har −0.81 against −0.04) | backwards reads differently, most of all in the pull between tune and harmony |
| transposed up a tone | identical in every figure | exact |
| a bar of rest first | identical in every figure | exact |
| the same tune, reharmonised vi ii iii vi | 0.114 against 0.206; LOCAL 2.50 against 0.00 | harmony replaced under the same tune reads differently |
| I ii iii IV V vi V I against I V I V I V V7 I | 0.156 against 0.140; PULL mel-rhy +0.05 against −0.10 | one return each, different journeys, different values |
| a 4–3 suspension at the cadence | LOCAL 0.274 against 0.000 | the pull of tune against chord is seen at its own scale |

## 5. The best journey, derived (`path/one_journey.py`)
Take one journey: d jumps to depth D for a time L, then home for a time r; a is the leaky integral of d with time constant τ.
- **The loop's area is D² (1 − e^(−L/τ)).** Per unit of time it is D² (1 − e^(−L/τ)) ÷ (L + r).
- **The best length solves e^x = 1 + x + r/τ, with x = L/τ.** At r = τ, L\* = 1.15 τ; at r = τ/2, 0.86 τ; at r = 2τ, 1.51 τ. The grid agrees to 0.01.
- **Depth:** if a journey of depth D keeps the listener in the frame with chance e^(−D/κ) (F2: the further from home, the likelier the frame is lost), the expected area D² e^(−D/κ) is greatest at **D\* = 2κ**. The type's DU ceiling is an empirical κ; this says why a ceiling exists and where the best spending sits beneath it.
- **Too short and anticipation never builds; too long and the leak and the lost frame take it.** So each time scale has an interior best, set by that scale's memory constant. On the 8-bar grid at τ = 8 beats, JOURNEY per bar rises from 0.013 (one bar away) to about 0.032 (four to eight bars away), and falls after (0.030 at twelve).
- **Several scales at once** (τ = 2, 8 and 32 beats: the beat, the phrase, the section): each has its own best length, so the best path is a **nest of journeys**, short ones inside long ones. At 16 bars (`path/form_by_scale.py`), every-bar alternation scores highest at the 2-beat scale (0.91) and lowest at the 8-beat scale (0.13). Among the forms that end home, two six-bar journeys and the nested form score best at the 8-beat scale (0.36, 0.28); one long journey reads 0.24. (The same 16 chords with the phrases reordered read 0.42 there, but they end on V and fail the END floor.) 16 bars is too short to show the 32-beat scale.

## 6. What a whole path adds up to
**V(path) = Σ over scales k of JOURNEY_k + Σ over pairs of parts of PULL, with END as a floor.** Every term is an area of the listener's expectation, in nats squared.
- The weights across scales are not derived. Equal weights are the plainest choice, and that is all they are.
- **How it meets the engine's rules:**
  - a ceiling is the depth beyond which the frame is lost (§5);
  - the Tradeoff Rule: departures in every part at once add depth and enclose no PULL; staggered ones enclose it, which says why staggering spends better than stacking;
  - registered DU (a departure counts for more in a precise context) is **not** derived here: in this model a confident belief about home moves less, not more, for the same departure. The surprise of the event grows with confidence, but the doubt about home does not. Said, not mended;
  - the peak at the hook: the largest loop's return is where the most anticipation is paid.

## 7. Where it is a recipe, said plainly
- **The content is free.** Which chords, which notes and which route carry the listener away and back does not matter beyond how far and when. Many routes enclose the same area.
- **The timing is not.** Each scale prefers a band of journey lengths set by memory's constants. Pushed hard, that is a recipe of form, the lesson of IDENTITY §10 again. By the bits law (IDENTITY §14), any measure leaned on hard pins what it reads.
- **So V is to be used lightly:** as a reading of the path, or a gate, not a target to climb.

## 8. What it says that no count of returns can
- **Two songs with the same returns home can have different journeys** (§4): what counts is how far, how long and when, and which part leads.
- **A return is worth the anticipation it pays,** which a count cannot see: the same arrival after a short absence and after a long one are worth different amounts.
- **The pull between parts is order itself.** It changes sign when the order of leading and following is reversed. A suspension is a loop between tune and chord.

## 9. What is not derived, and where I may be wrong
- **The constants are borrowed, not fitted:** the probe-tone profiles, the metric profile, τ and κ. The memory constants should come from F3 (seconds, not beats); here they are in beats for the toy.
- **Home is one key and one downbeat.** A song that moves home (a final lift) is read as never returning. A home that moves is the next piece of mathematics.
- **Words are not in it**, though a word's stress is evidence about the downbeat like any onset.
- **Window 45 found that peaks together move listeners.** The PULL term says staggering encloses area. Both can be true (depth at the summit, area around it), but this page has not shown they fit.
- **Nothing here has been read on a song.** It is mathematics, shown on made-up examples to do what it says.

## 11. The second piece: the pull back (17 Dec, afternoon)
**What the first piece got wrong, by test songs' reading (T10):** scrambled songs did not read lower. The anticipation a was the leaky integral of doubt, so it built whenever home was withheld, whether or not the way home was in sight. A wandering song goes far and builds a, so it encloses area. JOURNEY reads that a path went somewhere, not whether it was a journey.

**What tells a journey from a wandering, as expectation:** in a journey the listener can see the way home coming; the return is predicted just before it happens. In a wandering it comes unannounced or not at all. So expectation in time has a second, directed part, **the pull back**: for each part, the chance that its next event is home, given the event now.
- **Harmony:** the chord's function (dominants point home strongly, predominants to dominants, tonic chords anywhere). A stated table, not fitted.
- **Melody:** the degree's tendency (the leading tone and the supertonic point to the tonic).
- **Rhythm:** a phrase downbeat due (the end of a four-bar group).

**The worth of an arrival, derived from F5 and information.**
- An arrival home confirms home, so it gives the listener d(t−) nats about home: the doubt it resolves.
- F5 rewards the anticipated arrival. The share of that information the listener had anticipated is p(t−), the pull back just before.
- **So an arrival is worth d(t−) × p(t−):** the doubt resolved, times how far it was foreseen. A whole path's ARRIVAL WORTH is the sum over its arrivals.
- **Across parts, "foreseen" means every part pointing home at once,** so p is the geometric mean of the parts' pulls. A product: one part that does not point home takes the foresight down.

**Together at the arrival, staggered on the way (Window 45 and PULL reconciled).** Window 45 found that peaks together move listeners. The first piece's PULL found that staggered departures enclose area. Both now follow from one account:
- on the way out, parts that leave at different moments build doubt with structure (PULL);
- at the arrival, parts that point home together make the return foreseen (the product in p).
- Together at the arrival, staggered on the way.

**What it does (made-up songs; `path/arrivals.py`, `path/arrivals_demos.py`):**

| song (8 or 16 bars) | ARRIVAL WORTH | played backwards | chords re-dealt at random: share lower | tune re-pitched at random: share lower |
|---|---|---|---|---|
| I IV V I, twice | 2.82 | 1.22 | 1.00 | 0.98 |
| I vi ii V7 I IV V7 I | 2.38 | 0.72 | 1.00 | 0.96 |
| 16 bars, cadences at 4, 8, 12 and 16 | 3.70 | 1.11 | 0.94 | 0.94 |
| 16 bars, one cadence at the end | 2.59 | 1.16 | 0.70 | 1.00 |

- Damage lowers it, as JOURNEY did not.
- Backwards lowers it by half or more.
- It is exact under transposition.
- It is a sum over events of a state that carries history: d is built by the journey, p by the moment before.

**The best journey law carries over.** The doubt resolved at an arrival, d(L), grows with the time away L and saturates under the leak, as the loop's area did. So the worth per unit of time, d(L) × p ÷ (L + r), has the same interior best (L\* ≈ 1.15 τ at r = τ). Each time scale has its best spacing of arrivals.

**Where this one is a recipe, said first:** pushed hard, it asks for a foreseen cadence at the best spacing at every scale. The content of the route stays free; the cadence and its spacing do not. Lightly, then, as before.

## 12. A home that moves (17 Dec, afternoon; `path/moving_home.py`, `path/moving_demos.py`, `path/rehome_law.py`)
**Home is a latent the listener tracks, and it can change.** A hidden Markov chain over the 24 keys: each half-beat home stays with chance 1 − ρ, or moves, to a near key (a fifth away, or the relative) more readily than a far one (ρ = 1/64, about one move in eight bars, as a prior). The listener's belief is the forward filter on the same evidence as before.

**One formula for every arrival:** at a tonic chord on a bar's downbeat, in the key the listener now favours, the worth is d(t−) × p(t−), with both read relative to that key. It covers:
- a return within the key;
- a modulation, arriving in a new home, foreseen or not;
- a return to the first home after one;
- a final lift.

**What it does (made-up, 12 bars: C, then G, then C):**
- the G section prepared by its own dominant (D7 before G): G's first arrival worth 2.08 × 0.58;
- the same chords with G arriving before its dominant: 1.95 × 0.34. **The foreseen modulation is worth more**, by its pull.

**The retransition law, derived.** Once an away home is settled, the listener's log-odds for it stop growing, at ℓ\* ≈ log(δ ÷ ρ): the point where the chance that home has moved costs as much each step as the evidence δ adds. That holds however long the away section lasted. Going home then takes about ℓ\* ÷ δ steps of home evidence (checked: settled log-odds 1.92 against log(δ/ρ) 1.86 at ρ = 1/64, δ = 0.1, and similarly at five other settings; steps home 14 against an estimate of 19, the hazard helping a little).
- **So a return home after a modulation needs a retransition.** Its length grows as the evidence that distinguishes home weakens (from G back to C, only F natural tells them apart), and only logarithmically with how settled the listener thinks home is.
- In the toy, the return to C registered only with eight bars of IV, ii, V7 and I. With two, four or six bars the listener was still in G at the final tonic chord, and the return earned nothing.
- **That is a law about form that no count of returns can state:** how long the way home must be, given how far home had moved.

**Where it fails, said:**
- **The final lift.** The toy listener moves home by fifths, so a lift from C to D is heard as passing through G. The abrupt lift then reads more (2.13) than the lift prepared by A7 (2.00), which is wrong by any musician's account. A listener who knows the lift as a convention carries a direct move from C to D. That is the engine's schema discount (Window 19.10) in this language: **the listener's transition model is learned from a style, and p belongs to the style.** Not mended here.
- **Key tracking is the toy's weak point:** brief flickers (one bar heard in G) create arrivals that are not there.

## 13. Memory in F3's own terms: no time constant, so the return sets the scale (`path/powerlaw_journey.py`)
- F3's memory (ACT-R) has no time constant: traces fall as a power of the time since, exponent β ≈ 0.5. Sections 5 and 11 used a leaky integrator with a time constant τ, a stand-in.
- **With the power law, the only time scales left in a journey are its length L and the length of its return r.** So the best journey is a fixed multiple of its return, at every scale.
- Computed (anticipation as the power-law memory of doubt; the loop's area per unit of time):
  - β = 0.5: best L = 1.10 r;
  - β = 0.3: 2.40 r;
  - β = 0.7: 0.60 r.
  - The same at r = 1 and r = 4, to the grid. A rough estimate, L ≈ r (1 − β) ÷ β, gives 1.00, 2.33 and 0.43.
- **In words: with memory as F3 has it, the way out should be about as long as the way home.** A cadence that takes a beat closes a journey of about a beat; a retransition that takes two bars closes a journey of about two bars more.
- **It joins section 12's retransition law.** The way home after a modulation must be long enough to re-home the listener (about log(δ/ρ)/δ), and the journey it closes should be about as long again. Neither law depends on the song's tempo or length: there is one shape at every size. The formulas window reaches the same scale-freedom by another road (their Derivation 7), and it is the writer's way 2 arrived at from the path.

## 14. The lift, and style
- The lift fails in section 12 because the toy listener's moves of home are a fixed table (fifths near, the rest far).
- A listener who knows a style has learned that table. In a style where the final chorus often lifts a step, the move from C to D at that place is near, not far.
- **So the pull back p, and the hazard ρ of home moving, belong to the style, not to the song.** That is the engine's schema discount (Window 19.10) said in this language: a move the style expects costs less doubt and is foreseen more.
- **Worked on the same made-up songs (`path/style_lift.py`).** A listener whose table also holds the step up and the half step up as near moves, with home's hazard high at a phrase downbeat (1/8) and low elsewhere (1/256):
  - the lift prepared by A7 reads 0.832, the abrupt lift 0.814: now the right way round, but by a small margin;
  - the passage through G is gone (no false arrival in G);
  - the abrupt lift still earns from two arrivals in D against the prepared lift's one. That is the arrival sum's weakness, not the style's.
  - The first listener's readings (2.00 against 2.13, the wrong way) stand beside it, unchanged.
- It also says what "measured from the song's own home" cannot do alone. The home is the song's; the expectations about how homes move are the style's. **A path quantity read against the wrong style's table misreads the path.**

## 15. The bass as its own part (`path/bass.py`; read beside, the earlier readings unchanged)
The bass is evidence about home like any part. On the same 8 bars (I IV V I vi IV V7 I):

| bass | PULL bass against harmony | the bass's mean doubt about home |
|---|---|---|
| on the roots | +0.46 | 1.56 |
| a tonic pedal throughout | +0.06 | 0.88 |
| a dominant pedal under bars 5 to 7 | +0.09 | 1.06 |
| on the roots, the song backwards | **−0.62** | 1.54 |

- **A pedal encloses almost no area.** One part held still traces a line, not a loop.
- **What a pedal does instead is hold the listener's doubt down:** the tonic pedal halves the bass's doubt. By section 5, the depth a journey can afford is set by how likely the listener is to lose the frame (κ). An anchor in one part raises κ for the others. **So a pedal lets the harmony above it go farther without losing the listener**, which is what pedal points are used for. That is derived here, not observed.
- The bass's pull against the harmony reverses when the song is walked backwards, as every PULL does.

## 16. Words' stresses as evidence about the downbeat (`path/words.py`)
A sung syllable's stress is evidence about where the strong beats are, as an onset is. Here a stressed syllable adds the metric profile's evidence in full, an unstressed one a third (stated). On 8 bars:

| where the stresses fall | the listener's mean doubt about the downbeat | at the end | JOURNEY (rhythm) |
|---|---|---|---|
| on the beat | 0.90 | 0.98 | 0.11 |
| off the beat throughout | 2.42 | **2.83** | 0.34 |
| off the beat, back on for the last two bars | 2.11 | 1.32 | **0.93** |

- **Sung syncopation is a rhythmic journey:** it takes the listener's sense of the downbeat away from home.
- **It pays when it comes home:** stresses that return to the beat at the phrase's end earn most, and end nearest home. Stresses off the beat throughout leave the listener unsure where the bar is, at the end too.
- This is FRAMEWORK's F1 (stress as a cue) read as a path. The departure is priced in the engine's tables as rhythmic DU; here its worth depends on the way back.

## 10. Next
- Done this afternoon: a home that moves (section 12), memory in F3's terms (13), together and staggered (11). Open: the arrival sum's habit of adding arrivals (section 14); the bass's κ, made a number; words' stresses within the arrival worth (16 is read alone).
