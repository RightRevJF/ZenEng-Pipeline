"""Page 2's figures. Made-up forms only (letters for lines). No song is read.
MOOD: at each join the song starts afresh with chance s; inside a mood, a fair hearer (theta) over K lines known beforehand. He works out where the joins were.
ECHO: the same s, theta, K and the same fade, but he never works it out: each line is priced by itself.
clash = log2 P_echo - log2 P_mood."""
import math, random, string, sys
from collections import defaultdict
from aot_page01_counts_copy import forms, times

def mood(x, s, th, K):
    n = len(x); al = th / K; f = [0.] * (n + 1); f[0] = 1.
    for j in range(1, n + 1):
        d = defaultdict(int); p = 1.
        for i in range(j - 1, -1, -1):
            c = x[i]; p *= (d[c] + al) / (j - 1 - i + th); d[c] += 1
            f[j] += f[i] * (s if i > 0 else 1) * (1 - s) ** (j - i - 1) * p
    return math.log2(f[n])

def echo(x, s, th, K):
    al = th / K; L = 0
    for t, c in enumerate(x):
        q = 0; n = 0
        for r in range(t + 1):
            if r and x[t - r] == c: n += 1
            q += (1 if t == 0 else s * (1 - s) ** r if r < t else (1 - s) ** t) * (n + al) / (r + th)
        L += math.log2(q)
    return L

def clash(x, s=.2, th=1, K=16): return echo(x, s, th, K) - mood(x, s, th, K)

if __name__ == '__main__':
    N = string.ascii_uppercase; fs = list(forms(8))
    P = ('AAAAAAAA', 'ABCABCAB', 'ABCDEFGH', 'AABBCCDD', 'AAAABBBB', 'AABA', 'ABAA', 'ABAC', 'ABCA', 'AABAAABA', 'ARBRCRDR', 'AABACADA')
    print('the cases', {x: round(clash(x), 2) for x in P})
    print('worst gap between a form and its reverse, MOOD: %.0e' % max(abs(mood(x, .2, 1, 16) - mood(x[::-1], .2, 1, 16)) for x in fs))
    print('MOOD forgets all the same: after A B C D he expects', {c: round(2 ** (mood('ABCD' + c, .2, 1, 16) - mood('ABCD', .2, 1, 16)), 3) for c in 'ABCDE'})
    print('arrow', {x: round(clash(x) - clash(x[::-1]), 2) for x in P})
    def never(x):
        g = [[b - a for a, b in zip(t, t[1:])] for t in times(x).values()]
        return all(all(b >= a for a, b in zip(h, h[1:])) for h in g) and any(any(b > a for a, b in zip(h, h[1:])) for h in g)
    nv = [x for x in fs if never(x)]; print('page 1 sign law under ECHO:', sum(clash(x) - clash(x[::-1]) > 1e-9 for x in nv), 'of', len(nv))
    for cfg in ((.2, 1, 16), (.1, 1, 16), (.2, 1, 8), (.2, 3, 16), (.1, .5, 16)):
        r = sorted(((round(clash(x, *cfg), 2), x) for x in fs), reverse=True)
        print(cfg, 'top of eight', r[:4], 'corners', [round(clash(x, *cfg), 2) for x in P[:5]])
    for n in (4, 5, 6, 7, 9): print('top of', n, sorted(((round(clash(x), 2), x) for x in forms(n)), reverse=True)[:3])
    random.seed(8); ref = clash('AABACADA')
    for k in (3, 8, 16):
        a = [clash(''.join(random.choice(N[:k]) for _ in range(8))) for _ in range(6000)]
        print('noise from', k, 'mean %.2f, above nothing %.2f, above A A B A C A D A %.4f' % (sum(a) / len(a), sum(v > 0 for v in a) / len(a), sum(v > ref + 1e-9 for v in a) / len(a)))
    for x in ('AABACADA', 'ARBRCRDR', 'AABACABA'):
        sh = [clash(''.join(random.sample(x, 8))) for _ in range(4000)]; print(x, 'above %.2f of its own shuffles' % (sum(v < clash(x) - 1e-9 for v in sh) / len(sh)))
    for nm, x in (('loop', 'A' * 24), ('round of 3', 'ABC' * 8), ('round of 4', 'ABCD' * 6), ('AABA six times', 'AABA' * 6), ('home and something new', ''.join('A' + N[i + 1] for i in range(12)))):
        print('with length,', nm, [round(clash(x[:n], .2, 1, 30), 1) for n in (4, 8, 16, 24)])
    def nxt(x):
        b = clash(x); return {c: round(clash(x + c) - b, 2) for c in sorted(set(x)) + ['Z']}
    print('next line (Z = new)', {x: nxt(x) for x in ('AAB', 'BBA', 'AABA', 'AABAC', 'AAAA')})
    for cfg in ((.2, 1), (.1, 1), (.1, .5), (.3, 2)):
        x = ''
        for i in range(12):
            o = sorted(set(x)) + [N[len(set(x))]]; x += max((round(clash(x + c, *cfg, 30), 9), -ord(c), c) for c in o)[2]
        print('line by line', cfg, x)
    w = -9  # loop and all-different, any setting
    for s in (.02, .1, .3, .6, .9):
        for th in (.1, 1, 10):
            for n in range(2, 17): w = max(w, clash('A' * n, s, th, 16), clash(N[:n], s, th, 16))
    print('loop and all different, greatest clash anywhere: %.1e' % w)
