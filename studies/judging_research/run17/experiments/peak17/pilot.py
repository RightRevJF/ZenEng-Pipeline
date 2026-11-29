"""Run 17 Inventor pilot, notes only (no outcome read). 300 real Hooktheory 4/4 clips vs 300 engine sections.
E1 leaky-ear cloze (causal, half-life h seconds) on intervals; pitch edits and rhythm edits.
E2 predictive information rate (Abdallah-Plumbley, order-1 plug-in) on intervals; pitch edits.
E3 transmission attractor: bits of each note that its own context restores against its +-1,+-2 substitutes; pitch edits.
I1 = peak16 self-cloze (reference)."""
import json, gzip, glob, random, math, collections, sys, time
import numpy as np
sys.path.insert(0, "/home/claude/zeneng-pipeline/studies/judging_research/run16/experiments/peak16")
import peak as P16
N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
CAP, MINN = 60, 24
t0 = time.time()

# ---------- melodies: (pitch int array, onset seconds array) ----------
def real():
    D = json.load(gzip.open("/home/claude/dl/hooktheory/Hooktheory.json.gz"))
    keys = sorted(D); random.Random(17).shuffle(keys); out = []
    for k in keys:
        a = D[k]["annotations"]; m = a.get("meters") or []
        if len(m) != 1 or m[0].get("beats_per_bar") != 4 or m[0].get("beat_unit") != 4: continue
        ns = sorted([(float(n["onset"]), 12 * (n.get("octave", 0) + 5) + n["pitch_class"]) for n in (a.get("melody") or [])
                     if n.get("pitch_class") is not None and n["offset"] > n["onset"]])
        if len(ns) < MINN: continue
        try: bs = float(np.median(np.diff(D[k]["alignment"]["refined"]["times"])))
        except Exception: continue
        if not (0.2 < bs < 2.0): continue
        ns = ns[:CAP]; out.append(("H:" + k, np.array([p for _, p in ns]), np.array([o for o, _ in ns]) * bs))
        if len(out) >= N: break
    return out

def engine():
    secs = []
    for f in sorted(glob.glob("/home/claude/dl/run17/d_*.json")):
        try: d = json.load(open(f))
        except Exception: continue
        B = d["BEAT"]; bsec = 60.0 / d["bpm"]; s = f.split("_")[-1][:-5]
        for i, b in enumerate(d["builds"][:60]):
            by = collections.defaultdict(list)
            for on, p, dur, sec, line, st in b:
                if dur: by[sec].append((on, int(p)))
            for sec, ns in by.items():
                ns = sorted(ns)
                if len(ns) >= MINN:
                    ns = ns[:CAP]; secs.append((f"E:{s}:{i}:{sec}", np.array([p for _, p in ns]), np.array([o for o, _ in ns]) / B * bsec))
    random.Random(17).shuffle(secs); return secs[:N]

# ---------- objectives ----------
def isym(p): return np.clip(np.diff(p), -12, 12)

def e1(s, ts, h):
    """causal leaky cloze PMI. s symbols (n), ts arrival times (n)."""
    n = len(s); dt = ts[:, None] - ts[None, :]
    W = np.where(np.tri(n, k=-1, dtype=bool), 1.0 if h is None else np.exp2(-np.maximum(dt, 0) / h), 0.0)
    Ex = (s[:, None] == s[None, :])
    pu = ((W * Ex).sum(1) + 0.5) / (W.sum(1) + 12.5)
    sp = np.concatenate([[999], s[:-1]]); Ea = (sp[:, None] == sp[None, :]); Ea[:, 0] = False
    WA = W * Ea; pb = ((WA * Ex).sum(1) + pu) / (WA.sum(1) + 1)
    return float(np.mean(np.log2(pb[1:]) - np.log2(pu[1:])))

def H_cond(pairs):
    c = collections.Counter(pairs); a = collections.Counter(x for x, _ in pairs); n = len(pairs)
    return -sum(v / n * math.log2(v / a[x]) for (x, _), v in c.items())

def e2(s):
    s = s.tolist(); n = len(s)
    if n < 4: return float("nan")
    lag = [(s[t], s[t + 1]) for t in range(n - 2)]; skip = [(s[t], s[t + 2]) for t in range(n - 2)]
    return H_cond(skip) - H_cond(lag)

