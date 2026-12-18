"""MOTION: the path module that stands (formulas window, 17 Dec 2026, ORDER_the_path.md). It defines P. Higher = better.
For test songs' PATH_YARDSTICK.md: python3 path_test.py --measure <this file>.
It gathers what motion.py to motion5.py worked out and supersedes them (they are kept as the record of four faults).

1. THE PATH (ladders()). At each sounding note the song's distance from its own home on four ladders, in whole steps:
     harmony ... the sounding chord's root, in fifths from the home chord
     between ... 0 if the tune's note is a tone of the sounding chord, 1 if not
     tune ...... the note's distance from the home pitch, in scale steps to the nearer home (0 to 3)
     bar ....... 0 on the bar's first beat, 1 on another beat, 2 between beats
   X = their sum. Time is sounding time; every ladder is counted from the song's own home.

2. THE ACCOUNT (account()). One store, and what is paid out leaves it.
     While the path is away the store takes in its distance; what it holds fades as memory fades, k(u) = (u + 1)^(-1/2).
     A FALL is a stretch in which the path only comes down, however many steps it takes (NEW against motion4/5: there a
     fall paid at every rung, so a path that came home by steps was paid in small coin and read 0.05; but Derivation 6
     says a return takes time, and a descent is one homecoming). At the end of a fall from X1 to X2 the store pays out
     the share (1 - X2/X1) of all it holds, and keeps the rest. The store goes on taking in during the fall.
     reading = sum of (what each fall paid)^2 / (integral of X^2 x integral_0^T k^2),   between 0 and 1.

3. EVERY SCALE, HOME RELATIVE (readings()). The notes less their bar's mean; each bar less the mean of the two bars that
   hold it; and so on up; the longest blocks less the song's mean. At each scale only the stretches above that home are
   journeys. P = the mean of the readings.

4. WHO LEADS (leads()), a second reading, not part of P. For two ladders a and b, the signed area the pair sweeps as the
   song goes, over the product of their spreads and the song's length: positive when a moves first and b follows.
   Walked backwards it changes sign. Derivation 5 says it has a settled sign if the two are remembered for unlike spans.

WHAT I EXPECT, written before any run of path_test.py or of the best-path check on this file:
  Its own best path ............ still the mirror of memory; "late top, short release" now reads near it (was 0.22);
                                 "leap out, step home" reads low but no longer near nothing (was 0.05).
  T1 to T6 ..................... read differently (motion5: 0.71, 0.73, 0.99, 0.88, 0.79, 0.42 of the spread).
  T7, T8 ....................... exact.      T9 ... met.
  T10 a scramble lowers P on every song: A FAILURE, near a coin, as before and for the same reason.
  T11 the clone test ........... four marks of five; form fails (nothing here holds a line's copies alike).
  leads() on made-up songs ..... centred on nothing for every pair (the generator has no reason to make one ladder lead).
Constants: the exponent 0.5 and one-unit offset of k (borrowed); the squares (assumed); the doubling ladder of scales.
"""
import math
import numpy as np

SCALE = [0, 2, 4, 5, 7, 9, 11]
SCALE_MINOR = [0, 2, 3, 5, 7, 8, 10]     # 18 Dec: the ladder is read on the song's own scale. A song says "mode": "minor";
                                         # a raised sixth or seventh then reads as the sixth or seventh degree. No mode: major.
FIFTHS = {0: 0, 4: 1, 3: 1, 1: 2, 5: 3, 2: 4, 6: 5}
LADDERS = ("harmony", "between", "tune", "bar")


def _degree(m, key, mode=None):
    pc = (m - 60 - key) % 12
    return max(i for i, v in enumerate(SCALE_MINOR if mode == "minor" else SCALE) if v <= pc)


