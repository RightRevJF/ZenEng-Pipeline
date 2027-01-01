"""Hostile reading of arrow of time's plan (CHECK_the_body_response.md, section 5 (b),
as mended 31 Dec 18:00 and 19:00; branch arrow-of-time at a183d10d): "each line twice
running, then all of them back later", once "A A B B C C . A B C, and it alone".
Judging research, 1 Jan 2027, 02:17 pass. My own build; made-up letters only; no song opened.

Model as the page states it (and as arrow of time's own count C13 builds it):
each of k lines sung h times (h = 3 unless said); a first singing is worth 1; the
second singing is worth u(gap since the first); the third (and later) worth v(gap since
the one before); the song's worth is the sum.

Forecasts, written before the first run (this file is committed and pushed first):
 P1  C13 reproduces: u(g) = 1 + a*lam**g, v(g) = 1 - lam**g, a in {0, .05, .5},
     lam in {.3, .6, .9}: one winner, A A B B (C C (D D)) . A B (C (D)), k = 2, 3, 4.
 P2  "for any gain and any curve that levels off": with u non-increasing and v
     increasing and strictly concave, drawn at random, the plan is the unique winner
     every time (k = 3, 2000 draws; k = 4, 300 draws).
 P3  "if the first return tires even a little, the pairs are gone" is too wide: with
     the candidate law applied to both returns and the first return's tiring scaled by
     d (u = 1 - d*lam**g, v = 1 - lam**g), the plan survives up to some d* > 0 that
     depends on lam; at d = 1 (one law for both) the round wins.
 P4  forwards - backwards = sum over lines of (u - v)(g2) - (u - v)(g3), exactly,
     for every form; so with one law for both returns no form has an arrow.
 P5  deep reading's flat third: 1, 5, 36 winners for k = 2, 3, 4.
 P6  page 4's law (third worth 1/(1 + x), x = sum of lam**d over all earlier singings;
     second exempt, 1 + a*lam**g): the plan wins at lam .3 and .6, not at .9 (C14).
     If the second is not exempt (1/(1 + lam**g) + a*lam**g), the pairs go.
 P7  with four hearings a line (the fourth paid as the third), k = 3, the opening
     pairs stay and the close is longer; the plan is not "three hearings" specific.
"""
import itertools, random, math
import numpy as np

def forms(k, h):
    out = []
    def rec(s, cnt, used):
        if len(s) == k * h:
            out.append(tuple(s)); return
        for c in range(min(used + 1, k)):
            if cnt[c] < h:
                cnt[c] += 1; s.append(c)
                rec(s, cnt, max(used, c + 1))
                s.pop(); cnt[c] -= 1
    rec([], [0] * k, 0)
    return out

def gaps(f, k, h):
    pos = [[] for _ in range(k)]
    for i, c in enumerate(f): pos[c].append(i)
    return [[p[j + 1] - p[j] for p in pos] for j in range(h - 1)]  # gaps[j][line]

L = 'ABCDEFG'
def name(f): return ''.join(L[c] for c in f)
def plan(k, h=3):
    s = []
    for c in range(k): s += [c, c]
    for _ in range(h - 2): s += list(range(k))
    return tuple(s)
def rnd(k, h=3): return tuple(list(range(k)) * h)

FORMS = {}; GAPS = {}
def setup(k, h=3):
    if (k, h) not in FORMS:
        F = forms(k, h); FORMS[(k, h)] = F
        G = np.array([gaps(f, k, h) for f in F])  # (nforms, h-1, k)
        GAPS[(k, h)] = G
    return FORMS[(k, h)], GAPS[(k, h)]

def scores(k, u, v, h=3):
    F, G = setup(k, h)
    n = k * h + 1
    U = np.array([u(g) if g > 0 else 0 for g in range(n)]); V = np.array([v(g) if g > 0 else 0 for g in range(n)])
    s = U[G[:, 0, :]].sum(1)
    for j in range(1, h - 1): s = s + V[G[:, j, :]].sum(1)
    return s

def winners(k, u, v, h=3):
    F, _ = setup(k, h); s = scores(k, u, v, h); m = s.max()
    return [name(F[i]) for i in np.where(s > m - 1e-9)[0]]

print('forms: k=2', len(setup(2)[0]), ' k=3', len(setup(3)[0]), ' k=4', len(setup(4)[0]))

# P1
print('\nP1 C13 reproduced')
for k in (2, 3, 4):
    for a in (0, .05, .5):
        for lam in (.3, .6, .9):
            w = winners(k, lambda g: 1 + a * lam ** g, lambda g: 1 - lam ** g)
            print(' k', k, 'a', a, 'lam', lam, w[:3], len(w), 'plan' if w == [name(plan(k))] else 'NOT PLAN')

# P2
print('\nP2 random u non-increasing, v increasing strictly concave')
random.seed(1)
for k, N in ((3, 2000), (4, 300)):
    bad = 0; ex = None; n = 3 * k
    for _ in range(N):
        du = sorted([random.random() ** random.choice((1, 3)) for _ in range(n)], reverse=True)
        uvals = [random.uniform(0, 2) * du[0]] + [0] * (n - 1)
        # non-increasing u: start high, subtract non-negative steps
        start = random.uniform(0, 2); steps = [random.random() * random.choice((0, 0.1, 1)) for _ in range(n)]
        uu = [start]
        for t in steps[:n - 1]: uu.append(uu[-1] - t)
        inc = sorted([random.random() ** random.choice((1, 2, 4)) + 1e-6 for _ in range(n)], reverse=True)
        scale = random.choice((0.01, 0.1, 1, 10))
        vv = list(np.cumsum([x * scale for x in inc]))
        w = winners(k, lambda g: uu[g - 1], lambda g: vv[g - 1])
        if w != [name(plan(k))]: bad += 1; ex = (w[:3], round(start, 2))
    print(' k', k, 'draws', N, 'not the plan alone:', bad, ex or '')

