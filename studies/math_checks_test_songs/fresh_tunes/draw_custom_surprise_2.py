"""Draw the lines for RULE_custom_surprise_2.md, by its rule (written first): among A40's 101 B lines (heights 0..5,
dear 7), take in order the first four that end 1 0 (a step down to home) and open on a rise. The odd twin swaps the
last two notes (0 1: it climbs from home where habit falls) and the first two (so the opening falls), which keeps
dear 7. Both endings stay inside the key."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
H = [p for p in B if p[4:] == (1, 0) and p[0] < p[1]][:4]
for p in H:
    q = (p[1], p[0]) + p[2:4] + (0, 1)
    print("home:", " ".join(map(str, p)), "| odd:", " ".join(map(str, q)), "| dear", dear(p), dear(q))
