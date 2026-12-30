"""Draw the lines for RULE_told_first_2.md, by its rule (written first): among A40's 101 B lines (six heights 0..5,
dear 7), those that open on 2. End-high: the last note is 4 or 5. End-low: the last note is 0 or 1.
Take the first four of each, in order."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
H = [p for p in B if p[0] == 2 and p[5] in (4, 5)]
L = [p for p in B if p[0] == 2 and p[5] in (0, 1)]
print(f"B lines {len(B)}; open on 2 and end high {len(H)}; open on 2 and end low {len(L)}")
for name, s in (("end-high", H[:4]), ("end-low", L[:4])):
    for p in s: print(name, " ".join(map(str, p)), "strong notes", p[0], p[3], "last step", p[5] - p[4])
