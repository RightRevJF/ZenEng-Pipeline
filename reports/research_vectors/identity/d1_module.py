"""D1, held identity, as a module for test songs' clone test (studies/yardstick/clone_test.py --measure this file).
Research vectors, 16 Dec 2026. Made-up songs only: the world is 300 songs from the clone test's own generator, at seeds
the test does not use (20,000,000 on). No song of ours is read.

I(song): expected bits about WHICH song, from what a listener holds a week later and sings back.
  - Units at two scales, as M3 counts them: whole lines, and figures of 4 moves inside lines. A unit is its moves
    (intervals) and its rhythm (duration ratios), so key does not matter.
  - Held: F3 (ACT-R, Pavlik and Anderson 2005, first fitted set) from the unit's onsets in seconds, recall 7 days on.
  - Sung back intact: every move right, each with chance 1 - (0.03 + 0.02 x |semitones|) (A1: a larger move is missed more).
  - Names the song by its rarity in the world: bits(u) = log2(M / (1 + songs in the world holding u)), M = world + 1.
  - The listener keeps the most naming unit held and sung intact: I = E[max bits], held units independent.
G(song): the clone test's stand-in floor, and HELD (the duration-weighted chance a sung line is held) no lower than the
  world's median HELD: as easy to keep as a typical song.
MOVES: the clone test's defaults (pitch, durations, repeat a line, order of sections).
Tempo 100 to the beat, stated (the generator's songs carry none)."""
import os, sys, math, functools, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("m1", os.path.join(here, "..", "code", "m1_spacing_optimum.py"))
m1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(m1)
P = m1.SETS["PA2005"]
CT = os.environ.get("CLONE_TEST", "/home/claude/mainwt/studies/yardstick/clone_test.py")
_c = importlib.util.spec_from_file_location("ct", CT); ct = importlib.util.module_from_spec(_c); _c.loader.exec_module(ct)
SEC_A_BEAT = 60 / 100.0

def _units(song):
    """list of (unit key, onset seconds, moves) for every line and every 4-move figure"""
    out, t = [], 0.0
    for s in song["sections"]:
        for ln in s["lines"]:
            mv = tuple(b[1] - a[1] for a, b in zip(ln, ln[1:]))
            rr = tuple(round(b[0] / a[0], 3) for a, b in zip(ln, ln[1:]))
            out.append((("L", mv, rr), t * SEC_A_BEAT, mv))
            tt = t
            for i in range(len(mv) - 3):
                out.append((("F", mv[i:i + 4], rr[i:i + 4]), tt * SEC_A_BEAT, mv[i:i + 4]))
                tt += ln[i][0]
            t += sum(d for d, _ in ln)
    return out, t * SEC_A_BEAT

@functools.lru_cache(maxsize=200000)
def _held(times, D):
    return m1.recall(m1.activation_after(list(times), D, 7, P), P)

def _types(song):
    u, D = _units(song)
    ty = {}
    for k, t, mv in u:
        ty.setdefault(k, [[], mv])[0].append(round(t, 2))
    return ty, D

WORLD = [ct.GEN(20_000_000 + i) for i in range(300)]
COUNT = {}
for w in WORLD:
    for k in set(_types(w)[0]):
        COUNT[k] = COUNT.get(k, 0) + 1
M = len(WORLD) + 1

def I(song):
    ty, D = _types(song)
    items = []
    for k, (ts, mv) in ty.items():
        h = _held(tuple(ts), D)
        v = 1.0
        for x in mv: v *= max(0.0, 1 - (0.03 + 0.02 * abs(x)))
        b = math.log2(M / (1 + COUNT.get(k, 0)))
        items.append((b, h * v))
    items.sort(reverse=True)
    e, miss = 0.0, 1.0
    for b, p in items:
        e += b * p * miss; miss *= (1 - p)
    return e

def HELD(song):
    ty, D = _types(song)
    num = den = 0.0
    for k, (ts, mv) in ty.items():
        if k[0] != "L": continue
        h = _held(tuple(ts), D); n = len(ts)
        num += h * n * (len(mv) + 1); den += n * (len(mv) + 1)
    return num / den

H0 = sorted(HELD(w) for w in WORLD)[len(WORLD) // 2]

def G(song):
    return ct.default_G(song) and HELD(song) >= H0

MOVES = ct.DEFAULT_MOVES
STEPS = int(os.environ.get("D1_STEPS", 500)); CANDIDATES = int(os.environ.get("D1_CANDS", 50))

if __name__ == "__main__":
    import time, random
    x = ct.GEN(5); t = time.time()
    for _ in range(50): I(x)
    print("I", round(I(x), 3), "HELD", round(HELD(x), 3), "H0", round(H0, 3), "G", G(x), "ms an I", round((time.time() - t) * 20, 2))
    print("invariance: transposed", round(I({**x, "sections": [{**s, "lines": [[(d, m + 5) for d, m in l] for l in s["lines"]]} for s in x["sections"]]}), 3))
