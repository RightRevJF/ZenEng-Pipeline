"""Hostile reading of A56 (first principles' CANDIDATE_18_who_sings_it, mended 20:58 and
1 Jan 00:57; branch first-principles). Judging research, 1 Jan 2027, 02:17 pass.
My own build of the page's own model (who_sings_it.py): a line is an order of six notes;
its effort e is its count of 'dear pairs' (rising pairs, 0..15); the line is drawn so as to
maximise M * H(p) - theta * sigma * E_p[e] (H in nats, sigma = voices x singings), which gives
p(line) proportional to exp(-theta * sigma / M * e): S'(e) = theta * sigma / M.

Forecasts, committed and pushed before the first run:
 Q1  the page's figures reproduce: 2.3 (all sing, once, price 1), 7.1 (one of twenty, once),
     6.4 (one of twenty, three times), 0.3 (all, three times); and the top is 7.5 = 15/2.
 Q2  at the free end (theta*sigma/M -> 0) the line is drawn evenly from all 720 orders:
     H = ln 720 (9.49 bits). So in this model 'dear' at its limit is noise.
 Q3  with the page's own roof put into the sum (point 4: a hearer takes in at most c at a
     hearing, so a line heard r times tells him at most r*c), the sign turns for small c:
     the solo line sung three times comes out DEARER than the solo line sung once, at
     M = 20, theta = 1, for every c below some c* that I do not yet know.
 Q4  M - 1 for M (arrow of time's mend) moves no figure by more than 0.1 at M = 20.
"""
import itertools, math
from collections import Counter

W = Counter(sum(1 for i, j in itertools.combinations(range(6), 2) if l[i] < l[j]) for l in itertools.permutations(range(6)))

def gibbs(t):
    z = sum(w * math.exp(-t * e) for e, w in W.items())
    mean = sum(e * w * math.exp(-t * e) for e, w in W.items()) / z
    H = math.log(z) + t * mean  # nats
    return mean, H

def best(theta, n, r, M, c=None):
    """mean dear pairs and H (nats) of the chosen line, with an optional roof: told at most r*c."""
    t = theta * n * r / M
    mean, H = gibbs(t)
    if c is None or H <= r * c:
        return mean, H
    # roof binds: the cheapest draw that still tells r*c: raise t until H = r*c
    lo, hi = t, 200.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if gibbs(mid)[1] > r * c: lo = mid
        else: hi = mid
    return gibbs(hi)

print('Q1 dear pairs, price 1, M = 20')
for lab, n, r in (('all, once', 20, 1), ('one, once', 1, 1), ('one, three times', 1, 3), ('all, three times', 20, 3)):
    print('  %-18s %.1f' % (lab, best(1, n, r, 20)[0]))
print('  top (t = 0): %.2f' % gibbs(0)[0])

print('Q2 the free end')
for M in (20, 200, 2000, 20000):
    m, H = best(1, 1, 1, M)
    print('  one sings once before %5d: dear pairs %.2f, H %.2f nats = %.2f bits (all 720 evenly: %.2f bits)' % (M, m, H, H / math.log(2), math.log2(720)))

print('Q3 the roof put in: M = 20, theta = 1; solo once against solo three times')
cstar = None
for c10 in range(1, 100):
    c = c10 / 10
    m1, H1 = best(1, 1, 1, 20, c); m3, H3 = best(1, 1, 3, 20, c)
    if c10 in (2, 5, 10, 15, 20, 25, 30, 40, 60, 80) or (cstar is None and m3 <= m1):
        print('  c = %.1f nats (%.2f bits): once %.2f pairs, H %.2f; three times %.2f pairs, H %.2f; %s' % (c, c / math.log(2), m1, H1, m3, H3, 'three times DEARER' if m3 > m1 + 1e-9 else 'once dearer or equal'))
    if cstar is None and m3 <= m1 + 1e-9: cstar = c
print('  the sign turns back (once dearer again) from c = %s nats' % cstar)
print('  and the joined line: all, once, with the roof at c = 1 nat: %.2f pairs; all, three times: %.2f' % (best(1, 20, 1, 20, 1)[0], best(1, 20, 3, 20, 1)[0]))
print('  verse solo once against joined refrain three times, c = 1 nat: %.2f against %.2f' % (best(1, 1, 1, 20, 1)[0], best(1, 20, 3, 20, 1)[0]))

print('Q4 M - 1 for M, at M = 20')
for lab, n, r in (('all, once', 20, 1), ('one, once', 1, 1), ('one, three times', 1, 3), ('all, three times', 20, 3)):
    a = best(1, n, r, 20)[0]; b = best(1, n, r, 19)[0]
    print('  %-18s M %.2f   M-1 %.2f' % (lab, a, b))
