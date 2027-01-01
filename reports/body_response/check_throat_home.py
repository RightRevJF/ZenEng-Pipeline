"""Arithmetic behind IDEA_the_throat_has_a_home.md (body's response, 1 January 2027). Made-up lines only; no song, nobody's data.
A note at height h costs a voice whose easy place is c:  B(h - c), B a bowl.  The singer may choose the key (L1)."""
import random
random.seed(7)
def best(heights, B, centres):
    # least cost over every key, the keys taken on a fine grid
    lo, hi = -9.0, 9.0; bestv = None
    for stage in range(3):
        n = 60; step = (hi - lo) / n
        vals = [(sum(B(h + lo + i*step - c) for h in heights for c in centres), lo + i*step) for i in range(n + 1)]
        v, k = min(vals); bestv = (v, k); lo, hi = k - step, k + step
    return bestv
def order(a, b, B, cs):
    x, y = best(a, B, cs)[0], best(b, B, cs)[0]
    return 0 if abs(x - y) < 1e-3 * max(x, y, 1) else (1 if x < y else -1)
def line(): return [random.randint(0, 5) for _ in range(6)]
bowls = {'flat-sided (size of the distance)': lambda d: abs(d), 'square': lambda d: d*d, 'steep (fourth power)': lambda d: d**4}
print('1. Does a company of twelve put two lines in the same order as one voice does?')
for s in (1, 2):
    cs = [random.gauss(0, s) for _ in range(12)]
    for name, B in bowls.items():
        same = n = 0
        for _ in range(250):
            a, b = line(), line(); one = order(a, b, B, [0.0]); many = order(a, b, B, cs)
            if one == 0: continue
            n += 1; same += (one == many)
        print(f'   voices apart by {s} steps, {name}: {100*same/n:.0f} in 100 of {n}')
print('2. Up costs twice what down costs: where does the line sit in its best key?')
B = lambda d: 2*d*d if d > 0 else d*d
low = eq = 0
for _ in range(300):
    a = line(); m = sum(a)/6
    if len(set(a)) == 1: continue
    k = best(a, B, [0.0])[1]; low += (m + k < -1e-6); eq += 1
print(f'   its average below the easy place in {low} of {eq}')
print('3. The lift: cost = spread inside the parts + p q L^2')
bad = 0
for _ in range(2000):
    v = [random.randint(0, 5) for _ in range(random.randint(3, 20))]; c = [random.randint(2, 9) for _ in range(random.randint(3, 20))]
    al = v + c; n = len(al); var = lambda x: sum((i - sum(x)/len(x))**2 for i in x)/len(x)
    p, q = len(v)/n, len(c)/n; L = sum(c)/len(c) - sum(v)/len(v)
    bad += abs(var(al) - (p*var(v) + q*var(c) + p*q*L*L)) > 1e-9
print('   exceptions in 2000:', bad)
