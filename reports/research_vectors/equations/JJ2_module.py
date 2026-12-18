"""𝒥, second module (EQUATIONS §2h, owed): the same joint model as JJ_module.py, with the two things the set defines and
the first module lacked. Written and frozen 17 Dec 2026 ~22:55 ET BEFORE any reading; its author does not read it;
test songs (or any window) read it first. Made-up songs only. Song: path_test's form.

CHANGED FROM JJ_module.py (nothing else):
 1. Q0 FORETELLS CHORDS TOO (part 1's listener foretells every part). Each note is the pair (pitch above home mod 12,
    chord root degree). Style: P(root | previous root) = 0.7 to stay, else shared among the other six roots by
    0.5^(steps apart on the circle of fifths) (motion_path's FIFTHS order of degrees); P(pitch | root, previous pitch)
    proportional to Krumhansl-Kessler major x exp(-|interval| / 2) x (2 if the pitch is a tone of the root's triad).
 2. F3'S PARTIAL MATCHING. A unit is held under the label of the first held unit of the same length whose notes agree
    with it at 3/4 or more of the places (pitch and root both); otherwise it is new. Within a held unit Q0 foretells
    each note as the held unit's note at that place with strength c x (the agreement so far), blended with style as
    before; so a varied return is the same unit, and its changed note is paid at level 0.
(The agreement used when foretelling a note counts the notes heard before it in the unit as sung; in the sum over
what the present note might have been, the agreement is taken as sung. A stated approximation.)
Everything else as JJ_module.py: closes, units, Q1 (base and contexts of 1 and 2 labels, fade exp(-1/16), kappa 0.5),
J1 over labels (W1 one unit), J0|1 within the unit (next <= 2 notes), P = (J1 + J0|1) / sounding beats.

Expected BEFORE any reading (against JJ_module's readings, 21:38):
  T4, T5 (harmony): now met (chords are foretold at every note).   T6: met.   T1: still fails (successions inside
  sections survive a shuffle of sections).   T2, T3 met; T7, T8 exact; T9 met; T10 about 0.75 again; T11 4 of 5,
  form near 0.4 or above (partial matching keeps varied copies as copies).
  Probes: vamp still high (the fading listener; partial matching does not mend that: conceded in 2h); nursery above
  retro; noise lowest.   Formulas' A3 (every second return varied by one note): lowered on fewer than 0.6 of songs and
  by under 0.15 of the spread (was 0.80 and 0.32).   A1 and A2: unchanged (coins): not mended by this module."""
import math
import numpy as np
from JJ_module import _tokens, _units, _Q1, KK, PROX, TRIAD

ORDER5 = [0, 4, 1, 5, 2, 6, 3]       # degrees round the circle of fifths: I V ii vi iii vii IV (IV next to I)
POS5 = {d: i for i, d in enumerate(ORDER5)}
SCALE = [0, 2, 4, 5, 7, 9, 11]
def _fdist(a, b):
    if a < 0 or b < 0: return 3
    d = abs(POS5[a] - POS5[b]) % 7; return min(d, 7 - d)
ROOT = np.zeros((8, 8))                # index 7 = no chord
for a in range(8):
    for b in range(8):
        ROOT[a, b] = 0.7 if a == b else 0.3 * 0.5 ** _fdist(a if a < 7 else -1, b if b < 7 else -1)
ROOT = ROOT / ROOT.sum(1, keepdims=True)
PIT = np.zeros((8, 12, 12))            # [root, prev pitch, pitch]
for r in range(8):
    tri = set() if r == 7 else {SCALE[(r + k) % 7] for k in (0, 2, 4)}
    for p in range(12):
        v = KK * np.roll(PROX, p) * np.array([2.0 if y in tri else 1.0 for y in range(12)]); PIT[r, p] = v / v.sum()
KAPPA0 = 0.5
def _ri(r): return 7 if r < 0 else r

