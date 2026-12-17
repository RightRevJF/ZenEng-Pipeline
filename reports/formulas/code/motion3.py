"""MOTION, the quantity corrected (formulas window, 17 Dec 2026, ORDER_the_path.md). It defines P. Higher = a better path.
For test songs' PATH_YARDSTICK.md: python3 path_test.py --measure <this file>.

WHY THIS FILE EXISTS (MOTION.md section 14). motion.py summed, over EVERY LEVEL a descent passes, the square of the store
above that level. My own check (motion_best_path.py) showed that sum likes a plateau best: go out fast, sit far away,
drop home at the end. That contradicts Derivation 1 on the same page (the best journey RISES toward its return). A second
try (one store for every fall, counted from where it lands) paid the same tension again at every rung of a descent, and
liked "leap out, step home" and bare spikes best (motion_best_path3_output.txt, first run, kept). Both faults were in
what counts as ONE journey. Here a journey is what the path itself marks off, with no threshold:

    A JOURNEY is a stretch during which the path stays above a level, begun where it rose through that level and ended
    where it comes back to it. Two journeys are told apart only where the path dips between them (a merge): the stretch
    above the dip on either side is a journey from that dip's level, and the whole is a journey from the level below.
    A stretch that only climbs or only falls is one journey however tall. (This is the path's merge tree.)

    For each journey J, floor L, ended by the return at time r:
        E(J) = integral over the journey of (X(t) - L) k(r - t) dt                what its return pays out
    A journey that never comes back before the song ends is paid nothing.
    WORTH = sum over journeys of E(J)^2          COST = integral of (X - lowest)^2 dt
    reading = WORTH / (COST x integral_0^T k^2),     k(u) = (u + 1 unit)^(-1/2)

For one journey alone the reading is at most 1, reached by the mirror of memory (Derivation 1). Journeys inside journeys
are each paid (Derivation 4), so the whole can pass 1. It is read at every scale (Derivation 7): the notes, then the
path's mean distance from home over blocks of 1, 2, 4, 8 ... bars; P is the mean of the readings.
The four ladders and the path are motion.py's, unchanged.

WHAT I EXPECT, written before any run of path_test.py on this file:
  Its own best path (motion_best_path3.py, run first) ... a rise toward the return, topping late, perhaps with smaller
                                 journeys riding on it. If it is a plateau, or steps home, or bare spikes, this form is
                                 wrong as the last two were and I will say so.
  T1 to T6 ..................... read differently, T1 more than motion.py's 0.24.
  T7, T8 ....................... exact.
  T9 ........................... met.
  T10 a scramble lowers P on every song: A FAILURE, near a coin, as before and for the same reason.
  T11 the clone test ........... form fails again (nothing holds a line's copies alike). Section order may narrow.
                                 I do not know whether chord motion keeps its spread under this form.
Constants: the exponent 0.5 and one-unit offset of k (borrowed); the squares (assumed); the doubling ladder of scales.
"""
import math
import numpy as np
from motion import path


def read(Z, dur=None):
    """WORTH / (COST x integral of k^2) for a path given as values Z over steps of lengths dur (default 1 each)"""
    Z = np.asarray(Z, dtype=float)
    n = len(Z)
    if n < 3:
        return None
    dur = np.ones(n) if dur is None else np.asarray(dur, dtype=float)
    on = np.concatenate([[0.0], np.cumsum(dur)[:-1]])
    end = on + dur
    T = float(end[-1])
    Z = Z - Z.min()
    cost = float((Z * Z * dur).sum())
    if cost <= 0:
        return None
    worth = 0.0

    def runs_above(lo, hi, level):
        out, a = [], None
        for i in range(lo, hi):
            if Z[i] > level + 1e-12:
                if a is None:
                    a = i
            elif a is not None:
                out.append((a, i)); a = None
        if a is not None:
            out.append((a, hi))
        return out

    stack = [(a, b, 0.0) for a, b in runs_above(0, n, 0.0)]
    while stack:
        lo, hi, floor = stack.pop()
        if hi < n:                                          # the journey comes back: it is paid
            r = on[hi]
            wk = 2.0 * (np.sqrt(r - on[lo:hi] + 1.0) - np.sqrt(r - end[lo:hi] + 1.0))
            E = float(((Z[lo:hi] - floor) * wk).sum())
            worth += E * E
        a, b = lo, hi                                       # look for the dips that part smaller journeys
        while True:
            m = float(Z[a:b].min())
            subs = runs_above(a, b, m)
            if len(subs) >= 2:
                stack.extend((x, y, m) for x, y in subs)
                break
            if not subs:
                break
            a, b = subs[0]                                  # one stretch only: no dip here, look higher
    return worth / (cost * math.log(T + 1.0))


def blocks(song, bars):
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
    if len(ev) >= 3:
        r = read([e[2] for e in ev], [e[1] for e in ev])
        if r is not None:
            out["notes"] = r
    bars = 1
    while True:
        Y = blocks(song, bars)
        if len(Y) < 4:
            break
        r = read(Y)
        if r is not None:
            out[f"{bars} bar"] = r
        bars *= 2
    return out


def P(song):
    r = readings(song)
    return float(np.mean(list(r.values()))) if r else 0.0
