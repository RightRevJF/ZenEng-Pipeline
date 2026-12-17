"""EQUATIONS.md as code, second form: the one quantity Q, and the solver that writes by it (formulas window, 17 Dec 2026).
For the path yardstick: python3 path_test.py --measure <this file>   (it defines P = Q). Made-up songs only.
The first form is kept as equations_v1.py with its yardstick reading; what changed and why is in EQUATIONS.md part 2.

THE PATH.  X(t) = the song's distance from its own home at each sounding note, on five ladders, in whole steps:
  harmony, between, tune, bar (MOTION's four, motion_path.ladders) and
  heard ... how unheard the line is that the note stands in: HEARD x (1 - the best agreement with any earlier line),
            agreement = the share of the line's time on which an earlier line, laid on it from its start, has the same
            scale degree (half) and the same chord (half). A line sung again stands at home on this ladder.
THE SCALES are the song's own parts: the note in its bar, the bar in its line, the line in its section, the section in
  the song. At each scale Z = (the unit's mean X) - (the mean of the unit that holds it), where that is above zero:
  HOME AT EACH SCALE IS WHERE THE LARGER JOURNEY STANDS.
THE ACCOUNT at each scale (one store, conserved): while Z is away the store takes it in; what it holds fades as memory
  fades, k(n) = (n + 1)^(-1/2), n counted in that scale's own units (a finished unit is held as one thing); a fall is
  one homecoming however many steps it takes, and pays out the share (1 - Z2/Z1) of the store.
  worth of a return = (what it paid)^p.
THE QUANTITY:   Q = (W / T) / (C / T)^(p/2),
  W = sum over scales of (the length of that scale's unit) x (the worth of its returns),
  C = sum over scales of the integral of Z^2 over time,      T = the song's sounding length.
  One thing: the worth of the song's homecomings for the effort of its goings away, a beat.
CONSTANTS: P_WORTH (1 < p < 2 is derived; the value is tied to the best journey length, part 5; 1.3 here);
  HEARD = 3 steps (assumed: unheard matter stands as far off as the tune's farthest note);
  the memory's exponent 0.5 and one-unit offset (borrowed).
"""
import math, random
import numpy as np
from motion_path import ladders, FIFTHS, SCALE, _degree

P_WORTH = 1.3
HEARD = 3.0
RHO = 4


def away_for(p):
    """the best number of units away before a return (Derivation 3): x / ((1 + x) ln(1 + x)) = (2 - p) / p"""
    lo, hi = 1e-6, 1e9
    f = lambda x: x / ((1 + x) * math.log(1 + x)) - (2 - p) / p
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


# ------------------------------------------------------------------ the account
def account(Z, dur=None, p=None):
    """-> (worth, cost): worth = sum over falls of (store paid)^p; cost = sum of Z^2 x length. Z >= 0."""
    p = P_WORTH if p is None else p
    Z = np.asarray(Z, dtype=float)
    n = len(Z)
    dur = np.ones(n) if dur is None else np.asarray(dur, dtype=float)
    cost = float((Z * Z * dur).sum())
    if n < 2 or cost <= 0:
        return 0.0, cost
    on = np.concatenate([[0.0], np.cumsum(dur)[:-1]])
    end = on + dur
    kept = np.zeros(n); kept[0] = 1.0
    worth, j = 0.0, 1
    while j < n:
        if Z[j] < Z[j - 1] - 1e-12:
            top, e = j - 1, j
            while e + 1 < n and Z[e + 1] < Z[e] - 1e-12:
                e += 1
            kept[j:e] = 1.0
            r = on[e]
            wk = 2.0 * (np.sqrt(r - on[:e] + 1.0) - np.sqrt(r - end[:e] + 1.0))
            held = float((Z[:e] * wk * kept[:e]).sum())
            share = 1.0 - Z[e] / Z[top]
            worth += (held * share) ** p
            kept[:e] *= (1.0 - share)
            kept[e] = 1.0
            j = e + 1
        else:
            kept[j] = 1.0
            j += 1
    return worth, cost


def _unit_means(on, dur, X, bounds):
    """mean of the step function X over each [bounds[i], bounds[i+1])"""
    nb = len(bounds) - 1
    acc = np.zeros(nb)
    i = 0
    for a, d, x in zip(on, dur, X):
        e = a + d
        while i < nb - 1 and bounds[i + 1] <= a + 1e-12:
            i += 1
        k = i
        while a < e - 1e-12 and k < nb:
            step = min(e, bounds[k + 1]) - a
            if step > 0:
                acc[k] += x * step
            a += max(step, 0.0)
            k += 1
    width = np.diff(bounds)
    return acc / np.where(width > 0, width, 1.0)


def _parent(mid, bounds):
    return np.clip(np.searchsorted(bounds, mid, side="right") - 1, 0, len(bounds) - 2)


def core(on, dur, X, scales, p=None, detail=False):
    """on, dur, X: the path as steps. scales: [(name, bounds), ...] from the smallest unit above the note upward."""
    p = P_WORTH if p is None else p
    on, dur, X = np.asarray(on, float), np.asarray(dur, float), np.asarray(X, float)
    T = float(dur.sum())
    if T <= 0 or len(X) < 3:
        return (0.0, {}) if detail else 0.0
    song_mean = float((X * dur).sum() / T)
    means = [(_unit_means(on, dur, X, b)) for _, b in scales]
    W = C = 0.0
    parts = {}
    # the notes, in the smallest unit
    if scales:
        par = means[0][_parent(on + dur / 2, scales[0][1])]
    else:
        par = np.full(len(X), song_mean)
    w, c = account(np.clip(X - par, 0, None), dur, p)
    W += w; C += c; parts["note"] = (w, c, 1.0)
    for i, (name, b) in enumerate(scales):
        mid = (b[:-1] + b[1:]) / 2
        par = means[i + 1][_parent(mid, scales[i + 1][1])] if i + 1 < len(scales) else np.full(len(mid), song_mean)
        Z = np.clip(means[i] - par, 0, None)
        width = np.diff(b)
        u = float(width.mean())
        w, _ = account(Z, None, p)
        c = float((Z * Z * width).sum())
        W += u * w; C += c; parts[name] = (u * w, c, u)
    q = (W / T) / (C / T) ** (p / 2) if C > 0 else 0.0
    return (q, parts) if detail else q