def _style(prev, y):
    pp, pr = prev; yp, yr = y
    return ROOT[_ri(pr), _ri(yr)] * PIT[_ri(yr), pp, yp]

def _q0(prev, pos, held, c, agree):
    """distribution over (pitch, root) as a 12 x 8 array"""
    pp, pr = prev
    S = ROOT[_ri(pr)][None, :] * PIT[:, pp, :].T            # 12 x 8 : PIT[root, pp, pitch]
    if held is None or c * agree <= 0.05 or pos >= len(held): return S
    one = np.zeros((12, 8)); one[held[pos][0], _ri(held[pos][2])] = 1.0
    w = c * agree
    return (w * one + KAPPA0 * S) / (w + KAPPA0)

def _agreement(a, b):
    return sum(1 for x, y in zip(a, b) if x[0] == y[0] and x[2] == y[2]) / max(len(a), 1)

def P(song):
    notes, beats = _tokens(song)
    us = _units(notes, beats)
    D = sum(n["d"] for n in notes)
    if not us or D <= 0: return 0.0
    raw = [tuple((n["pc"], n["d"], n["r"]) for n in u) for u in us]
    held_units, labs = [], []
    for u in raw:                                               # F3: partial matching, first match at 3/4 or more
        lab = next((h for h in held_units if len(h) == len(u) and _agreement(u, h) >= 0.75), None)
        if lab is None: held_units.append(u); lab = u
        labs.append(lab)
    q1 = _Q1(); hist = []; J1 = 0.0; J0 = 0.0; prev = (0, -1)
    for k, u in enumerate(raw):
        lab = labs[k]
        if k + 1 < len(raw):
            nxt = labs[k + 1]
            tok = lambda z: z if z in q1.base or z == lab else "NEW"
            p_after = q1.prob(hist + [lab if lab in q1.base else "NEW"], tok(nxt))
            p_before = sum(pa * q1.prob(hist + [a], tok(nxt)) for a, pa in q1.dist(hist).items())
            J1 += math.log2(max(p_after, 1e-300) / max(p_before, 1e-300))
        c = q1.base.get(lab, 0.0); held = lab if c > 0.05 else None
        toks = [(n[0], n[2]) for n in u]
        prv = prev
        for j in range(len(toks) - 1):
            fut = toks[j + 1:j + 3]
            ag = _agreement(u[:j], held[:j]) if (held is not None and j > 0) else 1.0
            def pfut(x):
                pr, pp = 1.0, x
                for i, y in enumerate(fut):
                    agi = _agreement(u[:j + 1 + i], held[:j + 1 + i]) if held is not None else 1.0
                    pr *= _q0(pp, j + 1 + i, held, c, agi)[y[0], _ri(y[1])]; pp = y
                return pr
            qx = _q0(prv, j, held, c, ag)
            p_after = pfut(toks[j])
            # p_before = sum_x qx[x] * pfut(x); pfut(x) = f1(x) * rest, and only f1 depends on x (vectorised; same sum)
            y1 = fut[0]; ri1 = _ri(y1[1]); ag1 = _agreement(u[:j + 1], held[:j + 1]) if held is not None else 1.0
            S1 = ROOT[:, ri1][None, :] * PIT[ri1, :, y1[0]][:, None]        # 12 x 8 over x = (pitch, root)
            if held is None or c * ag1 <= 0.05 or j + 1 >= len(held): f1 = S1
            else:
                w = c * ag1; hit = 1.0 if (held[j + 1][0] == y1[0] and _ri(held[j + 1][2]) == ri1) else 0.0
                f1 = (w * hit + KAPPA0 * S1) / (w + KAPPA0)
            rest = p_after / max(float(f1[toks[j][0], _ri(toks[j][1])]), 1e-300)
            p_before = float((qx * f1).sum()) * rest
            J0 += math.log2(max(p_after, 1e-300) / max(p_before, 1e-300))
            prv = toks[j]
        prev = toks[-1]
        q1.learn(hist, lab); hist.append(lab)
    return (J1 + J0) / D
