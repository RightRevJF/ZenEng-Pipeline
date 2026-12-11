"""lp.py: PR05 in the forward form (PREDICTION.md). LP(b) in bits a beat, voice and chords. A study tool."""
import sys, os, json, gzip, math, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "studies", "framework", "order_harmony")); import oh_measures as O


def ratio_class(a, b):
    if not a or not b: return 0
    r = b / a
    return 1 if r < 0.5 else 2 if r == 0.5 else 3 if r < 1 else 4 if r == 1 else 5 if r < 2 else 6 if r == 2 else 7


def streams(R):
    ns = R.notes; v = []
    for i, n in enumerate(ns):
        iv = 0 if i == 0 else max(-12, min(12, n["midi"] - ns[i - 1]["midi"])); g1 = n["on"] - ns[i - 1]["on"] if i else 0; g0 = ns[i - 1]["on"] - ns[i - 2]["on"] if i > 1 else 0
        v.append((n["on"], (iv, ratio_class(g0, g1), n["on"] % R.beat(n["on"]))))
    c = []
    for s, e, sym in R.chords:
        try: root = O.pc_of(sym)
        except Exception: continue
        c.append((s, ((root - R.barkey[R.bar_of(s)][0]) % 12, bool(re.match(r"^[A-G][#b]?m(?!aj)", sym)))))
    return v, c


def code(ev, lo, hi, cutoff, T, H):
    """Bits for events lo..hi-1 of ev (list of (time, sym)), predicted from events before `cutoff` (time), counts decayed to time T with half-life H ticks."""
    cnt = [collections.defaultdict(lambda: collections.defaultdict(float)) for _ in range(3)]; alpha = set()
    for i, (t, s) in enumerate(ev):
        if t >= cutoff: break
        w = 0.5 ** ((T - t) / H); alpha.add(s)
        for k in range(3):
            if i - k < 0: break
            cnt[k][tuple(x[1] for x in ev[i - k:i])][s] += w
    bits = 0.0
    for i in range(lo, hi):
        s = ev[i][1]; p = 1.0 / (len(alpha) + 1)
        for k in range(3):
            if i - k < 0: break
            c = cnt[k].get(tuple(x[1] for x in ev[i - k:i]))
            if not c: continue
            tot = sum(c.values()); typ = len(c)
            if tot <= 0: continue
            lam = tot / (tot + typ); p = lam * (c.get(s, 0.0) / tot) + (1 - lam) * p
        bits += -math.log2(max(p, 1e-12))
    return bits


def lp(rec, key=None, turns=None, Hbars=10):
    """-> {bar index: (LP voice, LP chords)} in bits a beat, for sung bars that have a later sung bar."""
    R = O.Rec(rec, key, turns); v, c = streams(R); out = {}
    sung = sorted({R.bar_of(t) for t, _ in v}); nxt = {a: b for a, b in zip(sung, sung[1:])}
    for b in sung:
        if b not in nxt: continue
        s, e, met, _ = R.bars[b]; ns_, ne_ = R.bars[nxt[b]][0], R.bars[nxt[b]][1]; beats = (ne_ - ns_) / (18 if met in ("6/8", "9/8", "12/8") else 12); H = Hbars * (e - s); r = []
        for ev in (v, c):
            lo = next((i for i, x in enumerate(ev) if x[0] >= ns_), len(ev)); hi = next((i for i, x in enumerate(ev) if x[0] >= ne_), len(ev))
            r.append((code(ev, lo, hi, s, ns_, H) - code(ev, lo, hi, e, ns_, H)) / beats if hi > lo else 0.0)
        out[b] = tuple(r)
    return out


def load(path): return json.load(gzip.open(path)) if path.endswith(".gz") else json.load(open(path))
