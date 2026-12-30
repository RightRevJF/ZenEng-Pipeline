"""Draw the tunes for RULE_humming_2.md, by its rule (written first). Twins (dear 7) only, so the climb's cost is the
same for all and the law is P(x | w) proportional to 2^(lambda * sum_t w_t * m_t), lambda = 1, with m_t the departure
of note t from the MEAN of the notes before it (m_1 = 0). Weights: six syllables, weak-strong (0 1 0 1 0 1); the bold
word adds 1. For each pair: three tunes drawn for lyric A's own weights ('refrain'), three for the average of three
verses hanging on A's place and on the two other strong places ('three-verse'), three for the bare metre ('bare').
Seed 20261230. For each tune the log2 ratio of its chance under A's law to that under B's is printed."""
import itertools, math, random
from statistics import mean
def dear(p): return sum(1 for i in range(6) for j in range(i + 1, 6) if p[j] > p[i])
tw = sorted(p for p in itertools.permutations(range(6)) if dear(p) == 7)
def m(p): return [0.0] + [abs(p[t] - mean(p[:t])) for t in range(1, 6)]
base = [0, 1, 0, 1, 0, 1]
def wts(f): w = base[:]; w[f - 1] += 1; return w
def law(w):
    a = [2 ** sum(x * y for x, y in zip(w, m(p))) for p in tw]; z = sum(a); return [x / z for x in a]
rng = random.Random(20261230)
s = lambda p: " ".join(map(str, p))
for k, (fa, fb) in enumerate([(2, 6), (4, 2), (6, 4), (2, 4)], 1):
    LA, LB = law(wts(fa)), law(wts(fb))
    others = [f for f in (2, 4, 6) if f != fa]
    three = [sum(c) / 3 for c in zip(wts(fa), wts(others[0]), wts(others[1]))]
    for name, L in (("refrain", LA), ("three-verse", law(three)), ("bare", law(base))):
        picks = rng.choices(range(len(tw)), weights=L, k=3)
        print(f"pair {k} (A on {fa}, B on {fb}) {name}: " + " | ".join(f"{s(tw[i])} (A:B {math.log2(LA[i]/LB[i]):+.2f})" for i in picks))
