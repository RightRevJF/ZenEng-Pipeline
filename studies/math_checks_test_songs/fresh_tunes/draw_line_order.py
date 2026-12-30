"""Draw the lines for RULE_line_order.md, by its rule (written first). All are six-note orders of heights 0..5.
Part 1: the first order, in sorted order, of each dear count 3, 5, 7 and 9.
Part 2: W's best and worst twin of dear 7 (theta = 1, as studies/math_checks_test_songs/ideas/w_vs_second_book.py).
Part 3: the first two dear-7 lines in sorted order: the line, and its change."""
import itertools, math
n = 6
def dear(p): return sum(1 for i in range(n) for j in range(i + 1, n) if p[j] > p[i])
perms = sorted(itertools.permutations(range(n)))
s = lambda p: " ".join(map(str, p))
one = [next(p for p in perms if dear(p) == d) for d in (3, 5, 7, 9)]
print("part 1, rising:", " | ".join(s(p) for p in one)); print("part 1, falling:", " | ".join(s(p) for p in one[::-1]))
q = 0.5; w = {p: q ** dear(p) for p in perms}; pre = {}
for p, v in w.items():
    for k in range(n + 1): pre[p[:k]] = pre.get(p[:k], 0) + v
def W(p):
    t = 0
    for k in range(n):
        left = [x for x in range(n) if x not in p[:k]]; pr = [pre[p[:k] + (x,)] / pre[p[:k]] for x in left]
        t += -sum(a * math.log2(a) for a in pr) * -math.log2(pre[p[:k] + (p[k],)] / pre[p[:k]])
    return -t
tw = [p for p in perms if dear(p) == 7]
b = max(tw, key=W); wo = min(tw, key=W)
print(f"part 2, W-best: {s(b)} (W {W(b):.3f}); W-worst: {s(wo)} (W {W(wo):.3f})")
print(f"part 3, line: {s(tw[0])}; change: {s(tw[1])}")
