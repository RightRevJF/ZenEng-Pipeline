"""peak_o3, notes side (PREDICTION.md): Delta = p(real) - mean p(10 form-matched surrogates) for every song (Hooktheory, Lakh) and engine
build; no outcome. -> /home/claude/dl/run15/peak15.json. Usage: python3 peak.py [limit]"""
import os, sys, json, math, hashlib, random, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common15 as C
NS = json.load(open("/home/claude/dl/run15/notes15.json")); NR = 13; V = 25 * NR; NSUR = 10
md5i = lambda s: int(hashlib.md5(s.encode()).hexdigest(), 16)

def melody(notes):
    """first 60 notes -> (pitches, log2 durations) rebuilt from clipped symbols, so real and surrogate melodies are alike."""
    w = sorted([tuple(n) for n in notes if n[1] > 0], key=lambda x: (x[0], x[2]))[:60]
    if len(w) < 12: return None
    iv = np.clip(np.diff([p for _, _, p in w]), -12, 12); ld = np.log2([d for _, d, _ in w]); rt = np.clip(np.round(2 * np.diff(ld)) / 2, -3, 3)
    return np.concatenate([[0], np.cumsum(iv)]).astype(int), np.concatenate([[0.0], np.cumsum(rt)])

def symbols(p, ld):
    iv = np.clip(np.diff(p), -12, 12); rt = np.clip(np.round(2 * np.diff(ld)) / 2, -3, 3)
    return ((iv + 12) * NR + (rt * 2 + 6)).astype(int).tolist()

class WB:
    """order-2 Witten-Bell with backoff to order 1 and to add-one order 0."""
    def __init__(self, seqs):
        self.c0 = collections.Counter(); self.c1 = collections.defaultdict(collections.Counter); self.c2 = collections.defaultdict(collections.Counter)
        for s in seqs:
            for k, x in enumerate(s):
                self.c0[x] += 1
                if k >= 1: self.c1[s[k - 1]][x] += 1
                if k >= 2: self.c2[(s[k - 2], s[k - 1])][x] += 1
        self.N0 = sum(self.c0.values()); self.cache = {}
        self.t1 = {h: (sum(c.values()), len(c)) for h, c in self.c1.items()}; self.t2 = {h: (sum(c.values()), len(c)) for h, c in self.c2.items()}
    def p0(self, x): return (self.c0.get(x, 0) + 1) / (self.N0 + V)
    def p1(self, a, x):
        n, t = self.t1.get(a, (0, 0)); lo = self.p0(x)
        return lo if n == 0 else (self.c1[a].get(x, 0) + t * lo) / (n + t)
    def lp(self, a, b, x):
        key = (a, b, x); v = self.cache.get(key)
        if v is None:
            if a is None and b is None: q = self.p0(x)
            elif a is None: q = self.p1(b, x)
            else:
                n, t = self.t2.get((a, b), (0, 0)); lo = self.p1(b, x); q = lo if n == 0 else (self.c2[(a, b)].get(x, 0) + t * lo) / (n + t)
            v = math.log2(q)
            if len(self.cache) > 1500000: self.cache.clear()   # memory only (run 1 was killed for memory); results unchanged
            self.cache[key] = v
        return v

def score_all(M, s):
    return [M.lp(s[k - 2] if k >= 2 else None, s[k - 1] if k >= 1 else None, s[k]) for k in range(len(s))]

