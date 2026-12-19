import sys
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
sys.path.insert(0, "/home/claude/rv/reports/research_vectors/join"); sys.path.insert(0, "/home/claude/rv/reports/research_vectors/equations")
import path_test as PT, equations as E, held_head
src = open('/home/claude/rv/reports/research_vectors/engine_shapes/shapes.py').read().split('rows = []')[0]
ns = {}; exec(src, ns); song = ns['song']
def Q(s, trend): E.CLOCK = 1; E.KNOWN = 1; E.COLLECT = 0; E.HOME = 0; E.NO_BAR = 1; E.LISTENER = held_head.phi; E.TREND = trend; return E.Q(s)
for metre, held_ in (("3/4", True), ("6/8", False), ("4/4", False)):
    r = c = 0
    for summit in ("early", "late"):
        for seed in range(12):
            s = song(metre, held_, False, summit, seed); b = PT.backwards(s)
            r += Q(b, 0) > Q(s, 0); c += Q(b, 1) > Q(s, 1)
    print(f"{metre} held={held_}: record {r}/24, TREND {c}/24", flush=True)
