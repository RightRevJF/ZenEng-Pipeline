"""MOTION, second piece: the quantity with an honest account, read at every scale (formulas window, 17 Dec 2026).
For test songs' PATH_YARDSTICK.md: python3 path_test.py --measure <this file>. It defines P. Higher = a better path.

THE PATH is motion.py's, unchanged: at each sounding note, the song's distance from its own home on four ladders
(harmony in fifths; the tune against the chord; the tune from the home pitch; the note's place in the bar), summed.

THE ACCOUNT (motion4.read; MOTION.md section 14). ONE store, and what is paid out leaves it:
    while the path is away the store takes in its distance, and what it holds fades as memory fades, k(u) = (u+1)^(-1/2);
    when the path comes down from X1 to X2 it pays out the share (1 - X2/X1) of all it holds; coming home pays everything;
    reading = sum of (what each fall paid)^2 / (integral of X^2 x integral_0^T k^2),   between 0 and 1.
Its own best path, found by blind climbing, is the mirror of memory: a rise toward the return (Derivation 1). An even
arch reads 0.11, "leap out, step home" 0.05, a comb of dips 0.22, a plateau 0.81.

HOME IS RELATIVE (MOTION.md section 12, after Derivation 7). The law has no scale of its own, so it is read at every
scale, and at each scale home is where the larger journey stands:
    scale "notes" ... each note's distance, less the mean of the bar it lies in
    scale b bars .... each block's mean distance, less the mean of the block twice as long that holds it
    the last scale .. the longest blocks (at least four of them), less the whole song's mean
At each scale only the stretches ABOVE that home are journeys (below it, the path is nearer home than the larger
journey is). The reading is taken on that scale's path with the block as the unit of time.
    P = the mean of the readings over the scales.
The pieces at different scales do not overlap (each is what the next coarser scale leaves out), so nothing is counted
twice. Nothing asks whether any material returns.

WHAT I EXPECT, written before any run of path_test.py on this file:
  T1 sections shuffled ......... reads differently, more than motion.py's 0.24 of the spread.
  T2 lines shuffled, T3 backwards, T4 chords re-chosen, T5 chords all home, T6 rhythm re-dealt: read differently.
  T7 transposed, T8 a bar of silence: exact.
  T9 not a count of returns .... met.
  T10 a scramble lowers P on every song: A FAILURE, near a coin. The made-up songs were not built as journeys, and I
                                 have now checked what this form likes: a scramble of a random path is another random path.
  T11 the clone test ........... form fails again (nothing here holds a line's copies alike; that is give-back's work).
                                 Section order may narrow. I do not know about chord motion under this form.
Constants: the exponent 0.5 and one-unit offset of k (borrowed); the squares (assumed); the doubling ladder of scales.
"""
import numpy as np
from motion import path
from motion4 import read


def _blocks(ev, size, nb):
    acc = np.zeros(nb)
    for on, d, x in ev:
        a, e = on, on + d
        while a < e - 1e-12:
            b = int(a // size)
            if b >= nb:
                break
            step = min(e, (b + 1) * size) - a
            acc[b] += x * step
            a += step
    return acc / size


def readings(song):
    ev = path(song)
    out = {}
    if len(ev) < 3:
        return out
    bar = float(song["beats"])
    T = ev[-1][0] + ev[-1][1]
    nbar = int(T // bar)
    if nbar < 4:
        return out
    means = {1: _blocks(ev, bar, nbar)}
    b = 2
    while nbar // b >= 4:
        means[b] = _blocks(ev, b * bar, nbar // b)
        b *= 2
    # the notes against their bar
    z, dur = [], []
    for on, d, x in ev:
        k = int(on // bar)
        if k < nbar:
            z.append(max(x - means[1][k], 0.0)); dur.append(d)
    r = read(z, dur)
    if r is not None:
        out["notes"] = r
    scales = sorted(means)
    for i, b in enumerate(scales):
        Y = means[b]
        if i + 1 < len(scales):
            parent = np.repeat(means[scales[i + 1]], 2)[:len(Y)]
            Y = Y[:len(parent)]
        else:
            parent = np.full(len(Y), float(np.sum([x * d for _, d, x in ev]) / T))
        r = read(np.clip(Y - parent, 0.0, None))
        if r is not None:
            out[f"{b} bar"] = r
    return out


def P(song):
    r = readings(song)
    return float(np.mean(list(r.values()))) if r else 0.0
