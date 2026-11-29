"""Marks 1 to 3 of PREDICTION.md. Usage: python3 test_self_cloze.py <pool.json.gz> <third_reading.song.json> <song32_notes.json>"""
import os, sys, json, gzip, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "experiments", "peak16")))
import self_cloze as S, peak as PK
pool = json.load(gzip.open(sys.argv[1])); rec = json.load(open(sys.argv[2])); s32 = json.load(open(sys.argv[3])); ok = True
exact = [(l["section"], l["line"] - 1) for l in s32["lines"] if l["kind"] == "exact"]; order = {k: i for i, k in enumerate(exact)}
def lines_p(notes): return [p for _, _, p in sorted((order[tuple(pool["lines"][i])], n[0], n[2]) for i, n in enumerate(notes) if tuple(pool["lines"][i]) in order)]
s32p = [n["midi"] for l in sorted([l for l in s32["lines"] if l["kind"] == "exact"], key=lambda l: order[(l["section"], l["line"] - 1)]) for n in sorted(l["notes"], key=lambda n: n["on"])]
pick = sorted(map(tuple, ([n["on"], n["dur"], n["midi"]] for n in rec["melody"]["notes"])))
pk = next(b for b in pool["pool"] if sorted(map(tuple, b["notes"])) == pick)
m1 = [abs(S.score(s32p) - 0.8264462809917356) <= 1e-12, abs(S.score(lines_p(pk["notes"])) - 0.7830578512396694) <= 1e-12]
eq = [abs(S.score(lines_p(b["notes"])) - PK.i1(np.array(lines_p(b["notes"]), int))[0]) <= 1e-12 for b in pool["pool"][:200]]
print("mark 1: song 32", m1[0], "pick", m1[1], "200 builds equal to peak16", sum(eq), "of 200"); ok &= all(m1) and all(eq)
x = [60, 62, 64]; c = [64] * 12; x0 = list(c); v = S.score(c)
m2 = S.score(x) is None and v is not None and 0 <= v <= 1 and c == x0
print("mark 2: under 4 -> None, constant ->", v, "input unchanged:", c == x0, m2); ok &= m2
p150 = [60 + (i * 7) % 12 for i in range(150)]; t = time.time(); S.score(p150); dt = time.time() - t
print(f"mark 3: 150 notes in {dt:.3f} s", dt < 0.5); ok &= dt < 0.5
print("ALL MARKS MET" if ok else "A MARK MISSED"); sys.exit(0 if ok else 1)
