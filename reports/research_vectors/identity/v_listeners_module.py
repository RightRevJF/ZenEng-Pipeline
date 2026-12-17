"""V, section 13: the share of listeners for whom a song is both named and held. A module for test songs' clone test,
built to their conditions of 16 Dec 19:4x (IDENTITY_CHECK.md, section 13). Research vectors, 16 Dec 2026, ~20:1x ET.
Committed BEFORE any run; nothing has been read with it. Made-up songs only.

Listeners: 30. Each has a world, a memory and a voice.
  - World: 300 songs drawn from one of three FAMILIES of made-up song, none the clone test's own generator:
      S, stepwise (moves of 0 to 2 scale steps), L, leaping (moves of 2 to 5 steps, turned back), N, long notes (half and
      whole bars). Each family has 900 songs; a listener's world is a random 300 of them.
    V3 (of record): 10 listeners from each family.  V1 (the control): all 30 from family S.
  - Memory: F3 with each constant drawn between Pavlik and Anderson's two fitted sets (one draw a listener).
  - Voice: each move right with chance 1 - (b + k |semitones|), b in [0.02, 0.05], k in [0.01, 0.03].
For listener j, a song PASSES when NAMED_j >= 0.5 (as named_floor_module, against j's world, memory and voice) AND
HELD_j (every scale, as d1b) is at least the median of j's own world under j's memory. V = share of the 30 who pass.
G: the clone test's stand-in floor. MOVES: its defaults.

Expected BEFORE any run (test songs' conditions; a contrast is the claim):
  - V3: marks 1 and 2 pass; mark 4 is the question. If the ends sit in one "blend" region (some steps, some leaps,
    some long notes), mark 4 fails on intervals or durations and "diversity ranks" is not shown. I do not know which.
  - V1 (control): more collapse than V3 (lower part spreads), since one world points every song the same way.
  - The claim "diversity ranks" is read only as V3's part spreads above V1's on intervals and durations. Without that
    contrast it is not shown, whatever the marks say.
  - V saturates at 1, so some pushes will stop early; that is said, not a fault."""
import os, sys, math, random, functools, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("d1", os.path.join(here, "d1_module.py"))
d1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(d1)
ct = d1.ct; m1 = d1.m1; MOVES = ct.DEFAULT_MOVES; G = ct.default_G
STEPS = int(os.environ.get("V_STEPS", 500)); CANDIDATES = int(os.environ.get("V_CANDS", 50))
MODE = os.environ.get("V_MODE", "V3")

def _family_song(fam, seed):
    rng = random.Random(seed); key = rng.randrange(12); beats = rng.choice([3, 4, 4])
    form = rng.choice(["VCVC", "VCVCBC", "VVCVCC", "VCVCVC", "CVCVBC"])
    def line():
        n = rng.randint(5, 10) if fam != "N" else rng.randint(4, 7)
        deg = rng.randint(0, 6); out = []
        for i in range(n):
            if fam == "N": d = rng.choice([2, 2, 3, 4]) if i % 2 == 0 else rng.choice([1, 2])
            else: d = rng.choice([0.5, 1, 1, 1, 1.5])
            out.append((d, ct._deg2midi(deg, key)))
            if fam == "L": step = rng.choice([2, 3, 4, 5]) * (1 if deg < 3 else -1) * rng.choice([1, 1, -1])
            else: step = rng.choice([-2, -1, -1, 0, 1, 1, 2])
            deg = max(-3, min(10, deg + step))
        return out
    tunes = {k: [line() for _ in range(rng.randint(2, 4))] for k in "VCB"}
    return {"key": key, "beats": beats, "sections": [{"kind": k, "lines": [list(l) for l in tunes[k]]} for k in form]}

FAMS = {f: [_family_song(f, 40_000_000 + 10_000 * i + j) for j in range(900)] for i, f in enumerate("SLN")}

def _mix(r):
    A, B = m1.SETS["PA2005"], m1.SETS["Glenberg"]
    return {k: A[k] + r * (B[k] - A[k]) for k in A}

class Listener:
    def __init__(self, fam, rng):
        self.P = _mix(rng.random()); self.b = rng.uniform(.02, .05); self.k = rng.uniform(.01, .03)
        world = rng.sample(FAMS[fam], 300)
        self.count = {}
        for w in world:
            for u in set(d1._types(w)[0]): self.count[u] = self.count.get(u, 0) + 1
        self.cache = {}
        self.world_held = sorted(self.held(w) for w in world)   # kept for v_soft_module (added 20:4x; V unchanged)
        self.h0 = self.world_held[150]
    def R(self, ts, D):
        key = (ts, D)
        if key not in self.cache: self.cache[key] = m1.recall(m1.activation_after(list(ts), D, 7, self.P), self.P)
        return self.cache[key]
    def held(self, song):
        ty, D = d1._types(song); hold = {k: self.R(tuple(ts), D) for k, (ts, mv) in ty.items()}
        num = den = 0.0
        for sec in song["sections"]:
            for ln in sec["lines"]:
                mv = tuple(b[1] - a[1] for a, b in zip(ln, ln[1:])); rr = tuple(round(b[0] / a[0], 3) for a, b in zip(ln, ln[1:]))
                figs = [hold[("F", mv[i:i + 4], rr[i:i + 4])] for i in range(len(mv) - 3)]
                num += max(hold[("L", mv, rr)], sum(figs) / len(figs) if figs else 0.0) * len(ln); den += len(ln)
        return num / den
    def named(self, song):
        ty, D = d1._types(song); miss = 1.0
        for k, (ts, mv) in ty.items():
            if self.count.get(k, 0): continue
            v = 1.0
            for x in mv: v *= max(0.0, 1 - (self.b + self.k * abs(x)))
            miss *= 1 - self.R(tuple(ts), D) * v
        return 1 - miss
    def passes(self, song): return self.named(song) >= 0.5 and self.held(song) >= self.h0

_rng = random.Random(20261216)
LISTENERS = [Listener("S" if MODE == "V1" else "SLN"[i // 10], _rng) for i in range(30)]

def I(song): return sum(L.passes(song) for L in LISTENERS) / len(LISTENERS)
