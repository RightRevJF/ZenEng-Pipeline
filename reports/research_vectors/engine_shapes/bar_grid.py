"""Derivation check, no Q read: the share of sounding time the bar stream stands away from home, coded as now (each
note's onset class held for its whole length) and as research vectors proposes (read on the beat grid: 2 at an
off-beat onset; 1 at each beat crossed with no onset of its own, 2 if that beat is the bar's first; 0 otherwise),
forwards and backwards, on shapes.py's 6/8-in-two and 4/4 plain cells (12 seeds)."""
import sys
sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
import path_test as PT, numpy as np
src = open('/home/claude/rv/reports/research_vectors/engine_shapes/shapes.py').read().split('rows = []')[0]
ns = {}; exec(src, ns); song = ns['song']
def notes(s):
    out, t = [], 0.0
    for sec in s["sections"]:
        for ln in sec["lines"]:
            for d, m in ln:
                if m is not None: out.append((t, d))
                t += d
    return out, s["beats"]
def away_now(s):
    ns_, b = notes(s); tot = sum(d for _, d in ns_); a = 0.0
    for o, d in ns_:
        p = o % b; cls = 0 if p < 1e-9 or b - p < 1e-9 else 1 if abs(p - round(p)) < 1e-9 else 2
        a += d * (cls > 0)
    return a / tot
def away_grid(s, step=1/6):
    ns_, b = notes(s); tot = sum(d for _, d in ns_); a = 0.0
    for o, d in ns_:
        p = o % b; onbeat = abs(p - round(p)) < 1e-9
        if not onbeat: a += min(d, 1 - (p % 1))        # away from the off-beat onset to the next beat
        k = np.ceil(o + 1e-9); 
        while k < o + d - 1e-9:                          # each beat crossed with no onset: a moment away (one step)
            a += min(step, o + d - k); k += 1
    return a / tot
for metre in ("6/8", "4/4"):
    r = {k: [] for k in ("now_f", "now_b", "grid_f", "grid_b")}
    for seed in range(12):
        s = song(metre, False, False, "late", seed); b = PT.backwards(s)
        r["now_f"].append(away_now(s)); r["now_b"].append(away_now(b)); r["grid_f"].append(away_grid(s)); r["grid_b"].append(away_grid(b))
    print(metre, {k: round(float(np.mean(v)), 3) for k, v in r.items()})
