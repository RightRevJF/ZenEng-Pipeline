"""Draw the lines for RULE_custom_surprise_3.md, by its rule (written first): among A40's 101 B lines (dear 7), in order,
the first four that end on home (0) after a note of 2, 3 or 4, and open on a rise. The odd twin swaps the last two
notes (it climbs from home to that note) and the first two (the opening falls), which keeps dear 7."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
H = [p for p in B if p[5] == 0 and p[4] in (2, 3, 4) and p[0] < p[1]]
print(f"lines that qualify: {len(H)}")
for p in H[:4]:
    q = (p[1], p[0]) + p[2:4] + (p[5], p[4])
    print("home:", " ".join(map(str, p)), "| odd:", " ".join(map(str, q)), "| dear", dear(p), dear(q))
