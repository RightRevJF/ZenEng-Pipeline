"""MOTION, the account kept honestly: ONE store, and what is paid out leaves it (formulas window, 17 Dec 2026).
WORK IN PROGRESS under ORDER_the_path.md; not yet offered to the yardstick.

Three forms came before and each paid the same tension more than once (MOTION.md section 14):
  motion.py ...... a store above every level a fall passes; its best path is a plateau
  motion3, first . a store for every fall, from where it lands; its best path steps home rung by rung, and bare spikes
  motion3, second  a store for every journey of the path's merge tree; its best path is a comb of dips, each dip paid
Here there is one store and it obeys a conservation law:
    while the path is away the store takes in X(t) dt, and what it holds fades as memory fades
          (each parcel taken in at time s counts k(t - s) / k(0) at time t,  k(u) = (u + 1)^(-1/2));
    when the path comes down from X1 to X2 < X1 it pays out the share (1 - X2 / X1) of all it holds, and keeps the rest;
    coming all the way home pays everything.
    WORTH = sum over falls of (what was paid)^2        COST = integral of X^2 dt
    reading = WORTH / (COST x integral_0^T k^2)
"""
import math
import numpy as np


def read(Z, dur=None):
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
    kept = np.zeros(n)                     # the share of each note's parcel still in the store
    worth = 0.0
    for j in range(n):
        if j > 0 and Z[j] < Z[j - 1] - 1e-12:
            r = on[j]
            wk = 2.0 * (np.sqrt(r - on[:j] + 1.0) - np.sqrt(r - end[:j] + 1.0))      # each earlier parcel as it now counts
            held = float((Z[:j] * wk * kept[:j]).sum())
            share = 1.0 - Z[j] / Z[j - 1]
            worth += (held * share) ** 2
            kept[:j] *= (1.0 - share)
        kept[j] = 1.0
    return worth / (cost * math.log(T + 1.0))
