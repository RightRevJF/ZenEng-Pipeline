**Mantra: engine checked (Module 9.14, Huron 2001's voice-leading costs for the demo keyboard and pad; 27.42, 27.43 parts; Windows 118, 119; vector 65's MASK and SYNC); goal (a part-writing law derived from hearing, so the accompaniment can be known to work from the notes); mathematics first (this page; prediction below, written before any song is read).**

# PR01. The voice is the protected stream (stream segregation, applied to songs)

## The principle
The ear sorts sounds into streams by onset synchrony, pitch proximity, harmonicity and common motion. A song works only if the sung line is heard as one stream of its own throughout, and the band forms **at most two further streams** at any moment. Every part-writing rule that matters for a song follows from keeping those conditions, as Huron (2001) derived the voice-leading rules from the same cues.

## Formula (per sung note n, then per song)
For each sung note n (pitch p_n, from on_n to off_n) and each accompanying note a overlapping it:
- **band(n, a) = 1** if |p_n − p_a| < B(p_n), the critical bandwidth at the sung pitch in semitones, **B(p) = 12 · log2(1 + ERB(f)/f)**, with **ERB(f) = 24.7 (4.37 f/1000 + 1)** Hz and f the sung pitch's frequency.
- **fuse(n, a) = 1** if the interval is a unison, octave or fifth (mod 12: 0, 7) **and** |on_n − on_a| ≤ Δ **and** the next notes of both move in the same direction by the same interval class (parallel perfect motion).
- **cover(n) = 1** if any overlapping a has band = 1 or fuse = 1.

**VOICE_CLEAR = 1 − (Σ over sung notes of duration × cover) ÷ (total sung duration).**

**STREAMS(t)** = the number of independent streams sounding at time t, counting the voice as one and each accompaniment part as one, then merging two parts into one stream when ≥ 80% of their onsets fall within Δ of each other and their pitch distance stays within one octave (they fuse into one texture). **OVER = share of sung time with STREAMS(t) > 3.**

## Constants, from the listener
- **ERB(f):** Glasberg and Moore (1990), from auditory masking. At middle C (262 Hz) B ≈ 3.2 semitones (a minor third); at G2 (98 Hz) B ≈ 5.3 semitones. Not set from any song.
- **Δ = 30 ms** onset asynchrony below which tones are heard as one onset (Rasch 1978, ensemble asynchrony and perception; value to be confirmed from the source before the bench is run).
- **Three streams** at once: tracking accuracy .83 with two voices, .72 with three, .63 with four (Siedenburg 2021); Huron (1989) puts the count limit near three.
- **Fusion order** unison > octave > fifth: Stumpf's tonal fusion, the basis of Huron 2001's parallel-perfects rule.

## What it forbids
1. An accompanying note inside the sung pitch's critical band while the voice sounds (a pad or colour on or a step from the sung note).
2. Parallel unisons, octaves or fifths between the voice and a part that is meant to be heard separately (a declared doubling is exempt: it is fusion by design).
3. More than three streams at once under the voice.
It permits anything else: wide registers, busy figures, many parts, so long as they fuse into at most two streams and stay out of the voice's band.

## What the paper already holds, and what is new
Module 9.14 (v60) gives the demo keyboard and pad Huron's costs: common tones, nearest motion, no parallel fifths or octaves (cost 6.0), among the band's own voices. Vector 65 proposed MASK at a fixed ±3 semitones. **New:** (a) the **voice** is the protected stream, and the law is read against it, not only among the accompaniment's voices; (b) the band is **register-dependent** (ERB): a part four semitones from the voice is clear of it at middle C (band about 3.2 semitones) but inside it at G2 (about 5.3); (c) the **three-stream limit** as a forbid.

## Prediction (written now)
- **B2, probes:** move one colour part's notes into the sung pitch's band (rhythm kept): VOICE_CLEAR falls. **Control:** move the same part an octave down, out of band: VOICE_CLEAR unchanged (± 0.01). Add a fourth independent part (new rhythm): OVER rises. **Control:** add an octave doubling of an existing part (fuses): OVER unchanged.
- **B1, P1's places:** where the writer named a fault in the accompaniment, the set-aside side has the lower VOICE_CLEAR at that place. Most P1 pairs hold the voice and chords only, so expect few readable pairs; say how many.
- **B4:** no ordering claim is made on the rated songs before reading: the law is a floor, not a rank.

## Cheapest check
B2 on our seven songs (probes are exact and cheap), then B1 where parts exist. CoCoPops cannot carry it (no parts).