# P3
print('\nP3 the first return tires by d times the later law: u = 1 - d*lam**g, v = 1 - lam**g')
print(" research vectors' F4b reproduced:", winners(3, lambda g: 0.95 if g == 1 else 1 / (g - 1) ** .1, lambda g: 1 - .6 ** g)[:3])
for k in (2, 3, 4):
    for lam in (.3, .6, .9):
        lo, hi = 0.0, 1.0
        if winners(k, lambda g: 1 - hi * lam ** g, lambda g: 1 - lam ** g) == [name(plan(k))]:
            print(' k', k, 'lam', lam, 'plan holds even at d = 1'); continue
        for _ in range(30):
            mid = (lo + hi) / 2
            if winners(k, lambda g: 1 - mid * lam ** g, lambda g: 1 - lam ** g) == [name(plan(k))]: lo = mid
            else: hi = mid
        w1 = winners(k, lambda g: 1 - lam ** g, lambda g: 1 - lam ** g)
        wj = winners(k, lambda g: 1 - (hi + 1e-3) * lam ** g, lambda g: 1 - lam ** g)
        print(' k', k, 'lam', lam, 'd* = %.3f' % lo, '(u(1) = %.3f of u(oo))' % (1 - lo * lam), 'just past:', wj[:2], ' at d=1:', w1[:2], len(w1))
# the same in the shape research vectors used: u(1)=1-e, u(g>=2)=1, v = c*(1-lam**g)
print(' u(1) = 1 - e, u(g >= 2) = 1; v = c(1 - lam**g): largest e that keeps the plan')
for k in (3,):
    for lam in (.3, .6, .9):
        row = []
        for c in (0.1, 1, 10):
            lo, hi = 0.0, 5.0
            for _ in range(30):
                mid = (lo + hi) / 2
                if winners(k, lambda g: 1 - mid if g == 1 else 1, lambda g: c * (1 - lam ** g)) == [name(plan(k))]: lo = mid
                else: hi = mid
            row.append((c, round(lo, 4)))
        print('  k', k, 'lam', lam, row)

# P4
print('\nP4 the arrow identity')
random.seed(2); worst = 0
F, G = setup(3)
for _ in range(200):
    uu = [random.uniform(-1, 2) for _ in range(9)]; vv = [random.uniform(-1, 2) for _ in range(9)]
    u = lambda g: uu[g - 1]; v = lambda g: vv[g - 1]
    f = random.choice(F); b = f[::-1]
    def w(s):
        g = gaps(s, 3, 3); return sum(u(x) for x in g[0]) + sum(v(x) for x in g[1])
    g = gaps(f, 3, 3)
    pred = sum(u(g[0][i]) - v(g[0][i]) - u(g[1][i]) + v(g[1][i]) for i in range(3))
    worst = max(worst, abs((w(f) - w(b)) - pred))
print(' largest miss over 200 random forms and laws:', worst)

# P5
print('\nP5 flat third (second 1 at once else 0; third 1 if gap >= 2 else 0)')
for k in (2, 3, 4):
    print(' k', k, len(winners(k, lambda g: 1 if g == 1 else 0, lambda g: 1 if g >= 2 else 0)), 'winners')

# P6 page 4's law: needs all earlier singings, so score directly
print("\nP6 page 4's law (tiredness adds up over all earlier singings)")
def val4(f, lam, a, exempt=True):
    pos = {}; t = 0
    for i, c in enumerate(f):
        P = pos.setdefault(c, []); x = sum(lam ** (i - j) for j in P)
        if not P: t += 1
        elif len(P) == 1: t += (1 + a * lam ** (i - P[-1])) if exempt else (1 / (1 + x) + a * lam ** (i - P[-1]))
        else: t += 1 / (1 + x)
        P.append(i)
    return t
for k in (2, 3):
    F, _ = setup(k)
    for exempt in (True, False):
        for a in (0, .5):
            for lam in (.3, .6, .9):
                vals = [val4(f, lam, a, exempt) for f in F]; m = max(vals)
                w = [name(F[i]) for i, x in enumerate(vals) if x > m - 1e-12]
                print(' k', k, 'second exempt' if exempt else 'second tires', 'a', a, 'lam', lam, w[:2], len(w))

# P7 four hearings
print('\nP7 four hearings a line, the fourth paid as the third')
for k in (2, 3):
    for lam in (.3, .6, .9):
        w = winners(k, lambda g: 1 + .05 * lam ** g, lambda g: 1 - lam ** g, h=4)
        print(' k', k, 'lam', lam, w[:3], len(w))

# P8 how far the plan beats the round, per line, as lines are added (C13 law, a = .05)
print('\nP8 plan minus round, per line, C13 law a = .05')
def direct(f, k, u, v):
    g = gaps(f, k, 3); return sum(u(x) for x in g[0]) + sum(v(x) for x in g[1])
for lam in (.3, .6, .9):
    row = []
    for k in (2, 3, 4, 6, 8, 12):
        u = lambda g: 1 + .05 * lam ** g; v = lambda g: 1 - lam ** g
        row.append((k, round((direct(plan(k), k, u, v) - direct(rnd(k), k, u, v)) / k, 4)))
    print(' lam', lam, row)
