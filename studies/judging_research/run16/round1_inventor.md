# Round 1, the Inventor: three intrinsic peaks

Objectives read only the song itself. Prototype (no outcome, 3 CPU minutes): 200 Hooktheory clips, 200 engine builds.

**Shared.** Interval i = clip(Δpitch, ±12). Rhythm r = clip(round(2·log2(IOI / median IOI)), ±6); the last IOI is the last note's duration. Percentile = share of neighbours scoring strictly worse, ties half.

**I1. Self-cloze: every note implied by the rest of the song.** f is the mean of log2 P(x_k | both neighbours) − log2 P(x_k), counted from the same song with note k left out. Constant and random melodies both score about 0, so the floor against blandness is built in, with no target value.
```
x = intervals, first 60 notes (at least 24)
P(x)     = (U−1+0.5)/(L−1+0.5·25)
P(x|a)   = (B−1+P(x))/(Bc−1+1)
P(x|a,b) = (T−1+P(x|a))/(C−1+1)
neighbours: every note ±1, ±2 semitones
```
Prototype: real 0.845, engine 0.762; real with shuffled pitches 0.55.
**Prediction: the real median beats the engine's by at least 6 points.**

**I2. A rhythm peak, the chant.** Same f on the joint symbol (i, r), alphabet 325. Neighbours: every swap of two adjacent unequal IOIs, with pitches fixed.
Prototype: real 0.833, engine 0.795. Rhythm alone: 0.867 against 0.841.
**Prediction: real minus engine is at least 3 points, and at least 3 points below I1's gap.** Then the engine's miss is pitch placement inside repeated rhythms, not the rhythms.

**I3 (the strange idea; P11-2 as an objective). Form as a peak of predictive information.**
```
phrases: first 80 notes; break at rest >= 0.5 median IOI or IOI >= 2.5 median
         phrases >= 3 notes; keep songs with 4 to 10 phrases
         each phrase's first interval -> start marker (swaps keep content)
f = sum over boundaries of LZ76(future) − LZ76(future | past)
neighbours: every swap of two phrases
```
Content is fixed, so no floor is needed. P11-2 died as a feature (run 12), never tried as a form peak.
Prototype: real 0.60, its shuffled orders 0.48. Engine 0.375, below its own shuffles (0.47): it repeats lines back to back.
**Predictions:**
- (a) Real minus engine is at least 15 points, with phrase count partialled out (engine 9.4 phrases, real 6.5).
- (b) Counted within artist (chair.md model): β = +0.02 per SD.

**Cost.** About 0.03 s per song each in pure Python; all three on 15,000 songs plus 1,200 builds take about 10 minutes on 2 cores. Scripts: scratchpad inv16/proto.py, proto2.py.
