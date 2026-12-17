"""PATH, second piece, as a derivation rather than a filter. Made-up songs only.

A journey and a wandering both take the listener far from home. What differs is whether the listener can SEE the way
home coming: in a journey the return is predicted just before it happens; in a wandering it comes unannounced or not
at all. So the worth of an arrival is two things the listener holds at the moment before it:
  d(t-)  how far from home the listener was (the doubt the arrival resolves), and
  p(t-)  how strongly the listener predicted home NOW (the pull back): for each part, the chance its next event is home
         given the event now (harmony: the chord's function; melody: the degree's tendency; rhythm: a phrase downbeat
         due), combined across the parts.
ARRIVAL WORTH = sum over the song's arrivals (the tonic chord on a bar's downbeat) of d(t-) x p(t-).
p combined as the geometric mean of the three parts ("together": every part must point home) and as their mean.
A sum over events of a state that carries history: order is seen through d and p, both made by what came before."""
import numpy as np
import expectation_path as EP
from directed import FUNC, DEG_PULL


def worth(s, together=True):
    st = EP.state(s); Tfull = EP._grid(s); j = len(Tfull) - len(st["d"]); T = Tfull[j:]; d = st["d"]
    key = EP.home(s)[0]; tonic = key % 12; t0 = Tfull[0]
    har = sorted(s["har"]); mel = sorted(s["mel"])
    tot = 0.0; n = 0
    for k in range(1, len(har)):
        o, du, r, q = har[k]
        if (r - tonic) % 12 != 0 or abs(((o - t0) % 4)) > 1e-9 or o < T[0]: continue
        ph = FUNC.get((har[k - 1][2] - tonic) % 12, ("X", 0.05))[1]
        before = [m for m in mel if m[0] < o - 1e-9]
        pm = DEG_PULL.get((before[-1][2] - tonic) % 12, 0.05) if before else 0.05
        bar = int(round((o - t0) / 4)); pr = 0.8 if bar % 4 == 0 else 0.3
        p = (ph * pm * pr) ** (1 / 3) if together else (ph + pm + pr) / 3
        i = int(round((o - T[0]) / EP.STEP)) - 1
        tot += d[max(i, 0)] * p; n += 1
    return round(tot, 3), n
