import math, random, itertools
from collections import defaultdict
def times(x):
    d=defaultdict(list)
    for i,c in enumerate(x): d[c].append(i)
    return d
def arrow(x,phi):
    s=0
    for c,t in times(x).items():
        n=len(t)
        for j in range(1,n): s+=math.log2(sum(phi(t[j]-t[k]) for k in range(j)))
        for j in range(n-1): s-=math.log2(sum(phi(t[k]-t[j]) for k in range(j+1,n)))
    return s
def logP(x,phi,theta=1.0):
    s=0
    for i,c in enumerate(x):
        past=[(x[k],phi(i-k)) for k in range(i)]
        tot=sum(w for _,w in past)+theta
        own=sum(w for y,w in past if y==c)
        s+=math.log2((own if own>0 else theta)/tot)
    return s
def forms(n):
    def rec(p,m):
        if len(p)==n: yield ''.join(p); return
        for k in range(m+1): yield from rec(p+[chr(65+k)],max(m,k+1))
    yield from rec([],0)
def canon(x):
    m={};r=[]
    for c in x:
        if c not in m: m[c]=chr(65+len(m))
        r.append(m[c])
    return ''.join(r)
PHIS={'1/age':lambda a:1/a,'1/sqrt':lambda a:a**-.5,'1/age^2':lambda a:a**-2.0,'half each line':lambda a:.5**a,'0.8 each':lambda a:.8**a,'0.95 each':lambda a:.95**a,'no fade':lambda a:1.0}

if __name__ == '__main__':
    # Page 1's figures. Made-up forms only (letters for lines). No song is read.
    P = PHIS['1/age']
    print('section 4:', {x: round(arrow(x, P), 2) for x in ('AAAAAAAA', 'ABCABCAB', 'AABA', 'ABAA', 'ABAC', 'ABABCBB')})
    print('short form = full ratio, worst gap:', max(abs(arrow(x, P) - logP(x, P, .7) + logP(x[::-1], P, .7)) for x in forms(7)))
    for name, phi in PHIS.items():
        print('forms of four,', name, [(x, round(arrow(x, phi), 3)) for x in forms(4) if abs(arrow(x, phi)) > 1e-9])
    for n in (6, 8, 9):
        r = sorted(((round(arrow(x, P), 3), x) for x in forms(n)), reverse=True)
        print('top of', len(r), 'forms of', n, r[:3], 'no arrow:', sum(v == 0 for v, _ in r))
    random.seed(1)
    a = [arrow(''.join(random.choice('ABC') for _ in range(8)), P) for _ in range(20000)]
    print('noise: mean %.3f, spread %.2f' % (sum(a) / len(a), (sum(v * v for v in a) / len(a)) ** .5))
    fs = list(forms(8)); p = [2 ** logP(x, P) for x in fs]
    print("his own songs: mean arrow %.3f, mean of 1/2^arrow %.6f" % (sum(q * arrow(x, P) for q, x in zip(p, fs)), sum(q * 2 ** -arrow(x, P) for q, x in zip(p, fs))))
    bad = 0
    for _ in range(20000):  # the law, for any falling fade
        n = random.randint(3, 6); g = sorted(random.randint(1, 6) for _ in range(n - 1)); t = [0]
        for d in g: t.append(t[-1] + d)
        v = sorted((random.random() ** random.choice((1, 3, 8)) for _ in range(t[-1] + 1)), reverse=True)
        s = sum(math.log2(sum(v[t[j] - t[k] - 1] for k in range(j))) for j in range(1, n))
        s -= sum(math.log2(sum(v[t[k] - t[j] - 1] for k in range(j + 1, n))) for j in range(n - 1))
        bad += s < -1e-9
    print('gaps never shrink, any fade: against the law', bad, 'of 20000')
    def lean(x, phi, s, theta=1.0):  # chance in proportion to (what is laid by) to the power s; s = 1 is fair
        r = 0
        for i, c in enumerate(x):
            d = defaultdict(float)
            for k in range(i): d[x[k]] += phi(i - k)
            r += math.log2((d[c] ** s if c in d else theta) / (sum(v ** s for v in d.values()) + theta))
        return r
    for name in ('1/age', '1/sqrt', 'half each line', '0.8 each'):
        print('leaning,', name, [(s, round(lean('AABA', PHIS[name], s) - lean('ABAA', PHIS[name], s), 2)) for s in (.5, 1, 1.5, 2, 3)])

    def muse(x, b, phi):  # the Muse's leaning of 19 Dec with its closes taken out: chance goes as e^(b * return), over the song's own lines
        L = sorted(set(x)); r = 0
        for i, c in enumerate(x):
            w = {y: math.exp(b * sum(phi(i - k) for k in range(i) if x[k] == y)) for y in L}
            r += math.log2(w[c] / sum(w.values()))
        return r
    for b in (.1, .5, 1, 2, 5):
        print("the Muse's leaning, closes out, sharpness", b, 'A A B A:', round(muse('AABA', b, lambda a: (a + 1) ** -.5) - muse('ABAA', b, lambda a: (a + 1) ** -.5), 3), 'with no fade', round(muse('AABA', b, lambda a: 1) - muse('ABAA', b, lambda a: 1), 3))
    def steep(x, b, phi, theta=1.0):
        r = 0
        for i, c in enumerate(x):
            d = defaultdict(float)
            for k in range(i): d[x[k]] += phi(i - k)
            r += math.log2((math.exp(b * d[c]) if c in d else theta) / (sum(math.exp(b * v) for v in d.values()) + theta))
        return r
    for name in ('1/age', '1/sqrt', 'half each line', '0.8 each'):
        print('steep leaning e^3,', name, round(steep('AABA', 3, PHIS[name]) - steep('ABAA', 3, PHIS[name]), 2), ' power 4:', round(lean('AABA', PHIS[name], 4) - lean('ABAA', PHIS[name], 4), 2))
    def cliff(x, m, theta=1.0):  # counts the last m lines alike; anything older is new to him
        r = 0
        for i, c in enumerate(x):
            h = x[max(0, i - m):i]; r += math.log2((h.count(c) or theta) / (len(h) + theta))
        return r
    print('a cliff: largest arrow on the forms of seven', max(abs(cliff(x, m) - cliff(x[::-1], m)) for m in (1, 2, 3, 4) for x in forms(7)))
