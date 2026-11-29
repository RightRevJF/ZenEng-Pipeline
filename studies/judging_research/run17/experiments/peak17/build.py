"""peak17 notes side (PREDICTION.md; no outcome read): O1 (o1.py) per song for the within-artist test, and real clips against engine
sections for the notes-side checks.
  hook   : every 4/4 within-artist clip of run 04's rows (features14.from_hooktheory), notes sorted by onset, first 60, >= 24 notes
           -> O1 and A; song value (in common17) = mean over the song's scored clips. Also joint_rep3 on the same 60 notes is NOT
           recomputed here: the test holds the grammar's joint_rep3 (8-bar window song mean), as frozen.
  lakh   : per Lakh song (run 12 notes side), the first of its listed files whose skyline loads (lakh14.skyline); consecutive 32-beat
           windows from the first note's bar; windows with >= 24 notes; first 60 notes each; at most the first 8 windows -> O1; song
           value = mean over windows.
  engine : run 17 builds d_<song>.json, builds 150 onward (the pilots read builds 0-149 only), up to 150 builds a song, every section
           with >= 24 sounding notes, first 60 -> O1, A, I1 (peak16.i1), joint_rep4 (peak16.joint_rep4), n.
  realck : 1,500 random 4/4 within-artist clips (seeded) -> the same readings as engine, for the notes-side checks.
Usage: python3 build.py hook|lakh|engine  -> /home/claude/dl/run17/peak17_<step>.json"""
import os, sys, json, random, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "run11", "experiments")))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "run14", "experiments")))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "run16", "experiments", "peak16")))
import o1 as O
OUT = "/home/claude/dl/run17"

def clip60(ns):
    ns = sorted(ns, key=lambda t: (t[0], t[2]))[:O.CAP]
    return ns if len(ns) >= O.MINN else None

def hook_job(item):
    k, ns = item; ns = clip60(ns)
    if ns is None: return k, None
    o, a = O.o1_and_a([p for _, _, p in ns]); return k, dict(O1=o, A=a, n=len(ns))

def lakh_job(item):
    import lakh14 as L
    key, paths = item
    for path in paths:
        try: ns = L.skyline(path)
        except Exception: continue
        if len(ns) < O.MINN: continue
        b0 = int(ns[0][0] // 4) * 4; end = ns[-1][0]; vals = []
        for w0 in np.arange(b0, end, 32):
            win = [(o - w0, d, q) for o, d, q in ns if w0 <= o < w0 + 32]
            win = clip60(win)
            if win is None: continue
            vals.append(O.o1([p for _, _, p in win]))
            if len(vals) >= 8: break
        if vals: return key, dict(O1=float(np.nanmean(vals)), windows=len(vals))
        return key, None
    return key, None

def extra(ns):
    import peak as P16
    p = np.array([q for _, _, q in ns], dtype=np.int64); on = np.array([o for o, _, _ in ns], float)
    ioi = np.diff(on); ioi = np.append(ioi, np.median(ioi) if len(ioi) else 1.0); ioi = np.where(ioi <= 0, 1e-3, ioi)
    o, a = O.o1_and_a(p)
    return dict(O1=o, A=a, I1=float(P16.i1(p)[0]), jrep4=float(P16.joint_rep4(p, ioi)), n=len(p))

if __name__ == "__main__":
    import warnings; warnings.filterwarnings("ignore")
    from multiprocessing import Pool
    step = sys.argv[1]
    if step == "hook":
        import common11 as C11, features14 as F14
        RAW = C11.C5.raw_clips(); items = []
        for r in C11.rows(verbose=False):
            for c in r["clips"]:
                a = RAW.get(c["k"]); h = F14.from_hooktheory(a, 4) if a else None
                if h is not None: items.append((c["k"], h[0]))
        with Pool(2) as P: res = dict(P.imap(hook_job, items, chunksize=50))
        json.dump({k: v for k, v in res.items() if v}, open(f"{OUT}/peak17_hook.json", "w")); print("hook clips scored", sum(1 for v in res.values() if v), "of", len(items))
    if step == "lakh":
        import lakh14 as L
        S = json.load(open("/home/claude/dl/run12/lakh_notes_side.json"))
        items = [(s["key"], [os.path.join(L.LPD, t[2], t[3], t[4], t, m + ".npz") for t, m in zip(s["tids"], s["md5s"])]) for s in S]
        with Pool(2) as P: res = dict(P.imap(lakh_job, items, chunksize=10))
        json.dump({k: v for k, v in res.items() if v}, open(f"{OUT}/peak17_lakh.json", "w")); print("lakh songs scored", sum(1 for v in res.values() if v), "of", len(items))
    if step == "engine":
        import glob, common11 as C11, features14 as F14
        eng = []
        for f in sorted(glob.glob(f"{OUT}/d_*.json")):
            d = json.load(open(f)); B = d["BEAT"]; s = os.path.basename(f)[2:-5]
            for bi, b in enumerate(d["builds"][150:300]):
                by = collections.OrderedDict()
                for on, p, dur, sec, line, st in b:
                    if dur: by.setdefault(sec, []).append((on / B, dur / B, int(p)))
                for sec, ns in by.items():
                    ns = clip60(ns)
                    if ns: eng.append((s, bi, sec, ns))
        RAW = C11.C5.raw_clips(); real = []
        for r in C11.rows(verbose=False):
            for c in r["clips"]:
                a = RAW.get(c["k"]); h = F14.from_hooktheory(a, 4) if a else None
                if h is not None:
                    ns = clip60(h[0])
                    if ns: real.append((c["k"], ns))
        random.Random(17).shuffle(real); random.Random(171).shuffle(eng); real = real[:1500]; eng = eng[:1500]
        with Pool(2) as P:
            ER = P.map(extra, [e[3] for e in eng], chunksize=20); RR = P.map(extra, [x[1] for x in real], chunksize=20)
        json.dump(dict(engine=[dict(song=e[0], build=e[1], sec=e[2], **v) for e, v in zip(eng, ER)], real=[dict(k=x[0], **v) for x, v in zip(real, RR)]),
                  open(f"{OUT}/peak17_engine.json", "w")); print("engine sections", len(ER), "real clips", len(RR))
