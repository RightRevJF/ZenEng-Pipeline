"""J3 notes side on Lakh (no outcome): per LPD cleansed (unmerged) file, the voice by PREDICTION.md's rule, the accompaniment = every other
non-drum track; measures_j3.all_measures; song value = mean over files. Songs: run 12's notes-side list. -> /home/claude/dl/j3/lakh_j3.json"""
import os, sys, json, collections
import numpy as np
from scipy.sparse import csc_matrix
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import measures_j3 as M
LPD = "/home/claude/dl/lpdfull/lpd/lpd_cleansed"; OUT = "/home/claude/dl/j3/lakh_j3.json"; RES = 24


def tracks_of(path):
    z = np.load(path, allow_pickle=False); raw = z["info.json"] if "info.json" in z.files else None
    info = json.loads(raw.decode() if isinstance(raw, bytes) else raw.tobytes().decode()) if raw is not None else None
    out = []; i = 0
    while f"pianoroll_{i}_csc_shape" in z.files:
        shp = tuple(z[f"pianoroll_{i}_csc_shape"]); meta = (info or {}).get(str(i), {}) if info else {}
        if shp[0] == 0: out.append(None); i += 1; continue
        m = csc_matrix((z[f"pianoroll_{i}_csc_data"], z[f"pianoroll_{i}_csc_indices"], z[f"pianoroll_{i}_csc_indptr"]), shape=shp)
        roll = m.toarray() > 0; notes = []
        for p in np.where(roll.any(0))[0]:
            col = roll[:, p].astype(np.int8); d = np.diff(np.r_[0, col, 0]); st = np.where(d == 1)[0]; en = np.where(d == -1)[0]
            notes += [(s / RES, (e - s) / RES, int(p)) for s, e in zip(st, en)]
        s16 = roll[::RES // 4]; cnt = s16.sum(1); snd = cnt > 0
        out.append(dict(name=meta.get("name", ""), program=int(meta.get("program", 0)), is_drum=bool(meta.get("is_drum", False)),
                        notes=sorted(notes), mono=float((cnt[snd] == 1).mean()) if snd.any() else 0.0))
        i += 1
    return [t for t in out if t is not None]


def job(a):
    key, path = a
    try: T = tracks_of(path)
    except Exception as e: return key, None, "error"
    vi, how = M.pick_voice(T)
    if vi is None: return key, None, "no voice"
    acc = [t["notes"] for j, t in enumerate(T) if j != vi and not t["is_drum"]]
    m = M.all_measures(T[vi]["notes"], acc, 4)
    if m: m["how"] = how
    return key, m, how


if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    S = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); jobs = []
    for s in S:
        for tid, md5 in zip(s["tids"], s["md5s"]):
            p = os.path.join(LPD, tid[2], tid[3], tid[4], tid, md5 + ".npz")
            if os.path.exists(p): jobs.append((s["key"], p))
    out = {}; hows = collections.Counter()
    with Pool(2) as P:
        for i, (key, v, how) in enumerate(P.imap_unordered(job, jobs, chunksize=10)):
            hows[how] += 1
            if v: out.setdefault(key, []).append(v)
            if i % 1000 == 0: print(i, len(jobs), dict(hows), flush=True)
    names = ["OFF_VOICE", "TEXTURE_CHANGE", "ACC_REGISTER_CHANGE", "VOICE_REGISTER_CHANGE", "MOVE", "n_windows", "n_acc_tracks"]
    res = {}
    for k, v in out.items():
        d = {}
        for n in names:
            x = [f[n] for f in v if f.get(n) is not None and np.isfinite(f[n])]; d[n] = float(np.mean(x)) if x else None
        d["files"] = len(v); d["by_name"] = sum(1 for f in v if f["how"] == "name"); res[k] = d
    json.dump(dict(songs=res, files=len(jobs), how=dict(hows)), open(OUT, "w")); print(len(res), "songs of", len(S), dict(hows))
