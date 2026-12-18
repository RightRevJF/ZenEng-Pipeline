"""Memory in real time, with the same span H that looks forward (formulas window, 18 Dec 2026, 00:00 ET; bare paths).

Versions 1 to 3 count memory in each scale's own units (a finished unit held as one thing) and weigh a return by its
unit's length. Two faults follow that I named but did not mend: almost all the worth sits in the large scales (nothing
inside the bar matters), and Q reads tempo only through foresight and so prefers slow, more strongly in version 3.

Tried here, on one scale and then on a bare grid: ONE CLOCK AND ONE SPAN.
    memory:    k(t) = (t / H + 1)^(-1/2),  t in seconds: nothing fades inside the felt present H, then as before;
    store:     E(r) = integral of Z(t) kept(t) k(r - t) dt, in real time;
    worth:     (what the store pays)^p x (1 + s A), with NO factor for the unit's length;
    effort:    integral of Z^2 dt, in real time;        reading: (worth a second) / (effort a second)^(p/2).
H = 4 s is then the one span of the listener: how far back the present reaches before it fades, and how far ahead a
return can be enjoyed. No scale has its own memory, and no scale is given a weight.

WHAT I EXPECT, written before any run:
 E1. The reading of the best journey, as a function of the journey's whole length D, has a top at a few spans
     (between 8 and 40 seconds) and falls on both sides; a journey under one second reads under a third of the top.
     (By hand: for D << H the reading grows as D^(p-1); for D >> H it falls as D^(-(2-p)/2) times a logarithm.)
 E2. The shapes are of version 2's kind: where units are short, out at once and home by steps; where long, a late
     top and a step of release.
 E3. The best count of units is whatever brings D near the top: many when units are short, two to four when a unit
     is about H or longer.
 E4. A field of four scales (4 x 4 x 4 x 4 beats, each scale's best journey, equal effort) read at tempos from 40 to
     240 beats a minute has its best tempo inside that range, between 60 and 180, not at either end.
"""
import math, random, sys
import numpy as np

P, S, H = 1.3, 2.0, 4.0


def account_rt(Z, real, p=P, s=S, h=H):
    Z = np.asarray(Z, float); real = np.asarray(real, float); n = len(Z)
    cost = float((Z * Z * real).sum())
    if n < 2 or cost <= 0:
        return 0.0, cost
    on = np.concatenate([[0.0], np.cumsum(real)[:-1]]); end = on + real
    kept = np.zeros(n); kept[0] = 1.0
    worth, j = 0.0, 1
    while j < n:
        if Z[j] < Z[j - 1] - 1e-12:
            top, e = j - 1, j
            while e + 1 < n and Z[e + 1] < Z[e] - 1e-12:
                e += 1
            kept[j:e] = 1.0
            r = on[e]
            wk = 2.0 * h * (np.sqrt((r - on[:e]) / h + 1.0) - np.sqrt((r - end[:e]) / h + 1.0))
            held = float((Z[:e] * wk * kept[:e]).sum())
            share = 1.0 - Z[e] / Z[top]
            seen = 0.0
            for i in range(top + 1, e):
                togo = real[i] * (Z[i] - Z[e]) / (Z[i - 1] - Z[i])
                seen += math.exp(-max(togo - real[i], 0.0) / h) * (1.0 - math.exp(-real[i] / h))
            if e - top > 1:
                seen = min(seen, 1.0 - math.exp(-float(real[top + 1:e].sum()) / h))
            worth += (held * share) ** p * (1.0 + s * seen)
            kept[:e] *= (1.0 - share); kept[e] = 1.0
            j = e + 1
        else:
            kept[j] = 1.0; j += 1
    return worth, cost


def rate(z, u):
    Z = np.tile(z, max(3, 96 // len(z))); real = np.full(len(Z), u)
    w, c = account_rt(Z, real); T = real.sum()
    return (w / T) / (c / T) ** (P / 2) if c > 0 else 0.0


_B = {}


def best(n, u, iters=900):
    key = (n, round(u, 5))
    if key in _B:
        return _B[key]
    rng = random.Random(1000 * n + int(1000 * u)); t = np.arange(n - 1)
    starts = [(n - 1 - t) ** -0.5, (n - 1.0 - t) / (n - 1), np.ones(n - 1), np.sin(np.pi * (t + 0.5) / (n - 1))] + [np.array([rng.random() for _ in t])]
    b = (-1.0, None)
    for z0 in starts:
        z = np.concatenate([np.clip(np.asarray(z0, float), 0, 1), [0.0]]); q = rate(z, u)
        for _ in range(iters if n > 2 else 1):
            y = z.copy(); k = rng.randrange(n - 1); y[k] = min(1.0, max(0.0, y[k] + rng.gauss(0, 0.12))); q2 = rate(y, u)
            if q2 >= q: z, q = y, q2
        if q > b[0]: b = (q, z / max(z.max(), 1e-9))
    _B[key] = b
    return b


if __name__ == "__main__":
    print("One scale. The best journey of n units of u seconds: its reading, its shape (0 to 9), its whole length D.")
    units = (0.125, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0)
    table = {}
    for u in units:
        row = []
        for n in (2, 3, 4, 6, 8):
            q, z = best(n, u); table[(n, u)] = q
            row.append(f"n={n}: {q:6.3f} [{' '.join(str(int(round(9 * v))) for v in z)}]")
        bn = max((2, 3, 4, 6, 8), key=lambda n: table[(n, u)])
        print(f"  u = {u:6.3f} s   " + "   ".join(row) + f"    best n = {bn} (D = {bn * u:.1f} s)")
    print("\nThe best reading at each whole length D (over the n and u above that give it):")
    byD = {}
    for (n, u), q in table.items():
        byD[n * u] = max(byD.get(n * u, 0.0), q)
    top = max(byD.values())
    print("  " + "   ".join(f"D={D:g}s: {q / top:.2f}" for D, q in sorted(byD.items())))

    # a field of four scales at several tempos
    print("\nA field of four scales (4 beats x 4 bars x 4 lines x 4 sections), each scale's own best journey, equal effort, by tempo:")
    for bpm in (40, 60, 80, 100, 120, 150, 180, 240):
        b = 60.0 / bpm; N = 256
        real = np.full(N, b); W = C = 0.0; shares = []
        for lev, size in enumerate((1, 4, 16, 64)):
            u = size * b
            q, z = best(4, u, iters=500)
            zz = z / math.sqrt((z * z).mean())
            Zs = np.tile(zz, N // (4 * size)) if lev else np.tile(np.roll(zz, 1), N // 4)
            w, c = account_rt(Zs, np.full(len(Zs), u))
            W += w; C += c; shares.append(w)
        T = N * b
        print(f"  {bpm:3d} a minute: reading {(W / T) / (C / T) ** (P / 2):.3f};  share of the worth by scale (beat, bar, line, section): " + ", ".join(f"{x / sum(shares):.2f}" for x in shares))
