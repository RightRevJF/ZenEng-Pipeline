import sys, copy
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
import numpy as np, path_test as PT, equations as E
import equations_join_nobar as M
def part(song, what):
    s = copy.deepcopy(song)
    for sec in s["sections"]:
        for li, ln in enumerate(sec["lines"]):
            if what == "tune":
                ms = [m for d, m in ln if m is not None][::-1]; it = iter(ms)
                sec["lines"][li] = [[d, m if m is None else next(it)] for d, m in ln]
            elif what == "lengths":
                ds = [d for d, m in ln][::-1]
                sec["lines"][li] = [[dd, m] for dd, (d, m) in zip(ds, ln)]
            elif what == "chords":
                sec["chords"][li] = sec["chords"][li][::-1]
    return s
for name, songs in (("solver 20", [E.write(o, s) for o in ("ABAB", "AABA") for s in range(1, 11)]), ("made-up 40", PT.songs(40))):
    q0 = np.array([M.Q(s) for s in songs])
    for what in ("tune", "chords", "lengths", "all"):
        q1 = np.array([M.Q(part(s, what) if what != "all" else PT.backwards(s)) for s in songs])
        print(f"{name} reversed {what}: lower on {np.mean(q1 < q0 - 1e-12):.2f}; median change {np.median(q1 - q0)/q0.std():+.2f} sd", flush=True)
