import sys, random
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/fwt/reports/formulas/attack")
sys.path.insert(0, "/home/claude/mainwt/studies/yardstick"); sys.path.insert(0, "/home/claude/rv/reports/research_vectors/join")
sys.path.insert(0, "/home/claude/rv/reports/research_vectors/equations"); sys.path.insert(0, "/home/claude/rv/reports/research_vectors/attack")
import numpy as np
import equations as E, held
E.CLOCK = 1; E.KNOWN = 1; E.LISTENER = held.phi
import path_test as PT
import attack_jj as AJ                     # the formulas window's variant(), unchanged
import attack_round1_runs as R1           # research vectors' substitute(), unchanged
songs = PT.songs(40); p0 = np.array([E.Q(s) for s in songs]); sd = p0.std()
print(f"40 made-up songs: Q mean {p0.mean():.3f}, sd {sd:.3f}")
def rep(name, v):
    p1 = np.array([E.Q(s) for s in v])
    print(f"{name}: lowered on {np.mean(p1 < p0 - 1e-12):.2f}; median change {np.median(p1 - p0)/sd:+.2f} sd; median size {np.median(abs(p1-p0))/sd:.2f} sd; median stands at the {100*np.mean(p0 < np.median(p1)):.0f}th percentile of the originals", flush=True)
rng = random.Random(1717)
for kind, name in (("matter", "A1"), ("inside_out", "A2"), ("varied", "A3")):
    rep(name, [AJ.variant(s, kind, rng) for s in songs])
rng5 = random.Random(5); rep("F2", [R1.substitute(s, rng5) for s in songs])
