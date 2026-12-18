"""ATTACK_round1 runs on the formulas window's Q (version 2), their code unchanged (branch formulas, read from a worktree).
Made-up songs only: path_test.GEN_H seeds 1..40. Expectations are in ATTACK_round1.md, written before this ran."""
import sys, copy, random
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
import equations as EQ
from motion_path import SCALE, FIFTHS, _degree, ladders
import path_test as PT

def suspended(song):
    """F1: at every line's last sounding note, a suspension: the first half is the scale step above, then the note."""
    s = copy.deepcopy(song); key = s["key"]
    for sec in s["sections"]:
        for ln in sec["lines"]:
            idx = [i for i, (d, m) in enumerate(ln) if m is not None]
            if not idx: continue
            i = idx[-1]; d, m = ln[i]
            deg = _degree(m, key); pc_up = SCALE[(deg + 1) % 7]; base = (m - 60 - key) % 12
            up = m + ((pc_up - base) % 12 or 12)
            ln[i:i+1] = [[d / 2, up], [d / 2, m]]
    return s

def substitute(song, rng):
    """F2: chords kept; every note re-pitched with the same tune rung and the same
    chord-tone status under the new chord, octave free within the voice (an octave either side of home)."""
    s = copy.deepcopy(song); key = s["key"]
    cls = {}
    for r, f in FIFTHS.items(): cls.setdefault(f, []).append(r)
    for sec in s["sections"]:
        old = copy.deepcopy(sec["chords"])
        sec["chords"] = [[[d, r] for d, r in ln] for ln in sec["chords"]]   # chords kept: the tune alone re-pitched (a first try also re-dealt IV and V; that broke chord-tone status, so the ladders differed on 38 of 40 and it was not the probe intended; corrected and run again)
        for ln, chs_old, chs_new in zip(sec["lines"], old, sec["chords"]):
            bo, a = [], 0.0
            for (d, r), (_, r2) in zip(chs_old, chs_new): bo.append((a, a + d, r, r2)); a += d
            u = 0.0
            for j, (d, m) in enumerate(ln):
                if m is not None:
                    _, _, r, r2 = next((x for x in bo if x[0] - 1e-9 <= u < x[1] - 1e-9), (0, 0, None, None))
                    deg = _degree(m, key); rung = min(deg, 7 - deg)
                    ct = 0 if r is None or (deg - r) % 7 in (0, 2, 4) else 1
                    opts = [g for g in range(7) if min(g, 7 - g) == rung and (0 if r2 is None or (g - r2) % 7 in (0, 2, 4) else 1) == ct]
                    g = rng.choice(opts) if opts else deg
                    ln[j] = [d, 60 + key + SCALE[g] + 12 * rng.choice([-1, 0])]
                u += d
    return s

if __name__ == "__main__":
    rng = random.Random(5)
    lower, same_ladder, eq, n = 0, 0, 0, 0
    dQ = []
    for seed in range(1, 41):
        x = PT.GEN_H(seed); q = EQ.Q(x)
        qs = EQ.Q(suspended(x)); dQ.append(qs - q); lower += qs < q
        y = substitute(x, rng)
        lx = [r[2:5] for r in ladders(x)]; ly = [r[2:5] for r in ladders(y)]
        same_ladder += lx == ly; eq += abs(EQ.Q(y) - q) <= 1e-9 * (1 + abs(q)); n += 1
    import numpy as np
    print(f"F1 suspension at every line end: lower on {lower}/{n}; median dQ {np.median(dQ):+.4f}; mean {np.mean(dQ):+.4f}")
    print(f"F2 same-distance substitute: ladders identical on {same_ladder}/{n}; Q identical on {eq}/{n}")