def ladders(song):
    """for every sounding note: (sounding-time onset, length, harmony, between, tune, bar)"""
    b = song["beats"]
    out, clock, sound = [], 0.0, 0.0
    for sec in song["sections"]:
        chords = sec.get("chords") or [[] for _ in sec["lines"]]
        for ln, chs in zip(sec["lines"], chords):
            bounds, a = [], 0.0
            for d, r in chs:
                bounds.append((a, a + d, r)); a += d
            u = 0.0
            for d, m in ln:
                if m is not None:
                    r = next((rr for (a0, a1, rr) in bounds if a0 - 1e-9 <= u < a1 - 1e-9), None)
                    deg = _degree(m, song["key"], song.get("mode"))
                    pos = (clock + u) % b
                    out.append((sound, d,
                                FIFTHS.get(r, 0) if r is not None else 0,
                                0 if r is None or (deg - r) % 7 in (0, 2, 4) else 1,
                                min(deg, 7 - deg),
                                0 if pos < 1e-9 or b - pos < 1e-9 else 1 if abs(pos - round(pos)) < 1e-9 else 2))
                    sound += d
                u += d
            clock += u
    return out


def account(Z, dur=None):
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
    kept = np.zeros(n)
    worth = 0.0
    j = 1
    kept[0] = 1.0
    while j < n:
        if Z[j] < Z[j - 1] - 1e-12:
            top = j - 1                                     # the fall starts from the note before
            e = j
            while e + 1 < n and Z[e + 1] < Z[e] - 1e-12:
                e += 1                                      # ... and runs while the path only comes down
            kept[j:e] = 1.0                                 # what is taken in during the fall is in the store too
            r = on[e]                                       # paid on arrival at the fall's last step
            wk = 2.0 * (np.sqrt(r - on[:e] + 1.0) - np.sqrt(r - end[:e] + 1.0))
            held = float((Z[:e] * wk * kept[:e]).sum())
            share = 1.0 - Z[e] / Z[top]
            worth += (held * share) ** 2
            kept[:e] *= (1.0 - share)
            kept[e] = 1.0
            j = e + 1
        else:
            kept[j] = 1.0
            j += 1
    return worth / (cost * math.log(T + 1.0))


def _blocks(ev, size, nb, col=None):
    acc = np.zeros(nb)
    for row in ev:
        on, d = row[0], row[1]
        x = sum(row[2:]) if col is None else row[2 + col]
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
    ev = ladders(song)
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
    z, dur = [], []
    for row in ev:
        k = int(row[0] // bar)
        if k < nbar:
            z.append(max(sum(row[2:]) - means[1][k], 0.0)); dur.append(row[1])
    r = account(z, dur)
    if r is not None:
        out["notes"] = r
    scales = sorted(means)
    for i, b in enumerate(scales):
        Y = means[b]
        if i + 1 < len(scales):
            parent = np.repeat(means[scales[i + 1]], 2)[:len(Y)]
            Y = Y[:len(parent)]
        else:
            parent = np.full(len(Y), float(sum(sum(row[2:]) * row[1] for row in ev) / T))
        r = account(np.clip(Y - parent, 0.0, None))
        if r is not None:
            out[f"{b} bar"] = r
    return out


def P(song):
    r = readings(song)
    return float(np.mean(list(r.values()))) if r else 0.0


def leads(song):
    """for each pair of ladders, read bar by bar: the signed area swept, over (spread a x spread b x bars)"""
    ev = ladders(song)
    out = {}
    if len(ev) < 3:
        return out
    bar = float(song["beats"])
    nbar = int((ev[-1][0] + ev[-1][1]) // bar)
    if nbar < 4:
        return out
    cols = [_blocks(ev, bar, nbar, col=c) for c in range(4)]
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = cols[i] - cols[i].mean(), cols[j] - cols[j].mean()
            sa, sb = a.std(), b.std()
            if sa < 1e-9 or sb < 1e-9:
                continue
            area = 0.5 * float(np.sum(a[:-1] * b[1:] - a[1:] * b[:-1]))
            out[f"{LADDERS[i]} before {LADDERS[j]}"] = -area / (sa * sb * nbar)     # positive: the first moves first
    return out
