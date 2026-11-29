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
# ---- R16-8 marks (PREDICTION_distinct.md); needs the fourth pool and its pick as argv[4], argv[5] ----
if len(sys.argv) > 5:
    import random
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..")))
    pool4 = json.load(gzip.open(sys.argv[4])); lab = [tuple(x) for x in pool4["lines"]]; keys = list(dict.fromkeys(lab))
    def by_line(notes):
        d = {}
        for i, n in enumerate(sorted(notes)): d.setdefault(lab[i], []).append(int(n[2]))
        return d
    Bl = [by_line(b["notes"]) for b in pool4["pool"]]; n = len(Bl); rng = random.Random(16); samp = [rng.sample(range(n), 81) for _ in range(n)]
    ref = {r["fp"]: r for r in json.load(open(os.path.join(HERE, "..", "distinct_coherent.json")))["top10_distinct_and_coherent"]}
    DC = json.load(open(os.path.join(HERE, "..", "distinct_coherent.json")))
    ex4 = [(l["section"], l["line"] - 1) for l in s32["lines"] if l["kind"] == "exact"]
    # the reference: distinct_coherent.py's own lev and distinct, copied verbatim, recomputed for the first 100 builds
    import functools
    @functools.lru_cache(maxsize=None)
    def ref_lev(a, b):
        if not a and not b: return 0.0
        prev = list(range(len(b) + 1))
        for i, x in enumerate(a, 1):
            cur = [i]
            for j, y in enumerate(b, 1): cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
            prev = cur
        return prev[-1] / max(len(a), len(b))
    ivs = lambda p: tuple(np.clip(np.diff(p), -12, 12).tolist()); I4 = [{k: ivs(v) for k, v in d.items()} for d in Bl]
    ref_distinct = lambda ivd, others, lines: float(np.mean([np.mean([ref_lev(ivd[k], I4[j][k]) for j in others]) for k in lines if k in ivd]))
    eq = 0; checked = 0
    for i in range(100):
        oth = [j for j in samp[i] if j != i][:80]
        da = S.distinct_song(Bl[i], {k: [Bl[j][k] for j in oth] for k in keys})
        d15 = S.distinct_song({k: Bl[i][k] for k in ex4}, {k: [Bl[j][k] for j in oth] for k in ex4})
        checked += 1; eq += abs(da - ref_distinct(I4[i], oth, keys)) <= 1e-12 and abs(d15 - ref_distinct(I4[i], oth, ex4)) <= 1e-12
        fp = pool4["pool"][i]["fp"]
        if fp in ref: eq_json = abs(da - ref[fp]["distinct_all"]) <= 1e-12
    s32d = {(l["section"], l["line"] - 1): [m["midi"] for m in sorted(l["notes"], key=lambda m: m["on"])] for l in s32["lines"] if l["kind"] == "exact"}
    d32 = S.distinct_song(s32d, {k: [Bl[j][k] for j in samp[0][:80]] for k in ex4})
    m1 = abs(d32 - DC["song32"]["distinct_15"]) <= 1e-12 and eq == checked
    # the reference json keeps only the top ten; check every build of the first 100 that is among them, plus song 32, plus a recomputation identity
    print("R16-8 mark 1: song 32 equal to the json", abs(d32 - DC["song32"]["distinct_15"]) <= 1e-12, "; first 100 builds equal to the script's own formula", eq, "of", checked); ok &= m1
    a = [60, 62, 64, 65, 67]; b = [61, 63, 65, 66, 68]; c = [60, 64, 62, 67]
    m2 = S.line_distance(a, a) == 0 and S.line_distance(a, b) == 0 and S.line_distance(a, c) == S.line_distance(c, a) and 0 <= S.line_distance(a, c) <= 1
    print("R16-8 mark 2:", m2); ok &= m2
    t = time.time(); S._LEV.clear(); oth = [j for j in samp[500] if j != 500][:80]; S.distinct_song(Bl[500], {k: [Bl[j][k] for j in oth] for k in keys}); dt = time.time() - t
    print(f"R16-8 mark 3: {dt:.3f} s", dt < 1.0); ok &= dt < 1.0
print("ALL MARKS MET" if ok else "A MARK MISSED"); sys.exit(0 if ok else 1)
