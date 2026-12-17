"""PATH, third piece: a home that moves. Made-up songs only.

Home is a latent the listener tracks, and it may change: a hidden Markov chain over the 24 keys. Each half-beat it
stays with chance 1 - RHO, or moves, to a near key (a fifth away, or the relative) more readily than a far one.
Evidence is as before (probe-tone profiles for melody notes and chord tones). The listener's belief b_t over keys is
the forward filter. Then, at every arrival (a chord that is the tonic of the key the listener now favours, on a bar's
downbeat):
  d(t-) = -log b_{t-}(that key)   how much the listener doubted, just before, that this was home
  p(t-) = the pull back toward that key's tonic, as in arrivals.py, read RELATIVE TO THAT KEY
  worth = d x p.
So one formula covers a return home after a journey within the key, a modulation (arriving in a new home, foreseen or
not), a return to the first home after one, and a final lift. Constants stated: RHO = 1/64 a half-beat (about one move
of home in eight bars, as a prior); near keys weigh 1, far keys 0.1."""
import numpy as np
import expectation_path as EP
from directed import FUNC, DEG_PULL

RHO = 1 / 64


def _trans():
    W = np.full((24, 24), 0.1)
    for k in range(24):
        maj, t = k < 12, k % 12
        near = [((t + 7) % 12) + (0 if maj else 12), ((t + 5) % 12) + (0 if maj else 12),
                ((t + 9) % 12) + 12 if maj else ((t + 3) % 12)]
        for n in near: W[k, n] = 1.0
        W[k, k] = 0.0
    W = W / W.sum(1, keepdims=True) * RHO
    np.fill_diagonal(W, 1 - RHO)
    return W


TR = _trans()


def belief(s):
    T, ev = EP._evidence(s)
    E = ev["mel"] + ev["har"]
    b = np.full(24, 1 / 24); out = np.zeros((len(T), 24))
    for i in range(len(T)):
        b = b @ TR
        lb = np.log(b) + E[i]; lb -= lb.max(); b = np.exp(lb); b /= b.sum()
        out[i] = b
    return T, out


def worth(s, detail=False):
    T, B = belief(s); t0 = T[0]
    har = sorted(s["har"]); mel = sorted(s["mel"])
    tot, rows = 0.0, []
    for k in range(1, len(har)):
        o, du, r, q = har[k]
        if abs((o - t0) % 4) > 1e-9 or q not in ("", "m"): continue
        i = int(round((o - t0) / EP.STEP))
        after = B[min(i + 3, len(T) - 1)]                      # the key the listener favours once the chord has sounded
        key = int(np.argmax(after)); tonic = key % 12
        if (r - tonic) % 12 != 0 or (q == "m") != (key >= 12): continue
        before = B[max(i - 1, 0)]
        d = -np.log(before[key])
        ph = FUNC.get((har[k - 1][2] - tonic) % 12, ("X", 0.05))[1]
        prev = [m for m in mel if m[0] < o - 1e-9]
        pm = DEG_PULL.get((prev[-1][2] - tonic) % 12, 0.05) if prev else 0.05
        pr = 0.8 if int(round((o - t0) / 4)) % 4 == 0 else 0.3
        p = (ph * pm * pr) ** (1 / 3)
        tot += d * p; rows.append((o, "CDEFGAB"[[0, 2, 4, 5, 7, 9, 11].index(tonic)] if tonic in [0, 2, 4, 5, 7, 9, 11] else tonic, round(d, 2), round(p, 2)))
    return (round(tot, 3), rows) if detail else round(tot, 3)
