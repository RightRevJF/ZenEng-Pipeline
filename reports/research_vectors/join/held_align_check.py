"""A coding check, not a reading of Q: held share by section on made-up strophic songs (one verse tune, four verses),
exact repeats against verses whose words split one note in two or merge two notes in each line, under held_head and
held_align; and identity on 40 made-up songs."""
import sys, random, copy
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick"); sys.path.insert(0, "../equations")
import numpy as np, path_test as PT, held_head, held_align
from motion_path import ladders
def strophic(seed, vary):
    rng = random.Random(seed); s = PT.GEN_H(seed); v = copy.deepcopy(s["sections"][0]); secs = []
    for k in range(4):
        sec = copy.deepcopy(v)
        if vary and k > 0:
            for ln in sec["lines"]:
                idx = [i for i, (d, m) in enumerate(ln) if m is not None]
                if len(idx) < 3: continue
                i = rng.choice(idx[:-1])
                d, m = ln[i]
                if rng.random() < 0.5 and d >= 1: ln[i:i + 1] = [[d / 2, m], [d / 2, m]]      # a syllable more
                elif i + 1 < len(ln) and ln[i + 1][1] is not None: ln[i:i + 2] = [[d + ln[i + 1][0], m]]   # one fewer
        secs.append(sec)
    return {"key": s["key"], "beats": s["beats"], "sections": secs}
def by_section(s, f):
    p = f(s, ladders); out, a = [], 0
    for sec in s["sections"]:
        n = sum(1 for ln in sec["lines"] for d, m in ln if m is not None); out.append(round(float(np.mean(p[a:a + n])), 2)); a += n
    return out
for vary in (False, True):
    H = np.array([by_section(strophic(sd, vary), held_head.phi) for sd in range(1, 21)]).mean(0)
    A = np.array([by_section(strophic(sd, vary), held_align.phi) for sd in range(1, 21)]).mean(0)
    print(f"strophic, words vary={vary}: held_head by verse {np.round(H, 2)}; held_align {np.round(A, 2)}")
d = max(max(abs(x - y) for x, y in zip(held_head.phi(PT.GEN_H(s), ladders), held_align.phi(PT.GEN_H(s), ladders))) for s in range(1, 41))
print("largest difference on 40 made-up songs:", d)
