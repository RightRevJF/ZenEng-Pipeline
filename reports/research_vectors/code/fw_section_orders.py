import importlib.util, itertools, math
s = importlib.util.spec_from_file_location("m1", __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "m1_spacing_optimum.py")); m1 = importlib.util.module_from_spec(s); s.loader.exec_module(m1)
SLOT = 4.0; PER = 4   # 4 slots of 4 s a section (8 bars at 4/4 ~120)
def p_weighted(times, w, D, R, P):
    d = []
    for i, t in enumerate(times):
        if i == 0: d.append(P["a"]); continue
        acc = sum(w[j] * (t - times[j]) ** (-d[j]) for j in range(i))
        d.append(P["c"] * acc + P["a"])
    T = D + P["h"] * R * 86400
    return m1.recall(math.log(sum(w[i] * (T - times[i]) ** (-d[i]) for i in range(len(times)))), P)
def carry(order, P, credit):
    """order: string of section letters. Each section = PER distinct 2-bar units (its tune). Verse sections share a tune
    but carry new words: with credit<1, a verse's later hearings count with weight credit (partial matching)."""
    slots = []
    for k, sec in enumerate(order):
        for j in range(PER): slots.append((sec, j))
    D = len(slots) * SLOT
    times = {}; weights = {}; seen = {}
    for i, (sec, j) in enumerate(slots):
        u = (sec, j); times.setdefault(u, []).append(i * SLOT)
    for u, ts in times.items():
        w = [1.0] + [credit if u[0] == "V" else 1.0] * (len(ts) - 1)
        weights[u] = w
    p = {u: p_weighted(ts, weights[u], D, 7, P) for u, ts in times.items()}
    return sum(p[u] for u in slots) / len(slots)
orders = sorted(set(itertools.permutations("VVVCCCCB")))
orders = ["".join(o) for o in orders]
res = {}
for name, P in m1.SETS.items():
    for cr in (1.0, 0.5):
        res[(name, cr)] = {o: carry(o, P, cr) for o in orders}
conv = ["VCVCBCVC", "VCVCVCBC", "VCVCBCCV", "VCVCVBCC", "VCVCBVCC"]
def rank(o, key): return sorted(orders, key=lambda x: -res[key][x]).index(o) + 1
print("conventional orders, rank of 280 under each setting:")
for o in conv: print(o, [rank(o, k) for k in res])
robust_top = sorted(orders, key=lambda o: max(rank(o, k) for k in res))[:8]
print("best worst-rank orders:", [(o, [rank(o, k) for k in res]) for o in robust_top])
# pairs: a conventional order X against an unconventional Y that CARRY prefers at all four settings
for x in conv:
    better = [y for y in orders if y not in conv and all(res[k][y] > res[k][x] for k in res)]
    best = sorted(better, key=lambda y: -min(res[k][y] - res[k][x] for k in res))[:3]
    print(x, "->", [(y, round(min(res[k][y] - res[k][x] for k in res), 4)) for y in best])
