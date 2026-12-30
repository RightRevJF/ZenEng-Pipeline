"""For RULE_better_given_c's amendment (written before any run): place each line of its four pairs on one of six steps
of W (theta = 1, as ideas/w_vs_second_book.py), the 101 twins split into six steps of near-equal count, step 1 the
lowest W. So research vectors' scoring by steps (11:50) is fixed before anyone is asked."""
import itertools, math
n = 6
def dear(p): return sum(1 for i in range(n) for j in range(i + 1, n) if p[j] > p[i])
perms = sorted(itertools.permutations(range(n)))
q = 0.5; w = {p: q ** dear(p) for p in perms}; pre = {}
for p, v in w.items():
    for k in range(n + 1): pre[p[:k]] = pre.get(p[:k], 0) + v
def W(p):
    t = 0
    for k in range(n):
        left = [x for x in range(n) if x not in p[:k]]; pr = [pre[p[:k] + (x,)] / pre[p[:k]] for x in left]
        t += -sum(a * math.log2(a) for a in pr) * -math.log2(pre[p[:k] + (p[k],)] / pre[p[:k]])
    return -t
tw = sorted((p for p in perms if dear(p) == 7), key=W)
step = {p: 1 + (6 * i) // len(tw) for i, p in enumerate(tw)}
pairs = [((0,3,5,4,2,1),(0,4,3,5,2,1)), ((0,4,5,2,3,1),(0,5,2,4,3,1)), ((0,4,5,3,1,2),(0,5,3,4,1,2)), ((0,5,3,2,4,1),(2,3,5,0,4,1))]
s = lambda p: " ".join(map(str, p))
for a, b in pairs:
    print(f"{s(a)} (W {W(a):.2f}, step {step[a]}) | {s(b)} (W {W(b):.2f}, step {step[b]}) | {'same step' if step[a]==step[b] else 'steps apart: ' + str(abs(step[a]-step[b]))}")
