"""Draw the lines for RULE_custom_surprise.md, by its rule (written first): among A40's 101 B lines (heights 0..5,
dear 7), the first four in order that end on 0 (home). Each has a second ending: the last note raised one semitone
(the flat second, outside the key). That keeps it the lowest note of the line, so its dear count stays 7."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(len(p)), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
E0 = [p for p in B if p[5] == 0][:4]
for p in E0:
    q = p[:5] + (0.5,)
    print(" ".join(map(str, p)), "| odd ending: last note b2 | dear", dear(p), dear(q))
