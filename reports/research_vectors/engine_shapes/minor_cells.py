import sys, random
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
sys.path.insert(0, "/home/claude/rv/reports/research_vectors/join"); sys.path.insert(0, "/home/claude/rv/reports/research_vectors/equations")
import path_test as PT, equations as E, held_head
src = open('/home/claude/rv/reports/research_vectors/engine_shapes/shapes.py').read().split('rows = []')[0]
def make(minor):
    ns = {}
    code = src
    if minor:
        code = code.replace("SCALE = [0, 2, 4, 5, 7, 9, 11]", "SCALE = [0, 2, 3, 5, 7, 8, 10]")
        code = code.replace("def pitch(deg): return 60 + 12 * (deg // 7) + SCALE[deg % 7]", "def pitch(deg): return 57 + 12 * (deg // 7) + SCALE[deg % 7]")
        code = code.replace('return {"key": 0,', 'return {"key": 9,')
    exec(code, ns); return ns['song']
assert "key\": 0," in src
maj, mnr = make(False), make(True)
def Q(s, nobar): E.CLOCK = 1; E.KNOWN = 1; E.COLLECT = 0; E.HOME = 0; E.LISTENER = held_head.phi; E.NO_BAR = nobar; return E.Q(s)
for metre, held_ in (("3/4", True), ("6/8", False), ("4/4", False)):
    for mode, gen in (("major", maj), ("minor", mnr)):
        r = c = 0
        for summit in ("early", "late"):
            for seed in range(12):
                s = gen(metre, held_, False, summit, seed); b = PT.backwards(s)
                r += Q(b, 0) > Q(s, 0); c += Q(b, 1) > Q(s, 1)
        print(f"{metre} held={held_} {mode}: record {r}/24, NO_BAR {c}/24", flush=True)
