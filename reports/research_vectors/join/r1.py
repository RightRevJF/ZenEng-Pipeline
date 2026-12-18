import sys, copy
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
sys.path.insert(0, "/home/claude/rv/reports/research_vectors/join"); sys.path.insert(0, "/home/claude/rv/reports/research_vectors/equations")
import numpy as np
import equations_join as EJ, equations as E, path_test as PT
from motion_path import ladders
import held
def turned(song, which):
    notes, spans = held.units(song, ladders); ph = held.phi(song, ladders)
    mids = [m for sec in song["sections"] for ln in sec["lines"] for d, m in ln if m is not None]
    new = list(mids)
    for a, b in spans:
        if b - a < 3: continue
        isret = ph[a] > 0
        if (which == "first" and not isret) or (which == "return" and isret):
            new[a:b-1] = mids[a:b-1][::-1]
    out = copy.deepcopy(song); it = iter(new)
    for sec in out["sections"]:
        sec["lines"] = [[[d, m if m is None else next(it)] for d, m in ln] for ln in sec["lines"]]
    return out
for name, songs in (("made-up (PT.songs 40)", PT.songs(40)), ("solver (20)", [E.write(o, s) for o in ("ABAB", "AABA") for s in range(1, 11)])):
    q0 = np.array([EJ.Q(s) for s in songs]); sd = q0.std()
    for w in ("first", "return"):
        q1 = np.array([EJ.Q(turned(s, w)) for s in songs])
        print(f"{name} A2-{w}: lowered on {np.mean(q1 < q0 - 1e-12):.2f}; median change {np.median(q1 - q0)/sd:+.2f} sd", flush=True)
