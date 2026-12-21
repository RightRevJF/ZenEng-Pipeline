# The maintainer's check of the Muse's hand arithmetic for IDEA_arrow.md (addition of 19-20 Dec), 21 Dec 2026.
# Lines A, B open (c = 0), R the refrain (c = 1); similarity 1 for the same line; lines of 4 s; the set's fade (t/H + 1)^(-1/2), H = 4 s.
import math, itertools
fade = lambda a: (a + 1) ** -0.5
c = {'A': 0, 'B': 0, 'R': 1}
def score(y, h, inter=True):
    n = len(h); r = sum((z == y) * fade(n - i) for i, z in enumerate(h)); O = 0
    for i, z in enumerate(h):
        w = (1 - c[z]) * fade(n - i)
        for t in h[i + 1:]: w *= (1 - c[t])
        O += w
    return r + c[y] * (1 + (O if inter else 0))
def logP(x, beta=1, inter=True):
    lp = 0; alts = sorted(set(x))
    for k, y in enumerate(x):
        s = {a: score(a, x[:k], inter) for a in alts}; lp += beta * s[y] - math.log(sum(math.exp(beta * v) for v in s.values()))
    return lp
A = lambda x, **k: logP(x, **k) - logP(x[::-1], **k)
for x in ('ABRABR', 'RBARBA', 'BBRAAR', 'ABABRR'):
    print(x, [round(score(y, x[:k]), 2) for k, y in enumerate(x)], 'log P %.2f' % logP(x), 'A %.2f' % A(x), 'A without the interaction %.2f' % A(x, inter=False))
perms = sorted({''.join(p) for p in itertools.permutations('ABRABR')}); f = A('ABRABR')
print('orders of the same six lines whose arrow exceeds the verse order: %d of %d' % (sum(A(p) > f + 1e-9 for p in perms), len(perms)))
print('largest arrows:', [(p, round(A(p), 2)) for p in sorted(perms, key=lambda p: -A(p))[:6]])
