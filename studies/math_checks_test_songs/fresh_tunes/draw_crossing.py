"""Draw the line for RULE_crossing.md, by its rule (written first): the first of A40's 101 B lines (dear 7) in order
that has the fourth of the key (height 3) in a place other than the first or last. That note is raised a semitone
(a sharp fourth, outside the key). It stays between its neighbours in height, so the line keeps dear 7."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(len(p)), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
p = next(q for q in B if 3 in q[1:5])
k = p.index(3); s = list(p); s[k] = 3.5
print("line:", " ".join(map(str, p)), "| strange note at place", k + 1, "| with it:", " ".join(map(str, s)), "| dear", dear(p), dear(s))
