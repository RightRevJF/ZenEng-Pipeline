**Mantra: engine checked** (FRAMEWORK's F1 to F5 and HELD; PATH.md §0 to §16, its doubt, pull back and arrival worth; TRIED's way 4 and the arena's surprise failures; the floors given back, whole, named). **Goal:** a mathematical framework by which we know from the notes alone that the music works, and an engine that writes by it; not imitation. **Mathematics first;** old songs for verification only; rule file before any reading.

# EQUATIONS (research vectors), under ORDER_the_equations

*Draft in progress, 17 Dec 2026 from 18:30 ET. First complete set due about noon on 18 Dec. Grown from PATH.md. Written apart: the formulas window's and Grok's sets are not read until this one is posted.*

**The idea in one line.** A great song is one whose every moment tells the listener something about where it is going. The quantity is the information the present carries about the future, for a listener who knows the style and is learning this song as it goes.

## 1. The object

- **Time.** A grid of steps t = 1 … N at STEP = half a beat (PATH §1).
- **The song.** At each step, x_t = (m_t, c_t, b_t, r_t, w_t):
  - m_t, the tune's pitch, or a rest or a hold;
  - c_t, the sounding chord (root and quality);
  - b_t, the bass pitch;
  - r_t, onset or not in each part (the rhythm);
  - w_t, the syllable stress sung at t (stressed, unstressed, none).
- **The song's own home.** z_t = (k_t, φ_t, s_t): the key (tonic and mode), the metric phase, and the place in the song's own form (which phrase, which section). It is not printed in the notes. The listener infers it.
- **The listener, Q.** A predictive model with two parts, as IDyOM has them (Pearce 2005, 2018):
  - **the style part,** Q_style: what a listener of the culture expects. Key profiles (Krumhansl and Kessler 1982), the metric profile, chord-to-chord and note-to-note statistics, and the rhythm priors at small-integer ratios (Jacoby and McDermott 2017; Jacoby et al. 2024);
  - **the song part,** Q_self: what this song has taught so far (its motifs, its phrase lengths, its own progressions). It is learned within the song and held with memory that fades as a power law (F3; PATH §13).
  - Q infers z_t by filtering (PATH §2 and §12: the moving home as a hidden Markov model) and forecasts the future from it.

## 2. What is maximised: one quantity

**The predictive information rate of the song for the listener Q** (Abdallah and Plumbley 2009):

> **J(S) = (1/D) · Σ_t  KL[ Q(x_{t+1…t+W} | x_{≤t}) ‖ Q(x_{t+1…t+W} | x_{<t}) ]**

- D is the song's length in seconds; W is the listener's horizon of foresight.
- Each term is how far hearing x_t moves the listener's forecast of what comes next. It is zero for a note the listener foresaw and that foretells nothing new. It is zero for a note that surprises but tells nothing about the future (a wrong note, noise). It is large for a note that changes where the song is heard to be going.
- In expectation each term is I(x_t ; future | past), the predictive information rate: "the information the present carries about the future that the past did not already carry".

**Why this one quantity, from the reading:**
- **Cheung et al. 2019:** pleasure was high at low uncertainty with high surprise, and at high uncertainty with low surprise. Both corners are events that move the forecast: a surprise that redirects the song, or a foreseen arrival that settles a doubt.
- **The direction dispute:** Gold et al. 2019 found the expected preferred in uncertain contexts; Mas-Herrero and Marco-Pallarés 2025 found larger surprises preferred there. Under J both can hold. What decides is whether the surprise was informative about what followed, which neither study measured.
- **Korkor et al. 2025:** a note in a composed melody made less probable lowers liking in a line. Under J that is what a substituted note does: it surprises and foretells nothing, so it adds no information and its error costs the forecast.
- **Abdallah and Plumbley 2009:** the PIR is low for the very random and the very regular alike. It is their conjectured explanation of the inverted U.

**PATH's quantities are terms of J.**
- PATH §11's arrival worth, Σ d(t−)·p(t−) (doubt about home times the pull toward home), is the part of J carried by the home variable k. If home has doubt d and the present event pulls toward it with probability p, the event tells the listener about home, and so about everything home predicts: roughly d·p of it.
- JOURNEY (the Lévy area of doubt against its store) is the time course that makes that term large: a doubt built up and a return foreseen.
- The pull between parts (a product) is the joint term: an event in one part informs the forecast of another.

**J splits in two:**
- **J = J_style + J_self**, by the chain rule over Q's two parts.
- **J_style** is the information the present carries about the future because of the culture's conventions: a dominant foretelling its tonic, a leap foretelling its turn back.
- **J_self** is the further information carried because the listener has learned this song: a motif's first two notes foretelling its rest; a chorus's pickup foretelling the chorus.
- *Kin to way 4 (TRIED), said plainly.* Way 4 read realized surprise (IC) before and after learning, and failed on 1,795 songs. J_self reads the change in forecasts, not surprise. That is a different number, but of the same family, and part 9 names it as a risk.

## 3. The limits
*(to be filled: the voice's range and leaps; the listener's capacity, as a band on the information rate H/D (the folk corpora of arXiv 2408.12635) and a few chunks held (Cowan 2001); the bar; the words' stresses on strong positions or displaced by one subdivision; FRAMEWORK's floors, given back, whole and named, as P(decoded) ≥ a floor at every unit)*

## 4. How it is solved
*(to be filled: the song as a draw from p(S) ∝ Q_style(S) · exp(β · J(S)) under the limits; coarse to fine: metre and home, then form (phrase and section lengths from the departure law), then the chord path, then the bass, then the tune under the words, then joint passes; what the engine computes, in order)*

## 5. What follows
### 5a. A home that stays, and moves (derived in a model; `equations/pir_home.py`, `rho_vs_W.py`)
- **The model:** a listener infers a hidden home from notes. Each home makes its own note likely (q = 0.6, five homes). The home moves with rate ρ per event. J's per-event term was computed exactly over the next W notes, averaged along 360 events once the first home was learned.

| switch rate ρ | 0 | 0.005 | 0.02 | 0.05 | 0.1 | 0.2 | 0.4 | 0.8 |
|---|---|---|---|---|---|---|---|---|
| J per event (bits, W = 3) | 0.000 | 0.018 | 0.052 | 0.081 | **0.107** | 0.089 | 0.042 | 0.000 |

- **A home that never moves pays nothing once it is learned.** A home that does not persist (ρ = 0.8 is a fresh draw at random) pays nothing at all. **J is greatest at a home that persists and moves.** That is departure and return, from J, with no term for either.
- **The best stay** is about 7 to 10 events for horizons of 2 to 4 (ρ* near 0.1 to 0.15; W = 1: 0.061 at ρ = 0.2; W = 2: 0.088 at 0.1; W = 4: 0.114 at 0.1). That is of the order of PATH's best journey, L* ≈ 1.15 τ with τ = 8 beats. It is the same law seen from the other side, not a derivation of the number.
- **A sharper home pays more:** at ρ = 0.05, J rose from 0 (q = 0.2, no home) to 0.25 bits (q = 0.9) as the home's own note grew likelier. A clear key, by J.

### 5b. A small scale (derived in a model; `equations/pir_scale.py`)
- **The model:** a song of 200 notes over A pitches. Each pitch has its own preferred next pitch (probability 0.7; the song's own rule). The listener knows nothing of these rules beforehand. It learns them from counts that fade with time constant τ events, starting from a flat prior. J's term (W = 1) is read at every note, 40 songs per cell.

| τ (events) | A = 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 0.063 | 0.133 | **0.150** | 0.142 | 0.133 | 0.119 | 0.106 | 0.084 | 0.069 | 0.049 |
| 32 | 0.078 | 0.178 | **0.215** | **0.215** | 0.209 | 0.193 | 0.177 | 0.149 | 0.124 | 0.090 |
| 64 | 0.086 | 0.207 | 0.265 | 0.278 | **0.280** | 0.269 | 0.252 | 0.223 | 0.192 | 0.145 |
| 128 | 0.091 | 0.222 | 0.295 | 0.318 | **0.329** | 0.324 | 0.309 | 0.285 | 0.251 | 0.196 |

- **J peaks at 4 to 6 pitches** and falls on both sides.
  - Too few pitches and each note can say little.
  - Too many and the song's own rules are not learned before they fade.
- **The peak moves out slowly as memory lengthens** (4 at 16 events, 6 at 64 and at 128). It is held there by the song's length as well as by memory.
- That is the world's small scales (five to seven tones), from J and a fading memory, with no term for scale size. It agrees with arXiv 2408.12635, which found information-rate limits in transmission fixing the scale. *The constants (q = 0.7, 200 notes) are the model's, not measured; what is derived is the interior peak and its slow growth with memory.*

- *(to come: a regular beat (the same argument on the metric phase); short phrases in pairs; repetition, and why with change; steps and the turn back, from the range limit; a refrain that differs from its verse)*

## 6. What a great song is, as against a sound one
*(to be filled. Sketch: a sound song is foreseeable, a great song foretells. A sound song's J is mostly J_style: each event foretells by convention. A great song has a large J_self: it teaches its own rules early and then makes nearly every moment foretell by them, while keeping J_style's arrivals. Prediction for statement B: the covered track of a pair has the larger J_self rate, since a song's own rules travel to another singer and its production does not.)*

## 7. Why it is not a recipe
*(to be filled. J_self is paid only for regularities the style does not already hold. A copy of a known song, heard by a listener whose style holds the original, has J_self near zero. The solution is a distribution, not a point: β sets how many songs solve it.)*

## 8. Every constant and where it comes from
*(to be filled: STEP, TAU_MEM, the horizon W, ρ for the key HMM (PATH §12: 1/64), the key and metric profiles, the power-law exponent (β_mem = 0.5, F3), the capacity band, the temperature β)*

## 9. What would show it false
*(to be filled. Among them: songs re-dealt so as to keep the style's statistics read as high as the originals; a substituted note raising J; the engine's songs by J judged worse on the printed score; J_self failing as way 4 failed; statement B under 65 in 100.)*
