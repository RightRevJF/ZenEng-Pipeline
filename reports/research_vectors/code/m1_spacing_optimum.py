"""M1 (the mathematics window): the schedule of a song's returns that a listener's memory retains best.
Pure mathematics on the Pavlik-Anderson (2005) activation model; no song is read. Research vectors, 13 Dec 2026.

Model (axioms A2 to A4 of the derivation):
  activation at time T:      m(T) = ln sum_i (T - t_i)^(-d_i)
  decay of presentation i:   d_i  = c * exp(m(t_i)) + a      (m(t_1) = -inf, so d_1 = a)
  recall at a later meeting: p = 1 / (1 + exp((tau - m) / s))
  time after the song (between sessions) is scaled by h.
Parameter sets (Pavlik and Anderson 2005, Table 1 experiment fit; and their refit of Glenberg 1976):
  P&A:      a 0.167, c 0.232, s 0.252, tau -0.669, h 0.031
  Glenberg: a 0.104, c 0.374, s 0.4,   tau -0.669, h 0.031 (h not refitted there; P&A's value used, stated)
"""
import math
import numpy as np
from scipy.optimize import minimize

SETS = {"PA2005": dict(a=0.167, c=0.232, s=0.252, tau=-0.669, h=0.031),
        "Glenberg": dict(a=0.104, c=0.374, s=0.4, tau=-0.669, h=0.031)}


def activation_after(times, D, R_days, P):
    """m at the next meeting, R_days after a song of length D seconds whose unit was presented at `times` (s from the start)."""
    d = []
    for i, t in enumerate(times):
        if i == 0:
            d.append(P["a"])
            continue
        acc = sum((t - times[j]) ** (-d[j]) for j in range(i))
        d.append(P["c"] * acc + P["a"])  # exp(m) = acc
    T = D + P["h"] * R_days * 86400.0
    return math.log(sum((T - times[i]) ** (-d[i]) for i in range(len(times))))


def recall(m, P):
    return 1.0 / (1.0 + math.exp((P["tau"] - m) / P["s"]))


def best_schedule(n, D, L, R_days, P, seed=1):
    """Best onsets for n presentations of a unit of length L: first at 0, last at D - L (the whole song used),
    every gap >= L, the free time shared by a softmax (corrected 13 Dec 16:58; the first form rescaled and could stall).
    Multi-start Nelder-Mead. Returns (m, times)."""
    if n * L > D:
        return None, None
    if n == 1:
        return activation_after([0.0], D, R_days, P), [0.0]
    free = (D - L) - (n - 1) * L

    def times_from(x):
        z = np.concatenate([[0.0], x]); w = np.exp(z - z.max()); w /= w.sum()
        return np.concatenate([[0.0], np.cumsum(L + free * w)])

    if n == 2:
        t = times_from(np.zeros(0)); return activation_after(list(t), D, R_days, P), list(t)
    rng = np.random.default_rng(seed)
    f = lambda x: -activation_after(list(times_from(x)), D, R_days, P)
    starts = [np.zeros(n - 2), np.linspace(0, -2, n - 1)[1:], np.linspace(0, 2, n - 1)[1:]] + [rng.normal(0, 1, n - 2) for _ in range(6)]
    best = min((minimize(f, x0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-6, fatol=1e-10)) for x0 in starts),
               key=lambda r: r.fun)
    return -best.fun, list(times_from(best.x))


def even(n, D, L):
    return [i * (D - L) / (n - 1) for i in range(n)] if n > 1 else [0.0]


if __name__ == "__main__":
    D, L = 180.0, 8.0
    for name, P in SETS.items():
        for R in (7,):
            print(f"== {name}, next meeting after {R} day(s); song {D:.0f} s, unit {L:.0f} s")
            rows = []
            for n in range(1, 13):
                me = activation_after(even(n, D, L), D, R, P)
                mb, tb = best_schedule(n, D, L, R, P)
                mm = activation_after([i * L for i in range(n)], D, R, P)  # massed, back to back
                rows.append((n, me, mb, mm))
                gaps = np.diff(tb) if tb and len(tb) > 1 else []
                print(f"n {n:2d}  even m {me:+.3f} p {recall(me,P):.3f}   best m {mb:+.3f} p {recall(mb,P):.3f}  "
                      f"massed p {recall(mm,P):.3f}   best gaps {' '.join(f'{g:.0f}' for g in gaps)}")
            nb = max(rows, key=lambda r: r[2])[0]
            ne = max(rows, key=lambda r: r[1])[0]
            print(f"   optimum count: best-schedule n* = {nb}, even-spacing n* = {ne}")
