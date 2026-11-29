"""Notes only (no outcome), for the maintainer's 749.282 (a line sung again keeps its pitches and takes a rhythm of its own).
Lakh skylines (run 07's within-artist songs, first file, 4/4): every 2-bar window with 4+ notes; a window 'returns' when its exact pitch
sequence (same notes, same order, same count) began 8 or more bars earlier. For each returning window (its latest earlier copy):
same_rhythm = its onsets (1/12 beat, relative to the window start) equal the copy's. Song value = share of returning windows with the
same rhythm. Also: the share of windows that return at all. A floor for sung lines: arrangers copy and paste repeated sections.
Usage: python3 again_rhythm.py -> again_rhythm.json"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); E = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, E + "/run14/experiments"); import lakh14 as L
def song(ns):
    W = {}
    for on, du, p in ns: W.setdefault(int(on // 8), []).append((on, p))   # 2-bar windows of 8 beats
    seen = {}; ret = same = tot = 0
    for w in sorted(W):
        x = sorted(W[w]);
        if len(x) < 4: continue
        tot += 1; P = tuple(p for _, p in x); R = tuple(int(round((o - w * 8) * 12)) for o, _ in x)
        prev = [r for (ww, r) in seen.get(P, []) if w - ww >= 4]
        if prev: ret += 1; same += prev[-1] == R
        seen.setdefault(P, []).append((w, R))
    return (same / ret if ret else np.nan, ret / tot if tot else np.nan, ret)
side = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); S = []; Rt = []; pooled = [0, 0]
for s in side:
    t, m = s["tids"][0], s["md5s"][0]
    try: ns = L.skyline(os.path.join(L.LPD, t[2], t[3], t[4], t, m + ".npz"))
    except Exception: continue
    if len(ns) < 32: continue
    a, b, n = song(ns); Rt.append(b)
    if np.isfinite(a): S.append(a); pooled[0] += a * n; pooled[1] += n
pc = lambda v: {k: float(np.nanpercentile(v, q)) for k, q in (("p10", 10), ("p25", 25), ("p50", 50), ("p75", 75), ("p90", 90))}
out = dict(songs_with_a_return=len(S), same_rhythm_share_by_song=pc(S), same_rhythm_share_pooled=pooled[0] / pooled[1], windows_returning_share=pc(Rt),
           songs_all_same=float(np.mean(np.array(S) == 1.0)), songs_none_same=float(np.mean(np.array(S) == 0.0)))
json.dump(out, open(os.path.join(HERE, "again_rhythm.json"), "w"), indent=1); print(json.dumps(out, indent=1))
