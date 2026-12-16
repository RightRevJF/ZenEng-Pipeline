"""D5, built to IDENTITY.md section 10's criterion, for test songs' clone test (--measure this file).
Research vectors, 16 Dec 2026, ~17:3x ET. Written and committed BEFORE its clone-test run. Made-up songs only: the world
is 3,000 songs from the clone test's own generator at seeds it does not use (30,000,000 on); none of ours.

The criterion: weight each unit by how much it names the song, at a scale where naming is GRADED (not saturated), and let
hearings fall where the worth is. So the unit is a short figure (3 moves, pitch only, key free), below n_core, which in a
world of 3,000 songs is shared by many songs and by few: its naming worth w(u) = log2(M / (1 + songs in the world with u)).
I(song) = sum over the song's figure types u of  w(u) x R(u) x V(u):
  R(u): held a week later (F3, Pavlik and Anderson's first set), from u's onsets in seconds, every carrier counted (M3);
  V(u): sung back intact (A1: each move right with chance 1 - (0.03 + 0.02 x |semitones|)).
G(song): the stand-in floor, and HELD at every scale (d1b's HELD2) no lower than the world's median: as easy to keep as a
  typical song. MOVES: the clone test's defaults.

Expected BEFORE the run (said so it can be wrong):
  - marks 1, 2: pass (the weights differ from song to song);
  - mark 4, intervals: AT RISK. Rarity against a fixed world points every song toward the same rare figures (larger moves);
    V(u) and the floor push back, and whether they hold the spread is not known;
  - mark 4, form: better than D1's 0.36, since hearings should follow each song's own weights; not sure it reaches 0.5;
  - mark 3: at risk for the same reason as intervals (a common rare region is one attractor);
  - mark 5 (length held): pass."""
import os, sys, math, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("d1b", os.path.join(here, "d1b_module.py"))
d1b = importlib.util.module_from_spec(_s); _s.loader.exec_module(d1b)
d1 = d1b.d1; ct = d1.ct; MOVES = ct.DEFAULT_MOVES
SEC = d1.SEC_A_BEAT
STEPS = int(os.environ.get("D5_STEPS", 500)); CANDIDATES = int(os.environ.get("D5_CANDS", 50))

def _figs(song):
    ty, t = {}, 0.0
    for s in song["sections"]:
        for ln in s["lines"]:
            mv = [b[1] - a[1] for a, b in zip(ln, ln[1:])]
            tt = t
            for i in range(len(mv) - 2):
                ty.setdefault(tuple(mv[i:i + 3]), []).append(round(tt * SEC, 2)); tt += ln[i][0]
            t += sum(d for d, _ in ln)
    return ty, t * SEC

WORLD = [ct.GEN(30_000_000 + i) for i in range(3000)]
COUNT = {}
for w in WORLD:
    for k in _figs(w)[0]:
        COUNT[k] = COUNT.get(k, 0) + 1
M = len(WORLD) + 1

def I(song):
    ty, D = _figs(song)
    tot = 0.0
    for k, ts in ty.items():
        v = 1.0
        for x in k: v *= max(0.0, 1 - (0.03 + 0.02 * abs(x)))
        tot += math.log2(M / (1 + COUNT.get(k, 0))) * d1._held(tuple(ts), D) * v
    return tot

G = d1b.G

if __name__ == "__main__":
    import numpy as np
    shared = np.array(list(COUNT.values()))
    print("figure types in the world", len(COUNT), "; songs a figure is in: median", int(np.median(shared)),
          "quartiles", np.percentile(shared, [25, 75]).astype(int).tolist(), "max", int(shared.max()))
    w = [math.log2(M / (1 + c)) for c in COUNT.values()]
    print("naming worth bits: min %.2f median %.2f max %.2f" % (min(w), float(np.median(w)), max(w)))
    x = ct.GEN(5); print("I on one generator song", round(I(x), 3), "G", G(x))
