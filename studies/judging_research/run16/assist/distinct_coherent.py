"""Notes only, at the maintainer's 14:16 ask: "Can a companion read how far a build stands from the pool's own centre while staying
self-consistent: distinct but coherent?" No other song is read; the pool is the engine's own expectation for this lyric and design.
  distinct(b) = mean over the song's lines of b's line's mean normalised edit distance (Levenshtein on interval sequences, divided by the
                longer length) to the same line in 80 other builds of the pool (a seeded sample) -- how far b sits from what the engine usually
                writes for each line
  coherent(b) = self_cloze.score on the 15 lines song 32 has exactly (as pool32_peak), or on all lines joined (--all)
Song 32's own 15 lines are scored the same way (distinct on those 15 lines only, for all builds and for song 32, to compare like with like).
Usage: python3 distinct_coherent.py <pool.json.gz> <pick.song.json> <song32_notes.json> -> distinct_coherent.json"""
import os, sys, json, gzip, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "r16_7_self_cloze")); import self_cloze as S
pool = json.load(gzip.open(sys.argv[1])); rec = json.load(open(sys.argv[2])); s32 = json.load(open(sys.argv[3]))
lab = [tuple(x) for x in pool["lines"]]; keys = list(dict.fromkeys(lab))
exact = [(l["section"], l["line"] - 1) for l in s32["lines"] if l["kind"] == "exact"]; ex = set(exact)
def by_line(notes):
    d = {}
    for i, n in enumerate(sorted(notes)): d.setdefault(lab[i], []).append(int(n[2]))
    return d
def ivs(p): return tuple(np.clip(np.diff(p), -12, 12).tolist())
import functools
@functools.lru_cache(maxsize=None)
def lev(a, b):
    if not a and not b: return 0.0
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1): cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1] / max(len(a), len(b))
B = [by_line(b["notes"]) for b in pool["pool"]]; I = [{k: ivs(v) for k, v in d.items()} for d in B]
pick_sorted = sorted(map(tuple, ([n["on"], n["dur"], n["midi"]] for n in rec["melody"]["notes"])))
pick_i = next((i for i, b in enumerate(pool["pool"]) if sorted(map(tuple, b["notes"])) == pick_sorted), None)
rng = random.Random(16); n = len(B); samp = [rng.sample(range(n), 81) for _ in range(n)]
def distinct(ivd, others, lines):
    return float(np.mean([np.mean([lev(ivd[k], I[j][k]) for j in others]) for k in lines if k in ivd]))
order = {k: i for i, k in enumerate(exact)}
def lines15(d): return [x for k in sorted([k for k in d if k in ex], key=lambda k: order[k]) for x in d[k]]
rows = []
for i in range(n):
    oth = [j for j in samp[i] if j != i][:80]
    rows.append(dict(fp=pool["pool"][i]["fp"], distinct_all=distinct(I[i], oth, keys), distinct_15=distinct(I[i], oth, exact), coherent_15=S.score(lines15(B[i])), is_pick=(i == pick_i)))
s32d = {}
for l in s32["lines"]:
    if l["kind"] == "exact": s32d[(l["section"], l["line"] - 1)] = [n["midi"] for n in sorted(l["notes"], key=lambda n: n["on"])]
s32i = {k: ivs(v) for k, v in s32d.items()}; s32_dist = distinct(s32i, samp[0][:80], exact); s32_coh = S.score(lines15(s32d))
D = np.array([r["distinct_15"] for r in rows]); C = np.array([r["coherent_15"] for r in rows]); DA = np.array([r["distinct_all"] for r in rows])
from scipy.stats import spearmanr
zs = lambda v: (v - v.mean()) / v.std()
both = zs(D) + zs(C); top = np.argsort(-both)[:10]
pareto = [i for i in range(n) if not any((D[j] >= D[i] and C[j] >= C[i]) and (D[j] > D[i] or C[j] > C[i]) for j in range(n))]
out = dict(builds=n, spearman_distinct_coherent_15=float(spearmanr(D, C)[0]), spearman_distinct15_distinctall=float(spearmanr(D, DA)[0]),
           pool_distinct_15=dict(p25=float(np.percentile(D, 25)), p50=float(np.median(D)), p75=float(np.percentile(D, 75))),
           pool_coherent_15=dict(p25=float(np.percentile(C, 25)), p50=float(np.median(C)), p75=float(np.percentile(C, 75))),
           song32=dict(distinct_15=s32_dist, coherent_15=s32_coh, distinct_share_below=float(np.mean(D < s32_dist)), coherent_share_below=float(np.mean(C < s32_coh))),
           pick=(dict(rows[pick_i], distinct_share_below=float(np.mean(D < D[pick_i])), coherent_share_below=float(np.mean(C < C[pick_i]))) if pick_i is not None else None),
           top10_distinct_and_coherent=[rows[i] for i in top], pareto_front=[rows[i] for i in pareto])
json.dump(out, open(os.path.join(HERE, "distinct_coherent.json"), "w"), indent=1, default=float)
print(json.dumps({k: v for k, v in out.items() if k not in ("top10_distinct_and_coherent", "pareto_front")}, indent=1, default=float))
print("pareto front", len(pareto)); [print(rows[i]) for i in top[:5]]
