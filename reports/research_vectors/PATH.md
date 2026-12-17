**Mantra: engine checked** (the design layer's Departure Units, the Tradeoff Rule, registered DU and the peak at the hook, Windows 19.5 to 19.10, `studies/production/SPEC_FOR_THE_DESIGN_LAYER.md`; the summit and turn entries, `songs/DESIGN_FORM.md`; Windows 45 and 46 in TRIED.md (four peaks together move listeners; melodic surprise moved nothing, chord surprise in a clear context did); the arena's "mean surprise under a learned predictor" (failed); way 2 (order at every scale, a floor) and way 4 (surprising then inevitable, failed six times); FRAMEWORK's F5, the anticipated arrival); **goal** (a mathematical framework by which we know from the notes alone that the music works, and an engine that writes by it, not imitation); **mathematics first** (made-up songs only; no song read; the formulas window's page not read, as the order says).

# PATH. What makes a path through time a good one: the mathematics of expectation (FRAMEWORK, part III)

*Research vectors, first whole piece, 17 Dec 2026, about 14:30 ET, under ORDER_the_path. Code: `path/expectation_path.py`, `path/demos.py`, `path/one_journey.py`, `path/form_by_scale.py`.*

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

## 2. Why order needs areas
Write the listener's state after each event as a point s(t). Any value made of state differences, Σ [φ(s(t+1)) − φ(s(t))], telescopes to φ(end) − φ(start). **It cannot see order.** The same is true of any sum of per-event terms under a fixed model (mean surprise is one): reorder the events and the sum does not change. That is why mean surprise could not tell a song from itself walked backwards.

The path's **signature** (rough-path theory, Chen and Lyons) is the complete description of a path up to the speed it is walked:
- level one is the increments (end minus start);
- **level two is the signed areas between pairs of coordinates (Lévy areas): the first terms that change with order;**
- higher levels are the higher areas.

Two properties make it the right object here:
- it is **exactly unchanged by reparametrising time**, so stretching or a pause where nothing changes leaves it alone;
- the Lévy area of a reversed path is the negative of the original's.

**So a value of the whole path that can see order must be built from areas (level two and up), not from sums.** Everything below is the choice of which coordinates, and why.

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

## 10. Next
- A home that moves (modulation, the final lift), as a path on the space of keys.
- The memory constants in seconds from F3, so τ is not a free choice.
- Window 45's "together" set against PULL's "staggered", derived.
