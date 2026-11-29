"""peak16, notes side only (PREDICTION.md; no outcome is read). A song as a peak of its own self-consistency.
I1 self-cloze on intervals (pitch edits), I2 the same on joint (interval, rhythm) symbols (adjacent IOI swaps), I3 form peak
(8-note blocks, LZ76 predictive information, block swaps). Hooktheory = real; engine = run 16 builds; Lakh beside.
Input /home/claude/dl/run16/notes16.json. Output result.json next to this file (+ per-song values in /home/claude/dl/run16/peak16_songs.json).
Usage: python3 peak.py [limit_per_group]   (one process, one core)"""
import os, sys, json, math, random, hashlib, collections, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = "/home/claude/dl/run16/notes16.json"
LAKH_N = 3000          # seeded random subset of Lakh (time; the replication only)
md5i = lambda s: int(hashlib.md5(s.encode()).hexdigest(), 16)

# ---------- symbols ----------
def melody(notes, cap):
    ns = sorted(tuple(n) for n in notes if n[1] > 0)[:cap]
    o = np.array([n[0] for n in ns], float); d = np.array([n[1] for n in ns], float); p = np.array([n[2] for n in ns], int)
    ioi = np.append(np.diff(o), d[-1]) if len(ns) else np.array([])
    ioi = np.where(ioi <= 0, 1e-3, ioi)          # simultaneous onsets (none found in Hooktheory) -> the shortest bin
    return p, ioi

def isym(p): return np.clip(np.diff(p), -12, 12).astype(int).tolist()
def rsym(ioi, med): return np.clip(np.round(2 * np.log2(ioi / med)), -6, 6).astype(int).tolist()
def joint(p, ioi, med):
    iv = [0] + isym(p); r = rsym(ioi, med)          # note 1 has no interval: symbol 0
    return [(a + 12) * 13 + (b + 6) for a, b in zip(iv, r)]

# ---------- I1 / I2 objective: self-cloze PMI, leave-one-out ----------
def cloze(s, V):
    L = len(s); pad = [None] + list(s) + [None]
    T = collections.Counter(); C = collections.Counter(); B = collections.Counter(); Bc = collections.Counter(); U = collections.Counter(s)
    for k in range(L):
        a, x, b = pad[k], pad[k + 1], pad[k + 2]
        T[(a, x, b)] += 1; C[(a, b)] += 1; B[(a, x)] += 1; Bc[a] += 1
    tot = 0.0
    for k in range(L):
        a, x, b = pad[k], pad[k + 1], pad[k + 2]
        pu = (U[x] - 1 + 0.5) / (L - 1 + 0.5 * V)
        pl = (B[(a, x)] - 1 + pu) / (Bc[a] - 1 + 1)
        pc = (T[(a, x, b)] - 1 + pl) / (C[(a, b)] - 1 + 1)
        tot += math.log2(pc) - math.log2(pu)
    return tot / L

def pct(f0, fs):
    if not fs: return float("nan")
    fs = np.asarray(fs); return float(((fs < f0 - 1e-12).sum() + 0.5 * (np.abs(fs - f0) <= 1e-12).sum()) / len(fs))

def i1(p):
    s = isym(p); f0 = cloze(s, 25); fs = []
    for j in range(len(p)):
        for dd in (-2, -1, 1, 2):
            q = p.copy(); q[j] += dd; s2 = isym(q)
            if s2 != s: fs.append(cloze(s2, 25))      # an edit is a neighbour only if it changes a symbol (clip at +-12)
    return pct(f0, fs), f0

def i2(p, ioi):
    med = float(np.median(ioi)); s = joint(p, ioi, med); f0 = cloze(s, 325); fs = []
    for j in range(len(ioi) - 1):
        if ioi[j] == ioi[j + 1]: continue
        q = ioi.copy(); q[j], q[j + 1] = ioi[j + 1], ioi[j]; s2 = joint(p, q, med)   # median of the original kept
        if s2 != s: fs.append(cloze(s2, 325))
    return pct(f0, fs), f0

