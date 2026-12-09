"""J2's whole-song measures (PREDICTION.md, b4ffdf8e). Notes only; no outcome. A melody = list of (onset beats, duration beats, MIDI pitch);
bpb = beats a bar. Key-free and label-free, so the same code reads a Lakh skyline and one of our voices."""
import math, statistics, sys
import numpy as np
sys.path[:0] = ["/home/claude/lv8/lib/carol", "/home/claude/lv8/lib/pop"]


def _bars(notes, bpb):
    notes = sorted([n for n in notes if n[1] > 0], key=lambda x: (x[0], x[2]))
    if not notes: return [], 0.0
    b0 = math.floor(notes[0][0] / bpb) * bpb
    out = {}
    for o, d, p in notes:
        out.setdefault(int((o - b0) // bpb), []).append((o - b0, d, p))
    return out, b0


def same_bar(notes, bpb):
    """share of non-empty bars equal to an earlier bar up to transposition (onsets in the bar to 1/12 beat, pitch minus the bar's first)."""
    bars, _ = _bars(notes, bpb)
    if len(bars) < 4: return np.nan
    seen = set(); rep = 0; n = 0
    for k in sorted(bars):
        ns = bars[k]; p0 = ns[0][2]
        key = tuple((int(round((o - k * bpb) * 12)), p - p0) for o, d, p in ns)
        n += 1; rep += key in seen; seen.add(key)
    return rep / n


def windows(notes, bpb, nb=8, min_notes=12):
    notes = sorted([n for n in notes if n[1] > 0], key=lambda x: (x[0], x[2]))
    if not notes: return []
    b0 = math.floor(notes[0][0] / bpb) * bpb; span = nb * bpb; end = notes[-1][0]; out = []
    w0 = b0
    while w0 <= end:
        w = [(o - w0, d, p) for o, d, p in notes if w0 <= o < w0 + span]
        if len(w) >= min_notes: out.append(w)
        w0 += span
    return out


def _dcls(d):
    return 0 if d < 0.5 else (1 if d < 1 else (2 if d <= 2 else 3))


def _tokens(w):
    return [(max(-12, min(12, w[i + 1][2] - w[i][2])), _dcls(w[i + 1][1])) for i in range(len(w) - 1)]


def _lev(a, b):
    if len(a) < len(b): a, b = b, a
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def ret(ws):
    """share of windows after the first with an earlier window of similarity >= 0.75."""
    if len(ws) < 2: return np.nan
    T = [_tokens(w) for w in ws]; hit = 0
    for i in range(1, len(T)):
        ok = False
        for j in range(i):
            L = max(len(T[i]), len(T[j]), 1)
            if 1 - _lev(T[i], T[j]) / L >= 0.75: ok = True; break
        hit += ok
    return hit / (len(T) - 1)


def contrast_reg(ws):
    if len(ws) < 2: return np.nan
    return float(np.std([statistics.median([p for _, _, p in w]) for w in ws]))


def contrast_den(ws, bpb, nb=8):
    if len(ws) < 2: return np.nan
    return float(np.std([math.log(len(w) / (nb * bpb)) for w in ws]))


_M = None
def _meas():
    global _M
    if _M is None:
        import json, os
        from measures import beta_pitch, s_spectral, m_horizon
        cal = json.load(open("/home/claude/lv8/lib/pop/pop_calibration.json"))["cal"]
        _M = (beta_pitch, s_spectral, m_horizon, cal)
    return _M


def comp_terms(ws, bpb):
    """the composite's key-free terms on window pairs: (spectral native-like, spectral whole, memory native-like, memory whole)."""
    if len(ws) < 2: return (np.nan,) * 4
    beta_pitch, s_spectral, m_horizon, C = _meas(); sp = []; mh = []
    for a, b in zip(ws, ws[1:]):
        off = 8 * bpb  # the second window placed right after the first (windows are re-zeroed)
        tune = list(a) + [(o + off, d, p) for o, d, p in b]
        try:
            be = beta_pitch(tune); sp.append(float(s_spectral(be, C["beta"]["p25"], C["beta"]["p75"])) if be is not None else 0.0)
        except Exception: sp.append(np.nan)
        try: mh.append(float(m_horizon(b, a)[0]))
        except Exception: mh.append(np.nan)
    return sp[0], float(np.nanmean(sp)), mh[0], float(np.nanmean(mh))


def all_measures(notes, bpb):
    ws = windows(notes, bpb)
    s0, sw, m0, mw = comp_terms(ws, bpb)
    return dict(SAME_BAR=same_bar(notes, bpb), RETURN=ret(ws), CONTRAST_REG=contrast_reg(ws), CONTRAST_DEN=contrast_den(ws, bpb),
                SPECTRAL_native=s0, SPECTRAL_whole=sw, MEMORY_native=m0, MEMORY_whole=mw, n_windows=len(ws), n_notes=len(notes))
