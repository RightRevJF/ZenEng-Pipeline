"""Notes only: a song record (song.json) read on the real-song references of run16/assist (variety_real, again_rhythm, density_real).
Usage: python3 read_record.py <song.json> [...]"""
import sys, json, collections
import numpy as np
for path in sys.argv[1:]:
    d = json.load(open(path)); BAR = d["bar"]; ns = [(n["on"], n["dur"], n["midi"]) for n in d["melody"]["notes"] if n.get("dur")]
    B = collections.defaultdict(list)
    for on, du, p in ns: b = on // BAR; s = on - b * BAR; B[b].append((s, min(du, BAR - s), p))
    rh = [tuple((s, dd) for s, dd, _ in sorted(v)) for v in B.values()]
    V = len(set(rh)) / len(rh); npb = np.mean([len(v) for v in B.values()])
    W = collections.defaultdict(list)
    for on, du, p in ns: W[on // (2 * BAR)].append((on, p))
    seen = {}; ret = same = tot = 0
    for w in sorted(W):
        x = sorted(W[w])
        if len(x) < 4: continue
        tot += 1; P = tuple(p for _, p in x); R = tuple(o - w * 2 * BAR for o, _ in x)
        prev = [r for ww, r in seen.get(P, []) if w - ww >= 4]
        if prev: ret += 1; same += prev[-1] == R
        seen.setdefault(P, []).append((w, R))
    print(f"{path.split('/')[-1]}: metre {d['metre']}, sung bars {len(rh)}, V {V:.2f}, notes a sung bar {npb:.2f}, 2-bar windows returning exactly {ret}/{tot} = {ret / tot:.2f}, of those same rhythm {same}/{ret}")
