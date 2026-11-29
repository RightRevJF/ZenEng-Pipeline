"""Notes only, for 749.300 (the design judge): how often real hit sections break its gates and meet its S1/S2 rules.
Hooktheory clips (any metre). Phrases cut as run 15's geo15 (gap >= 2 x median gap, or a silence >= the median gap); moves inside phrases only.
gate_a: a section has a leap of a tritone (6) or more than a fifth (> 7) inside a phrase; gate_b: an upward leap of 8+ not followed by a step down.
S1: share of leaps of a fourth or more (5+) whose next move (same phrase) is a step (1 or 2) the other way. S2: share of moves of 0 to 2.
Usage: python3 judge300_real.py -> judge300_real.json"""
import os, json, gzip
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(gzip.open("/home/claude/dl/hooktheory/Hooktheory.json.gz")); ga = []; gb = []; s1 = []; s2 = []; pa = []
for k, r in P.items():
    a = r["annotations"]
    ns = sorted([(float(n["onset"]), float(n["offset"] - n["onset"]), 12 * (n.get("octave", 0) + 5) + n["pitch_class"]) for n in (a.get("melody") or []) if n.get("pitch_class") is not None and n["offset"] > n["onset"]])
    if len(ns) < 12: continue
    on = np.array([x[0] for x in ns]); du = np.array([x[1] for x in ns]); p = np.array([x[2] for x in ns]); g = np.diff(on); mg = np.median(g)
    cut = set(i for i in range(len(g)) if mg > 0 and (g[i] >= 2 * mg or g[i] - du[i] >= mg))
    iv = [(i, p[i + 1] - p[i]) for i in range(len(p) - 1) if i not in cut]; d = dict(iv)
    if len(iv) < 8: continue
    A = np.array([abs(x) for _, x in iv]); s2.append(float(np.mean(A <= 2)))
    big = [(i, x) for i, x in iv if abs(x) == 6 or abs(x) > 7]; ga.append(len(big) > 0); pa.append(len(big) / len(iv))
    gb.append(any(x >= 8 and not (i + 1 in d and -2 <= d[i + 1] <= -1) for i, x in iv))
    L = [(i, x) for i, x in iv if abs(x) >= 5 and i + 1 in d]
    if L: s1.append(float(np.mean([np.sign(d[i + 1]) == -np.sign(x) and 1 <= abs(d[i + 1]) <= 2 for i, x in L])))
q = lambda v: {f"p{x}": round(float(np.percentile(v, x)), 3) for x in (10, 25, 50, 75, 90)}
out = dict(sections=len(s2), gate_a_any=round(float(np.mean(ga)), 3), gate_a_share_of_moves=q(pa), gate_b_any=round(float(np.mean(gb)), 3),
           S1_leap_recovery=q(s1) | {"sections": len(s1)}, S2_tone_or_less=q(s2), S2_inside_0_5_to_0_8=round(float(np.mean((np.array(s2) >= 0.5) & (np.array(s2) <= 0.8))), 3))
json.dump(out, open(os.path.join(HERE, "judge300_real.json"), "w"), indent=1); print(json.dumps(out, indent=1))
