"""Hostile reading of THE_WALLS_AS_READINGS (first principles, mended 10:08, branch first-principles)
with codes' MENDS_the_walls_as_readings (to 10:25, branch codes). Judging research, 1 Jan 2027,
10:17 pass. The maintainer's question (08:20, II): would any reading, switched on, push every song
toward A A B A? Made-up plans only; no song opened. My own build of reading 6, from the page's words:
a plan is a string of line labels; a line's waits g(1), g(2), ... are the gaps between its
singings; s(j), what it weighs after its j-th singing, never grows (L2) and is the same for all lines;
carried = sum over lines and j of g(j) s(j). Reading 6 notices a plan if, for SOME such s, it carries
more forwards than backwards. Since carried is linear in s, it is enough to try s = 1 for j <= k, 0
after (k = 1, 2, ...): it notices iff some partial sum of the waits, summed over lines, is larger
forwards than backwards.

Forecasts, committed and pushed before the first run:
 W1  (reproduce) of the 15 plans of four lines it notices A B A A only; shares noticed at 4 to 10
     lines are 7, 13, 20, 27, 33, 38, 43 in 100 (codes' F1); at eight lines it leaves 2,779 of
     4,140 alone (first principles' forecast, "judged whole"); it notices V C V C C and V C V C B C C
     and leaves V C V C, V C V C B C, V V C V C and A A B A A A B A alone (codes' F2).
 W2  It is one-sided in A A B A's favour: of the plans with three singings of one line and one
     of another, it notices A B A A and spares its mirror A A B A; in general it spares a plan whose
     near returns come first. At six lines or more some plan is noticed BOTH ways round (its waits'
     partial sums cross), so "this way round" is not always one answer.
 W3  Switched on as a gate (a plan it notices is drawn again), it leaves the ends and strikes the
     middle: at eight lines the one-line loop and the plan with no return are both left alone,
     and the share noticed is highest at a middling number of different lines (3 to 5).
 W4  Gated, over plans drawn evenly, the survivors have FEWER different lines on average than the
     plans drawn (sameness), and A A B A's share among four-line verses rises only from 1/15 to 1/14.
 W5  Near copies (walls 5 and 9): on A A B A with the three A's exact it is silent; with one held
     note lifted in each later A (fix 962's way) it notices 2 pairs (the first A against each lifted
     one; the two lifted A's agree), and on a chorus A A A A so lifted, 3 (codes' F4); gated, the only
     A A B A it lets through with a changed return is one changed at two or more places.
"""
import itertools
from collections import defaultdict, Counter

def plans(n):
    """Restricted growth strings: every plan of n lines, lines named in order of first singing."""
    out = []
    def rec(p, m):
        if len(p) == n: out.append(tuple(p)); return
        for x in range(m + 1): rec(p + [x], max(m, x + 1) if x == m else m)
    rec([0], 1); return out

def waits(p):
    pos = defaultdict(list)
    for i, x in enumerate(p): pos[x].append(i)
    return [[b - a for a, b in zip(v, v[1:])] for v in pos.values()]

def G(p):
    """G(j) = sum over lines of the j-th wait."""
    w = waits(p); J = max((len(x) for x in w), default=0)
    return [sum(x[j] for x in w if len(x) > j) for j in range(J)]

def partial(v):
    s, out = 0, []
    for x in v: s += x; out.append(s)
    return out

def heavier_some(p, q):
    a, b = partial(G(p)), partial(G(q)); J = max(len(a), len(b))
    a += [a[-1] if a else 0] * (J - len(a)); b += [b[-1] if b else 0] * (J - len(b))
    return any(x > y for x, y in zip(a, b))

def notices(p): return heavier_some(p, tuple(reversed(p)))
def both_ways(p): return notices(p) and heavier_some(tuple(reversed(p)), p)

def lab(s):
    m = {}; return tuple(m.setdefault(c, len(m)) for c in s.replace(" ", ""))
name = lambda p: " ".join("ABCDEFGHIJ"[x] for x in p)

print("W1  reproduce")
four = plans(4); hit4 = [name(p) for p in four if notices(p)]
print(f"  four lines: {len(four)} plans; noticed: {hit4}")
shares = {}
for n in range(4, 11):
    ps = plans(n); k = sum(notices(p) for p in ps); shares[n] = (k, len(ps))
    print(f"  {n:2d} lines: {k:6d} of {len(ps):6d} noticed ({100*k/len(ps):.0f} in 100); left alone {len(ps)-k}")
