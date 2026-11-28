"""Notes side only: the Lakh skyline melody (highest pitch of tracks 1, 2, 4 at each 16th; a note = a run of one pitch; rests break runs)
cut into consecutive 8-bar windows from the first note's bar; features14 per window (12+ notes); song value = mean over windows and files.
The key is unknown, so tonic-relative features are not used on Lakh. -> /home/claude/dl/run14/lakh14.json"""
import os, sys, json
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import features14 as F
LPD = "/home/claude/dl/lpd/lpd_5/lpd_5_cleansed"
KEYFREE = ["density", "range", "pitch_sd", "int_entropy", "step_share", "leap_share", "unison_share", "mean_abs_int", "third_share", "turn_share",
           "leap_recovery", "dur_entropy", "n_dur", "dur_cv", "ioi_cv", "pos_entropy", "on_beat", "downbeat", "offbeat16", "on_and", "rest_share",
           "bar_rhythm_rep", "bar_interval_rep", "n_bar_rhythms", "pitch_rep2", "pitch_rep3", "pitch_rep4", "rhythm_rep2", "rhythm_rep3", "rhythm_rep4",
           "joint_rep2", "joint_rep3", "joint_rep4", "ac_1bar", "ac_2bar", "ac_beat", "n_phrases", "phrase_notes", "phrase_range"] + F.NEW
def skyline(path):
    z = np.load(path, allow_pickle=False); T = len(z["downbeat"]); top = np.full(T, -1, np.int16)
    for k in (1, 2, 4):
        shp = z[f"pianoroll_{k}_csc_shape"]
        if shp[0] == 0: continue
        ind, ptr = z[f"pianoroll_{k}_csc_indices"], z[f"pianoroll_{k}_csc_indptr"]
        for p in range(128):
            a, b = ptr[p], ptr[p + 1]
            if b > a: t = ind[a:b]; top[t] = np.maximum(top[t], p)
    s = top[::6]; notes = []; i = 0
    while i < len(s):
        if s[i] < 0: i += 1; continue
        j = i
        while j + 1 < len(s) and s[j + 1] == s[i]: j += 1
        notes.append((i / 4.0, (j - i + 1) / 4.0, int(s[i]))); i = j + 1
    return notes
def file_value(path):
    try: ns = skyline(path)
    except Exception: return None
    if len(ns) < 12: return None
    b0 = int(ns[0][0] // 4) * 4; end = ns[-1][0]; vals = []
    for w0 in np.arange(b0, end, 32):
        win = [(o - w0, d, p) for o, d, p in ns if w0 <= o < w0 + 32]
        if len(win) >= 12:
            f = F.all_features(win, 0, bpb=4)
            if f: vals.append([f[k] for k in KEYFREE])
    if not vals: return None
    return np.nanmean(np.array(vals, float), 0).tolist(), len(vals)
def job(a): return a[0], file_value(a[1])
if __name__ == "__main__":
    S = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); jobs = []
    for s in S:
        for tid, md5 in zip(s["tids"], s["md5s"]): jobs.append((s["key"], os.path.join(LPD, tid[2], tid[3], tid[4], tid, md5 + ".npz")))
    out = {}
    with Pool(2) as P:
        for key, v in P.imap_unordered(job, jobs, chunksize=20):
            if v: out.setdefault(key, []).append(v)
    res = {k: dict(f=dict(zip(KEYFREE, np.nanmean([x[0] for x in v], 0).tolist())), files=len(v), windows=sum(x[1] for x in v),
                   pair=[dict(zip(KEYFREE, v[0][0])), dict(zip(KEYFREE, v[1][0]))] if len(v) >= 2 else None) for k, v in out.items()}
    json.dump(dict(keys=KEYFREE, songs=res), open("/home/claude/dl/run14/lakh14.json", "w")); print(len(res), "songs with a value of", len(S))
