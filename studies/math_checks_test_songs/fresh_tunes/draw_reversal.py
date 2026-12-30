"""Draw the tune sets for RULE_reversal.md, by its rule (written first). All lines are A40's 101 B lines (dear 7),
in sorted order. A set is (c1, c2, x1, x2): x1 opens with c1's first three notes, x2 with c2's; x1 and x2 end on the
same note; all four differ; c1's and c2's first three notes differ. Sets are taken greedily in order (c1, then c2, then
x1, then x2, each the first that fits), no line used in two sets, until four sets are found."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
used, sets = set(), []
s = lambda p: " ".join(map(str, p))
for c1 in B:
    if len(sets) == 4: break
    if c1 in used: continue
    done = False
    for c2 in B:
        if done or c2 in used or c2 == c1 or c2[:3] == c1[:3]: continue
        for x1 in B:
            if done or x1 in used or x1 in (c1, c2) or x1[:3] != c1[:3]: continue
            for x2 in B:
                if x2 in used or x2 in (c1, c2, x1) or x2[:3] != c2[:3] or x2[5] != x1[5]: continue
                sets.append((c1, c2, x1, x2)); used |= {c1, c2, x1, x2}; done = True; break
for k, (c1, c2, x1, x2) in enumerate(sets, 1):
    print(f"set {k}: c1 {s(c1)} | c2 {s(c2)} | x1 {s(x1)} (opens as c1) | x2 {s(x2)} (opens as c2) | both end on {x1[5]}")
print(f"sets found: {len(sets)}")