cases = {"VCVCC": True, "VCVCBCC": True, "VCVC": False, "VCVCBC": False, "VVCVC": False, "AABAAABA": False}
ok_cases = True
for s, want in cases.items():
    got = notices(lab(s)); ok_cases &= got == want; print(f"  {s:10s} noticed: {got} (page: {want})")
W1 = hit4 == ["A B A A"] and [round(100 * k / t) for k, t in shares.values()] == [7, 13, 20, 27, 33, 38, 43] \
     and shares[8][1] - shares[8][0] == 2779 and ok_cases

print("W2  one-sided")
three_one = [p for p in four if Counter(p).most_common(1)[0][1] == 3]
for p in three_one: print(f"  {name(p)}: noticed {notices(p)}")
W2a = notices(lab("ABAA")) and not notices(lab("AABA"))
bw = {}
for n in range(4, 11):
    bw[n] = [p for p in plans(n) if both_ways(p)]
    print(f"  {n:2d} lines: noticed both ways round: {len(bw[n])}" + (f"  e.g. {name(bw[n][0])}" if bw[n] else ""))
W2 = W2a and all(len(bw[n]) == 0 for n in (4, 5)) and len(bw[6]) > 0

print("W3  gated, at eight lines: share noticed by number of different lines")
by_k = defaultdict(lambda: [0, 0])
for p in plans(8):
    k = len(set(p)); by_k[k][1] += 1; by_k[k][0] += notices(p)
for k in sorted(by_k): print(f"  {k} different lines: {by_k[k][0]:5d} of {by_k[k][1]:5d} noticed ({100*by_k[k][0]/by_k[k][1]:.0f} in 100)")
top = max(by_k, key=lambda k: by_k[k][0] / by_k[k][1])
W3 = by_k[1][0] == 0 and by_k[8][0] == 0 and 3 <= top <= 5

print("W4  gated, evenly drawn plans: sameness")
W4 = True
for n in (4, 6, 8, 10):
    ps = plans(n); kept = [p for p in ps if not notices(p)]
    a, b = sum(len(set(p)) for p in ps) / len(ps), sum(len(set(p)) for p in kept) / len(kept)
    print(f"  {n:2d} lines: mean different lines drawn {a:.3f}, kept {b:.3f}"); W4 &= b < a
kept4 = [p for p in four if not notices(p)]
print(f"  A A B A among four-line plans: 1/{len(four)} drawn, 1/{len(kept4)} kept")
W4 &= len(kept4) == 14

print("W5  near copies")
def diff(a, b): return sum(x != y for x, y in zip(a, b)) if len(a) == len(b) else None
Aline = (60, 62, 64, 65, 67, 65, 64, 62); held = 4                      # note 4 taken as the longest held
lift = lambda l: tuple(x + (2 if i == held else 0) for i, x in enumerate(l))
Bline = (67, 69, 71, 72, 71, 69, 67, 65)
exact = [Aline, Aline, Bline, Aline]; v962 = [Aline, lift(Aline), Bline, lift(Aline)]
def near_pairs(song, plan):
    return [(i, j) for i, j in itertools.combinations(range(len(song)), 2) if plan[i] == plan[j] and diff(song[i], song[j]) == 1]
plan = lab("AABA")
n0, n1 = len(near_pairs(exact, plan)), len(near_pairs(v962, plan))
two = [Aline, tuple(x + (2 if i in (held, 7) else 0) for i, x in enumerate(Aline)), Bline, Aline]
n2 = len(near_pairs(two, plan))
ch = [Aline] + [lift(Aline)] * 3; n3 = len(near_pairs(ch, lab("AAAA")))
print(f"  exact A A B A: {n0} near pairs; fix-962 A A B A: {n1}; a return changed at two places: {n2}; fix-962 chorus A A A A: {n3}")
print("  (codes' 10:25 mend asks, where the plan calls them one line, at how many places it came back changed, whatever the number: that one is not silent)")
W5 = n0 == 0 and n1 == 2 and n3 == 3 and n2 == 0

print()
for k, v in [("W1", W1), ("W2", W2), ("W3", W3), ("W4", W4), ("W5", W5)]: print(f"{k}: {'as forecast' if v else 'FORECAST FAILED'}")
