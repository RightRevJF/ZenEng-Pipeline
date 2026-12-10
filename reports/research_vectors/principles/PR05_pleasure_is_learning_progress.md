**Mantra: engine checked (Part IV-B the Wundt-Berlyne curve; Window 99 the surprise band; Module 11.23's two ledgers and the repeat discount of 0.6; vectors 55 and 59, the short-term model; vector 68's SONG_LEARNS_ITSELF); goal (a law for repetition and novelty over a whole song, derived and not fitted, so sameness can be judged from the notes); mathematics first (this page; prediction below, before any song is read).**

# PR05. The reward is the rate at which the listener's model improves (compression progress); the Wundt curve follows

## The principle
A listener learns the song as it goes. What holds attention is not surprise itself but **progress**: the rate at which the listener's model of this song gets better at predicting it (Schmidhuber's compression progress). Random material gives no progress (nothing can be learned); material repeated without change gives a burst of progress and then none (everything is learned). The inverted U between simplicity and complexity is therefore a consequence, not a curve to fit.

## Formula
Let M_t be a model of this song so far (variable-order PPM over the voice's (interval, duration ratio, metric position), and a second over chords), with the listener's memory limits below. Let W be the last w seconds of events.
- **Code length before:** C_before(t) = Σ over e in W of −log2 P(e | M_{t−w}) (the window scored by the model as it stood before hearing it).
- **Code length after:** C_after(t) = Σ over e in W of −log2 P(e | M_t) (the same window re-scored after the model has learned it).
- **Progress LP(t) = [C_before(t) − C_after(t)] / w**, bits a second gained in understanding.

Readings: **LP by tenth of the song**; **LATE_LP** = mean LP over the last 30%; **DEAD** = share of the song's seconds with LP below ε; **NOISE** = share of seconds with IC above the idiom's 90th percentile **and** LP below ε (surprise that teaches nothing).

## Constants, from the listener
- **Memory:** the short-term model forgets: each count decays with a half-life h, and the window w is the psychological present (about 3 s; Pöppel). h is to be taken from listener memory for melody (recognition of a repeated phrase falling with intervening material), not from songs. Until it is read, the bench runs h at two values stated in advance (30 s and 120 s) and reports both.
- **ε:** the smallest progress a listener registers, set from the short-term model's own noise on a fully repeated sequence (no learning left), not from liked songs.

## What it forbids
1. A last third with LATE_LP near zero in every stream (the song has nothing left to teach: the same cell repeated).
2. Long stretches of NOISE (surprise the listener cannot learn from).
3. Both at once in a chorus: a return that adds nothing and a contrast that cannot be learned.
It permits heavy repetition early (learning is fast there) and predicts returns that **vary** after the material is learned.

## What the paper already holds, and what is new
Part IV-B holds the Wundt-Berlyne curve, with Chmiel and Schubert's shift of its apex with familiarity; Window 99 a surprise band; 11.23 discounts a foreknown repeat by 0.6. **New:** (a) the reward is the **change** in code length, not its level, so a band of surprise follows from the law instead of being set from a corpus; (b) the two failure modes (dead and noise) are separate, measurable forbids; (c) the memory half-life is a listener constant.

## Prediction (written now)
- **B2, probes:** repeat the song's first 16 bars to fill its length: LATE_LP falls to near zero and DEAD rises. **Control:** transpose the whole song or change its tempo by 10%: LP by tenth unchanged (intervals and ratios are kept). A second probe: shuffle pitches within each bar: NOISE rises.
- **B4:** no ordering is claimed for the rated songs before reading; the law forbids, it does not rank.
- **B3, CoCoPops:** within song, arousal at b is predicted to rise with LP(b) beyond IC(b), loudness and position. A strong claim; said now.

## Cheapest check
B2 on our seven songs (the probes are mechanical), then B3.
