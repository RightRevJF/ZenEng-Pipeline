"""Draw the lines for RULE_once_slip.md, by its rule (written first): from A40's 101 B lines (dear 7) in sorted order,
the first five that have the fourth of the key (height 3) somewhere in places 2 to 5, with no two sharing their first
three notes: A, B, C, D, E in that order. The strange version of a line raises its 3 to a sharp fourth (3.5), which
stays between its neighbours in height, so the line keeps dear 7. B', D' and E' are the strange versions."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(len(p)), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
pick = []
for p in B:
    if 3 in p[1:5] and all(p[:3] != q[:3] for q in pick): pick.append(p)
    if len(pick) == 5: break
st = lambda p: tuple(3.5 if x == 3 else x for x in p)
s = lambda p: " ".join("3#" if x == 3.5 else str(x) for x in p)
for name, p in zip("ABCDE", pick): print(f"{name}: {s(p)}" + (f" | {name}': {s(st(p))} (dear {dear(st(p))})" if name in "BDE" else ""))
