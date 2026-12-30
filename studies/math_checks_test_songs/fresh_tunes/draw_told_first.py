"""Draw the lines for RULE_told_first.md, by its rule (written first): among A40's 101 B lines (six heights 0..5,
dear 7), sung one note a beat in two bars of three, the strong places are the 1st and 4th notes. A line is
light-weighted if both strong notes are 0, 2 or 4 (the scale's 1, 3, 5) and dark-weighted if both are 1, 3 or 5.
Take the first four of each, in order."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
L = [p for p in B if p[0] in (0, 2, 4) and p[3] in (0, 2, 4)]
D = [p for p in B if p[0] in (1, 3, 5) and p[3] in (1, 3, 5)]
print(f"B lines {len(B)}; light-weighted {len(L)}; dark-weighted {len(D)}")
for name, s in (("light", L[:4]), ("dark", D[:4])):
    for p in s: print(name, " ".join(map(str, p)), "last step", p[5] - p[4])
