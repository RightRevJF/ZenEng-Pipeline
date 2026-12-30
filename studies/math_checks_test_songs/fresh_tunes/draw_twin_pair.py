"""Draw the one pair of twins for RULE_twin_asking.md, by its rule (written first): among the B lines of A40
(six heights 0..5, dear = 7 pairs in which the later note is the higher), take the first in order that ends on the
top (5) with its last step rising, and the first that ends on the bottom (0) with its last step falling."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
up = next(p for p in B if p[-1] == 5 and p[-1] > p[-2])
down = next(p for p in B if p[-1] == 0 and p[-1] < p[-2])
print(f"B lines of dear 7: {len(B)}; ending on the top, rising: {up} (dear {dear(up)}); ending on the bottom, falling: {down} (dear {dear(down)})")
print(f"step sizes: up {sum(abs(up[i+1]-up[i]) for i in range(5))}, down {sum(abs(down[i+1]-down[i]) for i in range(5))}")
