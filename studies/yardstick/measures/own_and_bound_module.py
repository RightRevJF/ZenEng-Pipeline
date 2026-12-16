"""Test songs' adapter of the formulas window's "own and bound" (IDENTITY.md section 8; IDENTITY_STEP0.md; code at formulas
e20ef75: reports/formulas/code/identity_own_bound.py) for clone_test.py. This is MY coding of their step 0 into the clone
test's song form; their code computes I. Written 16 Dec 16:1x, before the run.
  I: own_and_bound(lines, world)["I"], world = the other 39 seeds' lines AS THEY STAND AT THE START (their first option;
     their preferred option, the other climbers at each step, needs a joint push the clone test does not yet have: said).
  G: the clone test's stand-in floor (range <= 19, no leap over an octave) AND MARGIN2 at both fitted sets no lower than the
     seed's own (their step 0.2; MARGIN2 from research-vectors 41de2c42, bpm 100 stated, beats a bar from the song).
     The bench's floor marks cannot be read on made-up songs (they need parts), said.
  MOVES: their moves(lines, rng), five edits, mapped back into the song's sections line by line.
  Settings, scaled down for time and said: 40 seeds, 2 climbs each, STEPS 100, CANDIDATES 12.
Code paths: set OB_DIR to a folder holding identity_own_bound.py, margin2_quantity.py, margin_quantity.py,
m2_carry_from_notes.py and m1_spacing_optimum.py, copied unchanged from those branches."""
import os, sys, importlib.util, copy, random
D = os.environ.get("OB_DIR", "/tmp/ob"); sys.path.insert(0, D)
def _load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(D, n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
OB = _load("identity_own_bound"); M2 = _load("margin2_quantity")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import clone_test as CT

STEPS, CANDIDATES, N_SEEDS = 100, 12, 40

def to_lines(song):
    t = 0.0; out = []
    for s in song["sections"]:
        for ln in s["lines"]:
            cur = []
            for d, m in ln: cur.append((t, d, m)); t += d
            out.append(cur)
    return out

def to_notes(song):
    t = 0.0; out = []
    for k, s in enumerate(song["sections"]):
        for ln in s["lines"]:
            for d, m in ln: out.append((t, d, m, k)); t += d
    return out

def from_lines(song, lines):
    s2 = copy.deepcopy(song); i = 0
    for s in s2["sections"]:
        for j in range(len(s["lines"])):
            s["lines"][j] = [(d, m) for (o, d, m) in lines[i]]; i += 1
    return s2

def _m2(song):
    r = M2.margin2(to_notes(song), song["beats"], 100.0)
    return {k: v["MARGIN2"] for k, v in r.items() if isinstance(v, dict) and "MARGIN2" in v}

def MAKE_I(i, seeds):
    world = [to_lines(x) for j, x in enumerate(seeds) if j != i]
    return lambda song: OB.own_and_bound(to_lines(song), world)["I"]

def MAKE_G(i, seeds):
    floor = _m2(seeds[i])
    def G(song):
        if not CT.default_G(song): return False
        m = _m2(song); return all(m[k] >= floor[k] - 1e-12 for k in floor)
    return G

def _mv(song, rng): return from_lines(song, OB.moves(to_lines(song), rng))
MOVES = [_mv]