def percentile(M, p, ld):
    """share of one-note pitch edits (+-1, +-2) and adjacent duration swaps scoring strictly worse than the original (ties half)."""
    s = symbols(p, ld); L = len(s); lp = score_all(M, s); tot = sum(lp); worse = ties = n = 0
    def delta(s2, changed):
        aff = sorted({k for c in changed for k in (c, c + 1, c + 2) if 0 <= k < L})
        return sum(M.lp(s2[k - 2] if k >= 2 else None, s2[k - 1] if k >= 1 else None, s2[k]) - lp[k] for k in aff)
    for j in range(len(p)):
        for d in (-2, -1, 1, 2):
            q = p.copy(); q[j] += d; s2 = s[:]; ch = []
            for k in (j - 1, j):   # step k joins notes k and k+1
                if 0 <= k < L:
                    iv = int(np.clip(q[k + 1] - q[k], -12, 12)); r = s[k] % NR; s2[k] = (iv + 12) * NR + r; ch.append(k)
            if s2 == s: continue
            dl = delta(s2, ch); n += 1; worse += dl < -1e-12; ties += abs(dl) <= 1e-12
    for j in range(len(p) - 1):
        if abs(ld[j] - ld[j + 1]) < 1e-9: continue
        l2 = ld.copy(); l2[j], l2[j + 1] = ld[j + 1], ld[j]; s2 = s[:]; ch = []
        for k in (j - 1, j, j + 1):
            if 0 <= k < L:
                rt = float(np.clip(np.round(2 * (l2[k + 1] - l2[k])) / 2, -3, 3)); s2[k] = (s[k] // NR) * NR + int(rt * 2 + 6); ch.append(k)
        if s2 == s: continue
        dl = delta(s2, ch); n += 1; worse += dl < -1e-12; ties += abs(dl) <= 1e-12
    return (worse + 0.5 * ties) / n if n else np.nan, tot / L

def surrogates(p, ld, seed):
    s = symbols(p, ld); L = len(s); src = [None] * L; i = 0
    while i < L:
        best, bj = 0, None
        for j in range(i):
            m = 0
            while i + m < L and j + m < i and s[j + m] == s[i + m]: m += 1
            if m > best: best, bj = m, j
        if best >= 2:
            for t in range(best): src[i + t] = bj + t
            i += best
        else: i += 1
    free = [k for k in range(L) if src[k] is None]; iv = [x // NR - 12 for x in s]; rt = [(x % NR - 6) / 2 for x in s]; rng = random.Random(seed); out = []
    for _ in range(NSUR):
        a = iv[:]; b = rt[:]; fi = [iv[k] for k in free]; fr = [rt[k] for k in free]; rng.shuffle(fi); rng.shuffle(fr)
        for k, v1, v2 in zip(free, fi, fr): a[k] = v1; b[k] = v2
        for k in range(L):
            if src[k] is not None: a[k] = a[src[k]]; b[k] = b[src[k]]
        out.append((np.concatenate([[0], np.cumsum(a)]).astype(int), np.concatenate([[0.0], np.cumsum(b)])))
    return out, len(free) / L

MODELS = {}
def job(item):
    key, mk, notes = item; M = MODELS[mk]; mel = melody(notes)
    if mel is None: return key, None
    p, ld = mel; pr, f = percentile(M, p, ld); sur, fs = surrogates(p, ld, md5i(key) % (2 ** 32))
    ps = [percentile(M, q, l)[0] for q, l in sur]
    s = symbols(p, ld); rp = p[::-1].copy(); rl = ld[::-1].copy(); fr = float(np.mean(score_all(M, symbols(rp, rl))))
    return key, dict(p=pr, p_sur=float(np.nanmean(ps)), delta=pr - float(np.nanmean(ps)), f=f, f_retro=fr, arrow=float(f > fr), free_share=fs, n=len(p))

if __name__ == "__main__":
    from multiprocessing import Pool
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    R = C.tables(); items = collections.defaultdict(list); seqs = collections.defaultdict(list)
    for r in R:
        v = NS["hook"].get(r["vid"]) if r["src"] == "H" else NS["lakh"].get(r["key"])
        if not v: continue
        mel = melody(v["notes"]); key = (r["src"] + ":" + (r["vid"] if r["src"] == "H" else r["key"]))
        items[(r["src"], r["fold"])].append((key, v["notes"]))
        if mel: seqs[(r["src"], r["fold"])].append(symbols(*mel))
    for (src, fold) in list(items):
        MODELS[f"{src}{fold}"] = WB([s for (s2, f2), ss in seqs.items() if s2 == src and f2 != fold for s in ss])
    MODELS["Hall"] = WB([s for (s2, f2), ss in seqs.items() if s2 == "H" for s in ss])
    work = [(k, f"{src}{fold}", n) for (src, fold), its in items.items() for k, n in its]
    for sng, e in NS["engine"].items():
        for bi, b in enumerate(e["builds"]): work.append((f"E:{sng}:{bi}", "Hall", b))
    if limit: random.Random(15).shuffle(work); work = work[:limit]
    out = {}
    with Pool(2) as P:
        for i, (k, v) in enumerate(P.imap_unordered(job, work, chunksize=25)):
            if v: out[k] = v
            if i % 2000 == 0: print(i, len(work), flush=True)
    json.dump(out, open("/home/claude/dl/run15/peak15.json" if not limit else "/home/claude/dl/run15/peak15_test.json", "w"))
    for g in ("H", "L", "E"):
        d = [v["delta"] for k, v in out.items() if k.startswith(g + ":") and np.isfinite(v["delta"])]; a = [v["arrow"] for k, v in out.items() if k.startswith(g + ":")]
        print(g, len(d), "median delta %.3f" % np.median(d) if d else None, "mean p %.3f" % np.mean([v["p"] for k, v in out.items() if k.startswith(g + ":")]) if d else None, "arrow %.3f" % np.mean(a) if a else None)
