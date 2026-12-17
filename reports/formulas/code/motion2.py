"""MOTION, second piece: P at every scale, the journey of journeys (formulas window, 17 Dec 2026, ORDER_the_path.md).
For test songs' PATH_YARDSTICK.md: python3 path_test.py --measure <this file>. It defines P. Higher = a better path.

WHAT IS NEW AGAINST motion.py (MOTION.md sections 10 to 12).
motion.py read the path note by note. Where two sections each end fully at home it could not see their order: the store
is empty between them. But the memory in the model is scale-free (k(u) ~ u^(-1/2)), so the law has no scale of its own
(Derivation 7): the same quantity can be read on the path seen coarsely. Here it is read at every scale:
    scale 0 ........ the notes (motion.py's P, unchanged)
    scale b ........ the path's mean distance from home over blocks of 1, 2, 4, 8 ... bars of sounding time,
                     read by the same rule with the block as the unit of time
    P = the mean of the readings over the scales that have at least four blocks.
A section that dwells far from home is, at the scale of sections, a place far from home; the song's large journey is
the path of those dwellings. Nothing here asks whether any material returns.

WHAT I EXPECT, written before any run of path_test.py on this file:
  T1 sections shuffled ......... reads differently, MORE than motion.py did (its median move was 0.24 of the spread).
  T2, T3, T4, T5, T6 ........... read differently, as before.
  T7 transposed, T8 silence .... exact (sounding time; every ladder from the song's own home).
  T9 not a count of returns .... met.
  T10 a scramble lowers P on every song: A FAILURE AGAIN, near a coin. Made-up songs are not built as journeys.
  T11 the clone test ........... form will fail again (nothing here holds a line's copies alike). I EXPECT ONE MORE
                                 PART TO NARROW: section order, because the coarse scales now prefer sections that
                                 dwell farther from home to come later. Whether it falls under half its spread I do
                                 not know. Chords and tune should keep their spread, as with motion.py.
Constants: as motion.py (the exponent 0.5 and the one-unit offset of k, borrowed; the squares, assumed), and the
doubling ladder of scales (a choice of sampling, with equal weight to each).
"""
import math
import numpy as np
from motion import path, P as P_notes


def _read(Y):
    """the same quantity on a path of equal blocks (values real): share of what was spent that the returns pay back"""
    n = len(Y)
    lo = float(Y.min())
    Z = Y - lo
    top = float(Z.max())
    cost = float((Z * Z).sum())
    if n < 4 or top <= 1e-12 or cost <= 0:
        return None
    vals = np.unique(Z)
    idx = np.arange(n, dtype=float)
    tot = 0.0
    for j in range(1, n):
        if Z[j] >= Z[j - 1]:
            continue
        cuts = vals[(vals >= Z[j]) & (vals <= Z[j - 1])]            # the levels this descent passes
        start = j - 1
        for hi, lw in zip(cuts[:0:-1], cuts[-2::-1]):               # bands from the top down
            L = 0.5 * (hi + lw)
            while start - 1 >= 0 and Z[start - 1] > L:
                start -= 1
            seg = slice(start, j)
            wk = 2.0 * (np.sqrt(j - idx[seg] + 1.0) - np.sqrt(j - idx[seg]))   # the integral of k over each block
            E = float(((Z[seg] - L) * wk).sum())
            tot += E * E * (hi - lw)
    return tot / (cost * math.log(n + 1.0) * top)


def blocks(song, bars):
    """mean distance from home over blocks of `bars` bars of sounding time"""
    ev = path(song)
    if not ev:
        return np.zeros(0)
    size = bars * song["beats"]
    T = ev[-1][0] + ev[-1][1]
    nb = int(T // size)
    if nb < 1:
        return np.zeros(0)
    acc = np.zeros(nb)
    for on, d, x in ev:
        a = on
        end = on + d
        while a < end - 1e-12:
            b = int(a // size)
            if b >= nb:
                break
            step = min(end, (b + 1) * size) - a
            acc[b] += x * step
            a += step
    return acc / size


def readings(song):
    out = {"notes": P_notes(song)}
    bars = 1
    while True:
        Y = blocks(song, bars)
        if len(Y) < 4:
            break
        r = _read(Y)
        if r is not None:
            out[f"{bars} bar"] = r
        bars *= 2
    return out


def P(song):
    r = readings(song)
    return float(np.mean(list(r.values())))
