"""Draw the lines for RULE_glad_or_angry.md and RULE_rest_mid_line.md, by their rules (written first).
All lines are A40's 101 B lines (six heights 0..5, dear 7), taken in sorted order."""
from itertools import permutations, combinations
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
B = sorted(p for p in permutations(range(6)) if dear(p) == 7)
s = lambda p: " ".join(map(str, p))
# RULE_glad_or_angry: end high (last note 4 or 5) or low (0 or 1), with a last step of one or two only
H = [p for p in B if p[5] in (4, 5) and 1 <= p[5] - p[4] <= 2]
L = [p for p in B if p[5] in (0, 1) and 1 <= p[4] - p[5] <= 2]
print(f"glad_or_angry: end-high by a small step {len(H)}; end-low by a small step {len(L)}")
for p in H[:4]: print("  end-high", s(p))
for p in L[:4]: print("  end-low ", s(p))
# RULE_rest_mid_line, part (a): third note 4 or 5, last note 0 or 1
A = [p for p in B if p[2] in (4, 5) and p[5] in (0, 1)]
print(f"rest_mid_line (a): high third note, low end {len(A)}")
for p in A[:4]: print("  ", s(p), "  rest after the third note:", s(p[:3]), "-", s(p[3:]))
# part (b): k-th line ending on 5, then k-th line ending on 0, k = 1..4
E5 = [p for p in B if p[5] == 5]; E0 = [p for p in B if p[5] == 0]
print(f"rest_mid_line (b): lines ending on 5 {len(E5)}; ending on 0 {len(E0)}")
for k in range(4): print(f"  pair {k+1}:", s(E5[k]), "|", s(E0[k]))