DEL = np.array([0, -1, 1, -2, 2])
def e3(p):
    L = len(p); a = np.concatenate([[-999], p[:-1]]); b = np.concatenate([p[1:], [-999]])
    off = ~np.eye(L, dtype=bool)
    X = p[None, :] + DEL[:, None]                                  # 5 x L candidates
    hit = (p[None, None, :] == X[:, :, None]) & off[None]          # 5 x L x L : note j has candidate pitch, j != k
    U = hit.sum(2); pu = (U + 0.5) / (L - 1 + 12.5)
    mA = (a[:, None] == a[None, :]) & off; mC = mA & (b[:, None] == b[None, :])
    pl = ((hit & mA[None]).sum(2) + pu) / (mA.sum(1)[None] + 1)
    pc = ((hit & mC[None]).sum(2) + pl) / (mC.sum(1)[None] + 1)
    best_sub = pc[1:].max(0); c = np.where(pc[0] > best_sub + 1e-12, 1.0, np.where(np.abs(pc[0] - best_sub) <= 1e-12, 0.5, 0.0))
    return float(np.mean(-np.log2(pu[0]) * c))

pct = P16.pct
def song(p, ts):
    s = isym(p); ta = ts[1:]; r = {}
    pe = [q for j in range(len(p)) for d in (-2, -1, 1, 2) for q in [p.copy()] if not q.__setitem__(j, q[j] + d) and not np.array_equal(isym(q), s)]
    for name, h in (("e1", 3.0), ("e1inf", None)):
        f0 = e1(s, ta, h); r[name] = pct(f0, [e1(isym(q), ta, h) for q in pe])
    ioi = np.diff(ts); fr = []; f0 = e1(s, ta, 3.0)
    for j in range(len(ioi)):
        for m in (2.0, 0.5):
            io = ioi.copy(); io[j] *= m; t2 = np.concatenate([[ts[0]], ts[0] + np.cumsum(io)]); fr.append(e1(s, t2[1:], 3.0))
    r["e1_rhy"] = pct(f0, fr)
    r["e2"] = pct(e2(s), [e2(isym(q)) for q in pe])
    r["e3"] = pct(e3(p), [e3(q) for q in pe]); r["f3"] = e3(p)
    r["i1"] = P16.i1(p)[0]
    q = p.copy(); random.Random(len(p) * 7 + int(p[0])).shuffle(q)
    sq = isym(q); qe = []
    for j in range(len(q)):
        for d in (-2, -1, 1, 2):
            z = q.copy(); z[j] += d
            if not np.array_equal(isym(z), sq): qe.append(z)
    r["e1_shuf"] = pct(e1(sq, ta, 3.0), [e1(isym(z), ta, 3.0) for z in qe])
    r["ioi_med"] = float(np.median(ioi)); r["n"] = len(p)
    return r

if __name__ == "__main__":
    G = {"H": real(), "E": engine()}
    print({g: len(v) for g, v in G.items()}, "%.0fs" % (time.time() - t0), flush=True)
    out = {}
    for g, items in G.items():
        out[g] = [song(p, ts) for _, p, ts in items]
        print(g, "%.0fs" % (time.time() - t0), flush=True)
    keys = ["i1", "e1", "e1inf", "e1_rhy", "e1_shuf", "e2", "e3", "f3", "ioi_med", "n"]
    res = {g: {k: float(np.nanmedian([r[k] for r in v])) for k in keys} for g, v in out.items()}
    res["gap_points"] = {k: 100 * (res["H"][k] - res["E"][k]) for k in keys[:8]}
    res["gap_mean_points"] = {k: 100 * (np.nanmean([r[k] for r in out["H"]]) - np.nanmean([r[k] for r in out["E"]])) for k in keys[:8]}
    allr = out["H"] + out["E"]
    rk = lambda x: np.argsort(np.argsort(np.nan_to_num(x)))
    res["rho_with_i1"] = {k: float(np.corrcoef(rk([r["i1"] for r in allr]), rk([r[k] for r in allr]))[0, 1]) for k in ("e1", "e2", "e3")}
    # engine songs in the sample
    G_E = G["E"]; res["engine_songs"] = dict(collections.Counter(k.split(":")[1] for k, _, _ in G_E))
    res["engine_by_song_e1"] = {s: float(np.median([r["e1"] for (k, _, _), r in zip(G_E, out["E"]) if k.split(":")[1] == s])) for s in res["engine_songs"]}
    res["engine_by_song_e3"] = {s: float(np.median([r["e3"] for (k, _, _), r in zip(G_E, out["E"]) if k.split(":")[1] == s])) for s in res["engine_songs"]}
    res["seconds"] = time.time() - t0
    json.dump(res, open(sys.argv[2] if len(sys.argv) > 2 else "/tmp/claude-0/-home-claude-zeneng-pipeline/b767866a-3503-598e-b6d3-7c3e0253dddd/scratchpad/inv17/pilot.json", "w"), indent=1)
    print(json.dumps(res, indent=1))