def joint_rep4(p, ioi):
    """share of the joint (interval, rhythm) 4-grams of the same notes whose exact 4-gram began at an earlier position."""
    s = joint(p, ioi, float(np.median(ioi))); seen = set(); hit = n = 0
    for t in range(len(s) - 3):
        g = tuple(s[t:t + 4]); n += 1; hit += g in seen; seen.add(g)
    return hit / n if n else float("nan")

# ---------- I3: form peak of predictive information ----------
def lz_cost(y, x=()):
    """LZ76 phrase count of y, references allowed into the prefix x and the parsed part of y."""
    z = tuple(x) + tuple(y); i = len(x); c = 0; n = len(z)
    while i < n:
        l = 1
        while i + l <= n:
            pat = z[i:i + l]; hay = z[:i + l - 1]; found = False
            for j in range(len(hay) - l + 1):
                if hay[j:j + l] == pat: found = True; break
            if found: l += 1
            else: break
        c += 1; i += l
    return c

def form_f(blocks):
    tot = 0
    for t in range(1, len(blocks)):
        past = [v for b in blocks[:t] for v in b]; fut = [v for b in blocks[t:] for v in b]
        tot += lz_cost(fut) - lz_cost(fut, past)
    return tot

def i3(notes):
    p, _ = melody(notes, 80); nb = len(p) // 8
    if nb < 4: return float("nan"), float("nan"), nb
    nb = min(nb, 10)
    # each block = a start marker + its 7 within-block intervals, so a swap moves content without inventing junction intervals
    blocks = [tuple(["S"] + isym(p[8 * b: 8 * b + 8])) for b in range(nb)]
    f0 = form_f(blocks); fs = []
    for a in range(nb):
        for b in range(a + 1, nb):
            if blocks[a] == blocks[b]: continue
            q = blocks[:]; q[a], q[b] = q[b], q[a]; fs.append(form_f(q))
    return pct(f0, fs), f0, nb

# ---------- per song ----------
def song(key, notes):
    p, ioi = melody(notes, 60)
    if len(p) < 24: return None
    r = dict(n=len(p))
    r["i1"], r["f1"] = i1(p)
    rng = random.Random(md5i(key) % (2 ** 32)); sh = []
    for _ in range(2):
        q = p.copy(); rng.shuffle(q); sh.append(i1(q)[0])
    r["i1_shuf"] = float(np.nanmean(sh))
    r["i2"], r["f2"] = i2(p, ioi)
    r["jrep4"] = joint_rep4(p, ioi)
    r["i3"], r["f3"], r["blocks"] = i3(notes)
    return r

def med(xs):
    xs = [x for x in xs if x is not None and np.isfinite(x)]; return float(np.median(xs)) if xs else float("nan")

def residuals(rows):
    """OLS of I1 percentile on joint_rep4 and note count, pooled over the given rows; returns residuals."""
    ok = [r for r in rows if np.isfinite(r["i1"]) and np.isfinite(r["jrep4"])]
    X = np.array([[1.0, r["jrep4"], r["n"]] for r in ok]); y = np.array([r["i1"] for r in ok])
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    for r, e in zip(ok, y - X @ b): r["_res"] = float(e)
    return b.tolist()

