"""Test songs, 30 Dec: can a made-up pair of twins part W from the second book? (maintainer 09:03)
W(x) = -sum_k u_k * s_k under the dear model (research vectors' w_liking_check.py, reproduced at theta = 1).
Second book: what a line still asks at the j-th hearing is S(e)*[c + (1-c)*a^j], with S(e) custom's surprise.
If custom is A40's own dear model, S(e) is the same for every twin.
If the leftover share applies place by place, each s_k becomes s_k*f with f = c + (1-c)*a^j, and so W becomes W*f."""
import itertools, math
n = 6
def dear(p): return sum(1 for i in range(n) for j in range(i + 1, n) if p[j] > p[i])
perms = list(itertools.permutations(range(n)))
q = 2 ** -1.0
w = {p: q ** dear(p) for p in perms}
prefix = {}
for p, v in w.items():
    for k in range(n + 1): prefix[p[:k]] = prefix.get(p[:k], 0) + v
def us(p, f=1.0):
    u, s = [], []
    for k in range(n):
        pre = p[:k]; left = [x for x in range(n) if x not in pre]
        pr = [prefix[pre + (x,)] / prefix[pre] for x in left]
        u.append(-sum(a * math.log2(a) for a in pr)); s.append(-math.log2(prefix[pre + (p[k],)] / prefix[pre]) * f)
    return sum(s), -sum(a * b for a, b in zip(u, s))
tw = [p for p in perms if dear(p) == 7]
r = {p: us(p) for p in tw}
S = sorted(set(round(v[0], 9) for v in r.values()))
best = max(tw, key=lambda p: r[p][1]); worst = min(tw, key=lambda p: r[p][1])
print(f"twins {len(tw)}; distinct S(e) under the dear custom: {S}")
print(f"W best {best} {r[best][1]:.4f}; W worst {worst} {r[worst][1]:.4f}")
for c, a, j in ((0.0, 0.3, 300), (0.2, 0.3, 300), (0.8, 0.3, 300)):
    f = c + (1 - c) * a ** j
    rf = {p: us(p, f) for p in tw}
    same = sorted(tw, key=lambda p: r[p][1]) == sorted(tw, key=lambda p: rf[p][1])
    print(f"c={c}: f={f:.4f}; W gap best-worst {rf[best][1]-rf[worst][1]:.4f}; second book gap {rf[best][0]-rf[worst][0]:.4f}; W's order unchanged: {same if f > 0 else 'all W are 0'}")
