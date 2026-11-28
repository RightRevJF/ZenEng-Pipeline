"""Notes side only (no outcome is read). Run 15 caches, outside the repo:
  tables  -> /home/claude/dl/run15/tables15.json : real bar-cell and 8-bar-form counts per metre (4, 3, 6 beats a bar) from every
             Hooktheory clip of that metre (features15.cells_and_form on the first 8 bars)
  hook    -> /home/claude/dl/run15/hook15.json   : features15 for (a) every within-artist 4/4 clip of run 04's rows (with vid, artist,
             n notes in the window, clip beat period in seconds from Sheet Sage's refined alignment), (b) every 3/4 and 6-beat clip
  lakh    -> /home/claude/dl/run15/lakh15.json   : features15 (key-free list + the new families) per Lakh song (mean over 8-bar windows
             and files), as run14/lakh14.py, plus seconds a beat from the file's tempo
Usage: python3 build15.py tables|hook|lakh"""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run11", "experiments")))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run14", "experiments")))
import features15 as F
OUT = "/home/claude/dl/run15"

def beat_sec(rec):
    try:
        t = rec["alignment"]["refined"]["times"]; return float(np.median(np.diff(t)))
    except Exception: return None

def fv(path):
    import lakh14 as L
    KEYS = L.KEYFREE + F.NEW
    try: ns = L.skyline(path)
    except Exception: return None
    if len(ns) < 12: return None
    try: tempo = float(np.median(np.load(path)["tempo"]))
    except Exception: tempo = np.nan
    b0 = int(ns[0][0] // 4) * 4; end = ns[-1][0]; vals = []
    for w0 in np.arange(b0, end, 32):
        win = [(o - w0, d, p) for o, d, p in ns if w0 <= o < w0 + 32]
        if len(win) >= 12:
            f = F.all_features(win, 0, bpb=4)
            if f: vals.append([f[k] for k in KEYS])
    if not vals: return None
    return np.nanmean(np.array(vals, float), 0).tolist(), len(vals), (60.0 / tempo if tempo and np.isfinite(tempo) and tempo > 0 else None)

if __name__ == "__main__":
    step = sys.argv[1]
    if step in ("tables", "hook"):
        import common11 as C11, gzip
        RAW = C11.C5.raw_clips(); FULL = json.load(gzip.open(C11.C5.RAW))
    if step == "tables":
        T = {}
        for bpb in (4, 3, 6):
            cells = collections.Counter(); forms = collections.Counter()
            for k, a in RAW.items():
                h = F.from_hooktheory(a, bpb)
                if h is None: continue
                w = F.F14._with_bpb(bpb, F.F13.window, h[0])
                if len(w) < 12: continue
                cs, form = F.cells_and_form(w, bpb); cells.update(F.F14_show(c, bpb) for c in cs); forms[form] += 1
            T[str(bpb)] = dict(cells=dict(cells), n_cells=sum(cells.values()), forms=dict(forms), n_forms=sum(forms.values()), top5=[c for c, _ in cells.most_common(5)])
        json.dump(T, open(F.TABLES, "w")); print({k: (v["n_cells"], v["n_forms"], v["top5"]) for k, v in T.items()})
    if step == "hook":
        R = C11.rows(verbose=False); out = dict(within44={}, threes={}, sixes={})
        for r in R:
            for c in r["clips"]:
                a = RAW.get(c["k"]); h = F.from_hooktheory(a, 4) if a else None
                if h is None: continue
                f = F.all_features(*h, bpb=4)
                if f: out["within44"][c["k"]] = dict(vid=r["vid"], artist=r["artist"], n=len(F.F13.window(h[0])), beat_sec=beat_sec(FULL.get(c["k"], {})), f=f)
        for k, a in RAW.items():
            for bpb, key in ((3, "threes"), (6, "sixes")):
                h = F.from_hooktheory(a, bpb)
                if h is None: continue
                f = F.all_features(*h, bpb=bpb)
                if f: out[key][k] = dict(beat_sec=beat_sec(FULL.get(k, {})), f=f)
        json.dump(out, open(os.path.join(OUT, "hook15.json"), "w")); print({k: len(v) for k, v in out.items()})
    if step == "lakh":
        import lakh14 as L
        from multiprocessing import Pool
        KEYS = L.KEYFREE + F.NEW
        S = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); jobs = []
        for s in S:
            for tid, md5 in zip(s["tids"], s["md5s"]): jobs.append((s["key"], os.path.join(L.LPD, tid[2], tid[3], tid[4], tid, md5 + ".npz")))
        res = {}
        with Pool(2) as P:
            for key, v in zip([j[0] for j in jobs], P.imap(fv, [j[1] for j in jobs], chunksize=20)):
                if v: res.setdefault(key, []).append(v)
        songs = {}
        for key, vs in res.items():
            w = np.array([v[1] for v in vs], float); M = np.array([v[0] for v in vs], float)
            vals = [float(np.nansum(M[:, j] * w) / w[np.isfinite(M[:, j])].sum()) if np.isfinite(M[:, j]).any() else np.nan for j in range(M.shape[1])]
            bs = [v[2] for v in vs if v[2]]
            songs[key] = dict(f=dict(zip(KEYS, vals)), windows=int(w.sum()), beat_sec=float(np.median(bs)) if bs else None)
        json.dump(dict(keys=KEYS, songs=songs), open(os.path.join(OUT, "lakh15.json"), "w")); print(len(songs), "songs with a value of", len(S))
