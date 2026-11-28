"""Song shapes test 1, the notes side (PREDICTION.md). Reads MTC-FS-INST-2.0 (MTCFeatures 1.1), picks one melody per tune
family, computes S1 to S6 and the controls on it, and writes shapes.json. It never reads or writes a family's size.
python3 -I measures.py /home/claude/dl/mtc/MTC-FS-INST-2.0_sequences-1.1.jsonl.gz"""
import sys, os, json, gzip, hashlib, math, collections
from fractions import Fraction
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K = 3

def md5i(s): return int(hashlib.md5(s.encode()).hexdigest(), 16)

def symbols(F):
    out = []
    for ci, ior in zip(F["chromaticinterval"][1:], F["IOR"][1:]):
        c = max(-12, min(12, int(ci if ci is not None else 0)))
        r = 0 if not ior or ior <= 0 else max(-2, min(2, int(round(math.log2(ior)))))
        out.append((c, r))
    return out

class Model:
    def __init__(self): self.c = [collections.Counter() for _ in range(K + 1)]; self.n = [collections.Counter() for _ in range(K + 1)]; self.alpha = set()
    def add_seq(self, s):
        for i in range(len(s)): self.add_at(s, i)
    def add_at(self, s, i):
        self.alpha.add(s[i])
        for k in range(K + 1):
            if i - k < 0: break
            ctx = tuple(s[i - k:i]); self.c[k][ctx + (s[i],)] += 1; self.n[k][ctx] += 1
    def prob(self, s, i, sym, A):
        p = 1.0 / A
        for k in range(K + 1):
            if i - k < 0: break
            ctx = tuple(s[i - k:i]); a = self.c[k][ctx + (sym,)]; b = self.n[k][ctx]
            p = (a + 2.0 * p) / (b + 2.0)
        return p

def ic_entropy(model, s, alphabet):
    A = len(alphabet); ics, ents = [], []
    for i in range(len(s)):
        ps = np.array([model.prob(s, i, a, A) for a in alphabet]); ps = ps / ps.sum()
        ents.append(float(-(ps * np.log2(ps)).sum()))
        ics.append(-math.log2(max(model.prob(s, i, s[i], A), 1e-12)))
    return np.array(ics), np.array(ents)

def stm_ic(s, A):
    m = Model(); out = []
    for i in range(len(s)):
        out.append(-math.log2(max(m.prob(s, i, s[i], A), 1e-12))); m.add_at(s, i)
    return np.array(out)

def archedness(F):
    p = np.array(F["midipitch"], float); ph = np.array(F["phrase_ix"]); vals = []
    for k in np.unique(ph):
        q = p[ph == k]
        if len(q) < 3: continue
        x = np.interp(np.linspace(0, len(q) - 1, 50), np.arange(len(q)), q)
        n = np.arange(50); c2 = float(np.sum(x * np.cos(np.pi * (n + 0.5) * 2 / 50)))   # DCT-II coefficient 2 (unnormalised)
        vals.append(-c2 / 50)
    return float(np.mean(vals)) if vals else float("nan")

def phrase_dct(F, m=5):
    p = np.array(F["midipitch"], float); ph = np.array(F["phrase_ix"]); rows = []
    for k in np.unique(ph):
        q = p[ph == k]
        if len(q) < 3: continue
        x = np.interp(np.linspace(0, len(q) - 1, 50), np.arange(len(q)), q); n = np.arange(50)
        rows.append([float(np.sum(x * np.cos(np.pi * (n + 0.5) * j / 50))) / 50 for j in range(1, m)])
    return np.mean(rows, axis=0).tolist() if rows else None

def repetition_share(F):
    iv = [c for c in F["chromaticinterval"][1:]]; g = [tuple(iv[i:i + 4]) for i in range(len(iv) - 3)]
    seen = set(); rep = 0
    for x in g:
        if x in seen: rep += 1
        seen.add(x)
    return rep / max(len(g), 1)

def late_peak(F):
    p = F["midipitch"]; b = [float(Fraction(x)) for x in F["beatinsong"]]; i = int(np.argmax(p))
    span = b[-1] - b[0]
    pos = (b[i] - b[0]) / span if span > 0 else 0.0
    return (1 if 0.5 <= pos <= 0.85 else 0), pos

def main(path):
    mel = []
    with gzip.open(path, "rt") as fh:
        for line in fh:
            d = json.loads(line)
            if d["type"] != "vocal" or d["freemeter"] or not d["tunefamily"]: continue
            if len(d["features"]["midipitch"]) < 16: continue
            mel.append(d)
    fam = collections.defaultdict(list)
    for d in mel: fam[d["tunefamily"]].append(d)
    half_of = {f: md5i(f) % 2 for f in fam}
    reps = {f: min(v, key=lambda d: md5i(d["id"])) for f, v in fam.items()}
    earliest = {f: min(v, key=lambda d: (int(d["year"]) if str(d["year"]).lstrip("-").isdigit() and int(d["year"]) > 0 else 9999, md5i(d["id"]))) for f, v in fam.items()}
    print("melodies", len(mel), "families", len(fam), "half 0", sum(1 for h in half_of.values() if h == 0), "half 1", sum(1 for h in half_of.values() if h == 1), flush=True)
    models, alph = {}, {}
    for h in (0, 1):
        m = Model()
        for d in mel:
            if half_of[d["tunefamily"]] != h: m.add_seq(symbols(d["features"]))
        models[h] = m; alph[h] = sorted(m.alpha)
    def measure(d, h):
        F = d["features"]; s = symbols(F); A = len(alph[h])
        ltm, ent = ic_entropy(models[h], s, alph[h]); stm = stm_ic(s, max(A, 1))
        pe = np.array(F["phrase_end"][1:], bool)
        s1 = float(ltm[pe].mean() - ltm[~pe].mean()) if pe.any() and (~pe).any() else float("nan")
        n = len(s); t = max(n // 3, 1); gap = ltm - stm
        s2 = float(gap[-t:].mean() - gap[:t].mean())
        s3 = float(ltm.mean())
        s4, pos = late_peak(F)
        s5 = archedness(F)
        mi, me = np.median(ltm), np.median(ent)
        s6 = float((((ltm > mi) & (ent < me)) | ((ltm < mi) & (ent > me))).mean())
        y = str(d["year"]); yr = int(y) if y.lstrip("-").isdigit() else -1
        ts = F["timesignature"][0] or "none"; md = F["mode"][0] or "none"
        return dict(id=d["id"], S1=s1, S2=s2, S3=s3, S4=s4, peak_pos=pos, S5=s5, S6=s6, ln_notes=math.log(len(F["midipitch"])),
                    metre=ts, mode=md, decade=(yr // 10 * 10 if yr > 0 else -1), repetition=repetition_share(F), dct=phrase_dct(F))
    out = {}
    for i, (f, d) in enumerate(sorted(reps.items())):
        h = half_of[f]; r = measure(d, h); r["half"] = h
        e = earliest[f]; r["earliest"] = measure(e, h) if e["id"] != d["id"] else None
        out[f] = r
        if i % 200 == 0: print(i, flush=True)
    json.dump(dict(source=os.path.basename(path), n_families=len(out), shapes=out), open(os.path.join(HERE, "shapes.json"), "w"))
    print("families measured", len(out))

if __name__ == "__main__":
    main(sys.argv[1])
