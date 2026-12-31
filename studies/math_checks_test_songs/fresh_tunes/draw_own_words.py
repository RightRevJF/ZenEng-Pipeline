"""Draw the lines for RULE_own_words.md, by its rule (written first). Six-note orders of heights 0..5, sorted; rest = 0.
Q1..Q4 ('open'): the first four that end away from 0, have no 0 in their first three notes, and share no first three
notes with each other. A_i: the first order that opens with Q_i's first three notes and ends on 0. F4: the first order,
of the same dear count as A4, that ends on 0 and opens with three notes shared by no Q."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
P = sorted(permutations(range(6)))
Q = []
for p in P:
    if p[5] != 0 and 0 not in p[:3] and all(p[:3] != q[:3] for q in Q): Q.append(p)
    if len(Q) == 4: break
A = [next(p for p in P if p[:3] == q[:3] and p[5] == 0) for q in Q]
heads = {q[:3] for q in Q}
F4 = next(p for p in P if p[5] == 0 and dear(p) == dear(A[3]) and p[:3] not in heads and p not in A)
s = lambda p: " ".join(map(str, p))
for i in range(4): print(f"Q{i+1} {s(Q[i])} (dear {dear(Q[i])}) | A{i+1} {s(A[i])} (dear {dear(A[i])})")
print(f"F4 {s(F4)} (dear {dear(F4)})")
