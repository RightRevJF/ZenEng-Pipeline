**Mantra: engine checked (Module 11.23 the Attentional Ledger; Window 19.9 Part 3; Windows 46, 67; Table AX); goal (a law for where a departure must be placed to be heard, derived from how prediction works, so placement can be known from the notes); mathematics first (this page; prediction below, before any song is read).**

# PR02. A surprise registers in proportion to the precision of the prediction it breaks

## The principle
The listener predicts every next event. An event's effect is its prediction error weighted by the precision of the prediction: a surprise after a clear, settled context is heard; the same surprise inside a confused context is discounted. So **preparation is the lowering of uncertainty**, and a departure is placed well when the stretch before it has made the listener sure.

## Formula
For each event e in channel c (melody pitch, chord, onset time):
- **IC(e) = −log2 P(e | context)**, P from a long-term model of the idiom mixed with a model of this song so far.
- **H_c(e)** = the trailing entropy of channel c's predictive distributions over the preceding window (8 notes, 4 chords, 8 onsets).
- **Precision π(H) = 1 / (1 + βH)**, a smooth decline of response with context entropy.
- **Registered surprise R(e) = IC(e) · π(H_c(e)).**

Two readings per song: **PLACED = Σ over the song's departures of R(e) ÷ Σ IC(e)** (the share of surprise that registers; departures = events with IC above the idiom's 90th percentile); **PREPARED(m) = H_c over the 2 bars before a designed moment m, against the song's median H_c** (negative = the listener was made sure before the turn).

## Constants, from the listener
- **β** from the mismatch response's decline with context entropy: Quiroga-Martinez et al. 2019 and 2020 found MMN amplitude and d′ fall roughly linearly with stimulus entropy, equally in musicians and non-musicians. β is set so π falls from 1.0 at their low-entropy condition to their measured ratio at the high-entropy condition. **This replaces the paper's corpus anchors** (1.0 at the corpus 10th percentile of trailing entropy, 0.4 at the 90th) **with listener anchors.** The two conditions' entropies and the ratio are to be read from the papers before the bench runs; nothing here sets them from songs.
- **Window lengths** from the short-term memory for tones: the psychological present of about 2 to 3 s; 8 notes and 4 chords are the paper's, kept until a listener figure replaces them.

## What it forbids
1. A turn's departure placed straight after a chromatic, unpredictable stretch (high trailing entropy), expecting it to be heard.
2. Calling a song's surprise "spent" when it fell where precision was low.
3. Melody surprise with no context weighting as a predictor of the listener (Window 46: raw melodic surprise did nothing).

## What the paper already holds, and what is new
Module 11.23 computes registered DU exactly this way (IC × precision from trailing entropy) and prints it as information, moving no rank (fix 1.1). Table AX: melodic registered surprise relates to arousal at 0.267 a unit (p .06) where raw IC does nothing (p .40); **the chord interaction ran the other way (p .04).** **New:** (a) precision anchored in the listener's measured decline, not in corpus percentiles; (b) the onset-time channel added (rhythmic surprise with metrical precision); (c) PREPARED as the measurable form of preparation at a designed moment, the principle's direct consequence for writing.

## Prediction (written now)
- **B3, CoCoPops moments:** within song, demeaned, by rater: arousal at b and b+1 rises with melodic R(e) beyond loudness and position; raw IC adds nothing once R is in. For chords the paper's own test ran the wrong way; this page predicts the precision shape for chords too, so a second wrong sign under listener anchors counts against the principle.
- **B2, probes:** insert one out-of-key chord (♭VI) in the bar after a plain repeated cadence, and the same chord inside a chromatic stretch: R is higher in the first. **Control:** transpose the whole song: R unchanged.
- **B1, P1's places:** at a named place, the set-aside side has the lower PLACED (its surprise fell where it could not register).

## Cheapest check
B3 on CoCoPops (11.23's code, with β re-anchored), then the B2 probe pair.
