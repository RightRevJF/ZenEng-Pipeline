**Mantra: engine checked (Window 105 and Table CO, Lerdahl's distance from the tonic; Module 11.12's H, harmonic tension 0 to 3; vector 66's TPS_STEP); goal (a law for the felt tension curve computed from the notes, so tension and release can be known and placed); mathematics first (this page; prediction below, before any song is read).**

# PR04. Felt tension is tonal distance plus melodic attraction (Lerdahl's model, used whole)

## The principle
Listeners feel tension rise as the music moves away, in tonal space, from where it is heard to belong, and feel melodic notes pulled toward more stable neighbours. Both are computable from chords and melody. A song's tension curve should rise into its turns and fall at its closes; a close is heard as a close only where the curve falls.

## Formula
At each chord event x in key K, with y the event it is heard to depend on (the previous chord for surface tension; the local tonic for hierarchical tension):
- **δ(x → y) = i + j + k**: i = steps between their regions on the circle of fifths; j = steps between their roots on the diatonic circle of fifths; k = pitch classes in x's basic space not in y's (the basic space: root, fifth, triad, diatonic collection, chromatic).
- **Surface dissonance d(x)**: 1 for a non-chord tone in the melody, plus 1 if the chord is not in root position, plus 1 if the melody is not on the root.
- **Tension T(x) = δ(x → y) + d(x).**
- **Attraction** of melodic pitch p to its neighbour q: **α(p → q) = (s_q / s_p) · (1 / n²)**, s the stability level of each in the basic space (root 5, fifth 4, third 3, diatonic 2, chromatic 1), n the semitone distance. The melody's pull at a note = the largest α to a neighbour.

Readings: **T(t)**, the curve by bar (mean over its events); **RELEASE(c)** at each line end or cadence c = T(c−1) − T(c) (positive = a release); **RISE(m)** at a designed turn m = T(m) − mean T over the 4 bars before.

## Constants, from the listener
The weights (all 1 here) and the stability levels are those Lerdahl and Krumhansl (2007) tested against listeners' tension ratings (the paper's notes: r .62 to .77 on short sequences, R .84 to .90 with voice leading added). They come from rating experiments, not from corpora of liked songs. Any reweighting must come from listener data.

## What it forbids
1. A section-final cadence where T does not fall (RELEASE ≤ 0) unless the design declares it open (a half close).
2. A whole section with a flat T(t) (range under 2 units): no motion of tension at all.
3. A designed turn where T falls into the turn (RISE < 0) with no other channel carrying the change.

## What the paper already holds, and what is new
Window 105 computes Lerdahl's chord distance from the tonic across seven bodies of music (Table CO); 11.12's H scores harmonic tension on a 0 to 3 scale by function; vector 66 proposed TPS_STEP. **New:** (a) the whole model, with the melody's attraction and surface dissonance, not the chord's distance alone; (b) the curve read as a law about closes and turns (forbids 1 to 3); (c) its prediction for moment-level ratings.

## Prediction (written now)
- **B3, CoCoPops:** within song, by rater, demeaned: arousal (and, where present, valence's fall) at b and b+1 rises with T(b) beyond loudness and position in the song. The sign is predicted positive for arousal.
- **B2, probes:** replace one cadence's V–I with V–vi: RELEASE at that cadence falls. **Control:** revoice every chord with roots and pitch classes kept (inversions unchanged): T(t) unchanged.
- **B1, P1's places:** where the writer named a close that did not close, the set-aside side has the lower RELEASE there.

## Cheapest check
B3 on CoCoPops (chords, melody and keys are in the files; the TPS rule exists in the paper's code for Window 105), then the probe pair.
