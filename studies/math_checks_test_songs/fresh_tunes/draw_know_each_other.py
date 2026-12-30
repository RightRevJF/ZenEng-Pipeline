"""Draw the lines for RULE_know_each_other.md, by its rule (written first). Six notes, heights 0..5, all orders.
Part 1: the first two lines in sorted order of each dear count 2, 5, 9 and 12 (by A36 and A50, dearer = stranger).
Part 2: the refrain R = the first line of dear 3; the verses V1, V2 = the first two lines of dear 7."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
P = sorted(permutations(range(6)))
s = lambda p: " ".join(map(str, p))
for d in (2, 5, 9, 12):
    L = [p for p in P if dear(p) == d][:2]; print(f"part 1, dear {d}: " + " | ".join(s(p) for p in L))
R = next(p for p in P if dear(p) == 3); V = [p for p in P if dear(p) == 7][:2]
print(f"part 2: R {s(R)} | V1 {s(V[0])} | V2 {s(V[1])}")