if __name__ == "__main__":
    t0 = time.time(); lim = int(sys.argv[1]) if len(sys.argv) > 1 else None
    D = json.load(open(NOTES))
    work = {"H": [("H:" + k, v["notes"]) for k, v in sorted(D["hook"].items())],
            "E": [(f"E:{s}:{i}", b) for s, e in sorted(D["engine"].items()) for i, b in enumerate(e["builds"])]}
    lk = sorted(D["lakh"]); random.Random(16).shuffle(lk)
    work["L"] = [("L:" + k, D["lakh"][k]["notes"]) for k in lk[:LAKH_N]]
    del D
    out = {}
    for g in ("E", "H", "L"):
        items = work[g][:lim] if lim else work[g]
        for i, (k, notes) in enumerate(items):
            r = song(k, notes)
            if r: out[k] = r
            if i % 1000 == 0: print(g, i, len(items), "%.0fs" % (time.time() - t0), flush=True)
    G = {g: [r for k, r in out.items() if k.startswith(g + ":")] for g in "HEL"}
    res = {"n_songs": {g: len(v) for g, v in G.items()}, "lakh_subset": f"seeded random {LAKH_N} of Lakh (random.Random(16))", "seconds": None}
    for g, v in G.items():
        res[g] = {m: med([r[m] for r in v]) for m in ("i1", "i1_shuf", "i2", "i3", "f1", "f2", "f3", "jrep4", "n", "blocks")}
        res[g]["n_i3"] = int(sum(np.isfinite(r["i3"]) for r in v)); res[g]["mean_i1"] = float(np.nanmean([r["i1"] for r in v]))
    pts = lambda a, b: 100 * (a - b)
    # P1
    p1 = pts(res["H"]["i1"], res["E"]["i1"]); res["P1"] = dict(predicted="8 +- 3 points (killed outside 5 to 11)", came_out=p1, verdict="pass" if 5 <= p1 <= 11 else "killed")
    # P2: pooled residual (real Hooktheory + engine); Lakh + engine beside
    b = residuals(G["H"] + G["E"]); p2 = pts(med([r.get("_res") for r in G["H"]]), med([r.get("_res") for r in G["E"]]))
    res["P2"] = dict(predicted="at least +3 points", came_out=p2, verdict="pass" if p2 >= 3 else "killed", ols=dict(intercept=b[0], jrep4=b[1], n_notes=b[2]))
    for r in G["E"]: r.pop("_res", None)
    bl = residuals(G["L"] + G["E"]); res["P2_lakh"] = dict(came_out=pts(med([r.get("_res") for r in G["L"]]), med([r.get("_res") for r in G["E"]])), ols=bl)
    rho = lambda a, c: float(np.corrcoef(np.argsort(np.argsort(a)), np.argsort(np.argsort(c)))[0, 1])
    v = [r for r in G["H"] + G["E"] if np.isfinite(r["i1"]) and np.isfinite(r["jrep4"])]
    res["rho_i1_jrep4_pooled_HE"] = rho([r["i1"] for r in v], [r["jrep4"] for r in v])
    # P3
    p3 = pts(res["H"]["i3"], res["E"]["i3"]); res["P3"] = dict(predicted="at least 8 points", came_out=p3, verdict="pass" if p3 >= 8 else "killed")
    res["I2_reading"] = dict(predicted="4 +- 2 points (reading)", came_out=pts(res["H"]["i2"], res["E"]["i2"]))
    res["lakh_beside"] = dict(i1=pts(res["L"]["i1"], res["E"]["i1"]), i2=pts(res["L"]["i2"], res["E"]["i2"]), i3=pts(res["L"]["i3"], res["E"]["i3"]))
    res["shuffle_control_i1"] = {g: dict(real=res[g]["i1"], shuffled=res[g]["i1_shuf"], diff_points=pts(res[g]["i1"], res[g]["i1_shuf"])) for g in "HEL"}
    res["per_engine_song"] = {s: {m: med([r[m] for k, r in out.items() if k.startswith(f"E:{s}:")]) for m in ("i1", "i2", "i3")} for s in sorted({k.split(":")[1] for k in out if k.startswith("E:")})}
    res["seconds"] = time.time() - t0
    json.dump(res, open(os.path.join(HERE, "result.json") if not lim else "/home/claude/dl/run16/peak16_test.json", "w"), indent=1)
    if not lim: json.dump(out, open("/home/claude/dl/run16/peak16_songs.json", "w"))
    print(json.dumps({k: res[k] for k in ("n_songs", "P1", "P2", "P3", "I2_reading", "lakh_beside", "shuffle_control_i1", "seconds")}, indent=1))
