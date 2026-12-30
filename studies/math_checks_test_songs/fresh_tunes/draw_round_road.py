"""Draw the tune for RULE_round_road.md, by its rule (written first): the first of A40's 101 B lines (dear 7) in order."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
print("tune:", " ".join(map(str, B[0])), "dear", dear(B[0]))