# ------------------------------------------------------------------ the song's path and parts
def _agree(a, b):
    """the share of line a's time on which line b, laid on it from the start, has the same degree (half) and chord (half)"""
    tot = sum(d for _, d, _, _ in a)
    if tot <= 0:
        return 0.0
    got = 0.0
    for o, d, deg, root in a:
        for o2, d2, deg2, root2 in b:
            if o2 - 1e-9 <= o < o2 + d2 - 1e-9:
                got += d * (0.5 * (deg == deg2 and abs(o - o2) < 1e-9) + 0.5 * (root == root2))
                break
    return got / tot


def path(song):
    """-> on, dur, X (sounding time) and the bounds of the song's own bars, lines and sections"""
    ev = ladders(song)
    b = float(song["beats"])
    sigs, line_of, lb, sb = [], [], [0.0], [0.0]
    sound = 0.0
    for sec in song["sections"]:
        chords = sec.get("chords") or [[] for _ in sec["lines"]]
        any_note = False
        for ln, chs in zip(sec["lines"], chords):
            bounds, a = [], 0.0
            for d, r in chs:
                bounds.append((a, a + d, r)); a += d
            sig, u, s0 = [], 0.0, sound
            for d, m in ln:
                if m is not None:
                    r = next((rr for (a0, a1, rr) in bounds if a0 - 1e-9 <= u < a1 - 1e-9), None)
                    sig.append((sound - s0, d, _degree(m, song["key"]), r))
                    line_of.append(len(sigs))
                    sound += d
                u += d
            if sig:
                sigs.append(sig); lb.append(sound); any_note = True
        if any_note:
            sb.append(sound)
    nov = []
    for i, s in enumerate(sigs):
        nov.append(1.0 - max((_agree(s, t) for t in sigs[:i]), default=0.0))
    on = np.array([r[0] for r in ev]); dur = np.array([r[1] for r in ev])
    X = np.array([sum(r[2:]) for r in ev], dtype=float)
    if len(line_of) == len(X):
        X = X + HEARD * np.array([nov[k] for k in line_of])
    T = float(dur.sum()) if len(dur) else 0.0
    nbar = int(math.ceil(T / b - 1e-9)) if T > 0 else 0
    bars = np.minimum(np.arange(nbar + 1) * b, T) if nbar else np.array([0.0, 0.0])
    return on, dur, X, [("bar", bars), ("line", np.array(lb)), ("section", np.array(sb))]


def Q(song, detail=False):
    on, dur, X, scales = path(song)
    if len(X) < 3:
        return (0.0, {}) if detail else 0.0
    scales = [(n, b) for n, b in scales if len(b) >= 3]            # a scale needs two units at least
    return core(on, dur, X, scales, detail=detail)


P = Q


# ------------------------------------------------------------------ the solver (EQUATIONS.md part 4)
def journey(n, home_last=True, p=None):
    """one journey of n units: n - 1 away, rising toward the return as the mirror of memory, and one at home.
    Home at each scale is the mean of the unit that holds the journey, so the journey is written about its own mean:
    what stands above the mean is the mirror, and the home unit lies as far below as the others together lie above.
    Its size: effort is shared among the scales so that the last step of effort is worth the same everywhere, which
    gives each scale the share  a^(2/(2-p)),  a = what a path of such journeys returns for its effort (rate())."""
    p = P_WORTH if p is None else p
    if n < 2:
        return np.zeros(n)
    away = (n - 1 - np.arange(n - 1)) ** -0.5
    r = np.concatenate([away, [-away.sum()]]) if home_last else np.concatenate([[-away.sum()], away])
    z = np.clip(r, 0, None)
    return r / math.sqrt((z * z).mean()) * rate(n, p) ** (1.0 / (2.0 - p))


_RATE = {}


def rate(n, p=None):
    """what a long path of journeys of n units returns for its effort: (worth a unit) / (effort a unit)^(p/2)"""
    p = P_WORTH if p is None else p
    if (n, p) not in _RATE:
        Z = np.tile(np.concatenate([(n - 1 - np.arange(n - 1)) ** -0.5, [0.0]]), max(2, 480 // n))
        w, c = account(Z, None, p)
        _RATE[(n, p)] = (w / len(Z)) / (c / len(Z)) ** (p / 2)
    return _RATE[(n, p)]


def field_grid(beats, bars, lines, secs, top=None):
    """the same journey at every scale, each riding on the next.
    In the bar the first beat is home (the bar's ladder says so); above it the last unit is."""
    N = beats * bars * lines * secs
    T = np.tile(journey(beats, home_last=False), N // beats)
    T = T + np.repeat(np.tile(journey(bars), lines * secs), beats)
    T = T + np.repeat(np.tile(journey(lines), secs), beats * bars)
    T = T + np.repeat(journey(secs) if top is None else np.asarray(top, float), beats * bars * lines)
    T = T - T.min()
    return T / T.max()
