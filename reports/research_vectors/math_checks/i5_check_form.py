import itertools, random
random.seed(7)
found = None
for _ in range(20000):
    n = 4
    S = [random.choice([0, 1, 2, 3]) for _ in range(n)]
    T = [random.choice([0, 0.17, 0.35, 0.6]) for _ in range(n)]
    a, b = list(T), random.sample(T, n)
    f1 = lambda X: sum(s * t for s, t in zip(S, X))
    f2 = lambda X: sum(s * t * t for s, t in zip(S, X))
    if (f1(a) - f1(b)) * (f2(a) - f2(b)) < -1e-9:
        found = (S, a, b, f1(a), f1(b), f2(a), f2(b)); break
print(found)
