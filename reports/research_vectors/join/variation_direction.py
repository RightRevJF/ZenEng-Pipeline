import sys, random, copy
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/fwt/reports/formulas/attack")
sys.path.insert(0, "/home/claude/mainwt/studies/yardstick"); sys.path.insert(0, "/home/claude/rv/reports/research_vectors/equations")
import numpy as np
import equations_join as EJ, equations as E
import attack_jj as AJ
SCALE = [0, 2, 4, 5, 7, 9, 11]
def opened(song, which):
    s = copy.deepcopy(song); kinds = [sec.get("kind") for sec in s["sections"]]
    k0 = kinds[0]; idx = [i for i, k in enumerate(kinds) if k == k0]
    sec = s["sections"][idx[0] if which == "first" else idx[-1]]
    ln = sec["lines"][-1]; j = max(i for i, (d, m) in enumerate(ln) if m is not None)
    d, m = ln[j]; key = s["key"]; cands = [60 + key + 7 + 12 * o for o in (-2, -1, 0, 1)]
    ln[j] = [d, min(cands, key=lambda c: abs(c - m))]
    ch = sec["chords"][-1]; ch[-1] = [ch[-1][0], 4]
    return s
songs = [E.write(o, sd) for o in ("ABAB", "AABA") for sd in range(1, 11)]
q0 = np.array([EJ.Q(s) for s in songs])
rng = random.Random(1717)
c1 = np.array([EJ.Q(AJ.variant(s, "inside_out", rng)) for s in songs])
c2 = np.array([EJ.Q(opened(s, "first")) for s in songs])
c2b = np.array([EJ.Q(opened(s, "last")) for s in songs])
sd = q0.std() or 1e-9
for name, v, d in (("C1 inside_out (lowered)", c1, -1), ("C2 first hearing open (rises)", c2, 1), ("C2' last hearing open (lowered)", c2b, -1)):
    frac = np.mean(v > q0 + 1e-12) if d > 0 else np.mean(v < q0 - 1e-12)
    print(f"{name}: {frac:.2f}; median change {np.median(v - q0):+.4f} ({np.median(v - q0)/sd:+.2f} sd of the 20)")
print("kinds check:", [sec.get("kind") for sec in songs[0]["sections"]], "Q sd", round(sd, 4))
