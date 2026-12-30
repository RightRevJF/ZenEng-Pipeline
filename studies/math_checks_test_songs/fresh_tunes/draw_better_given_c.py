"""Draw the pairs for RULE_better_given_c.md, by its rule (written first): among A40's 101 B lines (dear 7), in sorted
order, group the lines by their last two notes. From each group that has two or more, take its first two lines as a
pair. Keep the first four pairs, taken in the order of their first line."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
groups = {}
for p in B: groups.setdefault(p[4:], []).append(p)
pairs = sorted((g[0], g[1]) for g in groups.values() if len(g) >= 2)[:4]
s = lambda p: " ".join(map(str, p))
for a, b in pairs: print("pair:", s(a), "|", s(b), "| both end", s(a[4:]))
