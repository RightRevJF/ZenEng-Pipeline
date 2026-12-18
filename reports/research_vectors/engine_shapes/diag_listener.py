"""Diagnostic after RULE_backwards_shapes (said before the run, in the post that carries it): in the cells where held
line ends read higher backwards (3/4 held), is it the join's listener (our held.phi) or Q itself? Same songs, read by
the join and by version 4 alone (equations_clock: KNOWN with the formulas window's own line reading), unchanged.
Expected: if our listener drives it, version 4 reads backwards higher on clearly fewer seeds."""
import sys, importlib
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
sys.path.insert(0, "/home/claude/rv/reports/research_vectors/join"); sys.path.insert(0, "/home/claude/rv/reports/research_vectors/equations")
import path_test as PT, equations as E, held
src = open('/home/claude/rv/reports/research_vectors/engine_shapes/shapes.py').read().split('rows = []')[0]
ns = {}; exec(src, ns); song = ns['song']          # shapes.py's generator, unchanged
def Qjoin(s): E.CLOCK = 1; E.KNOWN = 1; E.LISTENER = held.phi; return E.Q(s)
def Qv4(s):   E.CLOCK = 1; E.KNOWN = 1; E.LISTENER = None; return E.Q(s)
for metre, held_, tail in (("3/4", True, False), ("3/4", True, True), ("6/8", False, False)):
    for summit in ("early", "late"):
        j = v = 0
        for seed in range(12):
            s = song(metre, held_, tail, summit, seed); b = PT.backwards(s)
            j += Qjoin(b) > Qjoin(s); v += Qv4(b) > Qv4(s)
        print(f"{metre} held={held_} tail={tail} {summit}: join {j}/12, version 4 alone {v}/12", flush=True)
