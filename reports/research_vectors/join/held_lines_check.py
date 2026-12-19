"""Coding check only, no Q: made-up strophic songs (one verse tune, four verses) whose later verses keep every pitch
and re-set the RHYTHM (lengths shuffled inside each line, as the engine does); held share by verse under held_head
and held_lines."""
import sys, random, copy
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick"); sys.path.insert(0, "../equations")
import numpy as np, path_test as PT, held_head, held_lines
from motion_path import ladders
def strophic(seed, rerhythm):
    rng = random.Random(seed); s = PT.GEN_H(seed); v = s["sections"][0]; secs = []
    for k in range(4):
        sec = copy.deepcopy(v)
        if rerhythm and k > 0:
            for li, ln in enumerate(sec["lines"]):
                ds = [d for d, m in ln]; rng.shuffle(ds); sec["lines"][li] = [[dd, m] for dd, (d, m) in zip(ds, ln)]
        secs.append(sec)
    return {"key": s["key"], "beats": s["beats"], "sections": secs}
def by_section(s, f):
    p = f(s, ladders); out, a = [], 0
    for sec in s["sections"]:
        n = sum(1 for ln in sec["lines"] for d, m in ln if m is not None); out.append(float(np.mean(p[a:a + n]))); a += n
    return out
for rr in (False, True):
    H = np.array([by_section(strophic(sd, rr), held_head.phi) for sd in range(1, 21)]).mean(0)
    L = np.array([by_section(strophic(sd, rr), held_lines.phi) for sd in range(1, 21)]).mean(0)
    print(f"strophic, rhythm re-set={rr}: held_head {np.round(H, 2)}; held_lines {np.round(L, 2)}")
