import itertools, random
random.seed(5)
def co(S, T): return sum(a*b for a, b in zip(S, T))
ok_e = ok_ord = ok_bound = 0; trials = 200
for _ in range(trials):
    n = random.randint(4, 7)
    S = [random.choice([0, 0, 1, 1, 2, 3]) for _ in range(n)]
    T = [random.choice([0, 0, 0.17, 0.35, 0.6, 0.66]) for _ in range(n)]
    perms = list(itertools.permutations(T))
    E = sum(S) * sum(T) / n
    ok_e += abs(sum(co(S, p) for p in perms) / len(perms) - E) < 1e-9
    # two settings with the same words and the same tonal total: CO and CO-E order alike (E identical)
    T2 = list(random.choice(perms))
    ok_ord += (co(S, T) < co(S, T2)) == (co(S, T) - E < co(S, T2) - sum(S) * sum(T2) / n)
    # rearrangement bound: the minimum over reorderings pairs the costliest words with the lowest T
    lo = sum(a * b for a, b in zip(sorted(S), sorted(T, reverse=True)))
    ok_bound += abs(min(co(S, p) for p in perms) - lo) < 1e-9
print(f"E is the exact mean over reorderings: {ok_e}/{trials}")
print(f"same words, same tonal multiset: CO and CO-E order alike: {ok_ord}/{trials}")
print(f"rearrangement bound (sorted opposite) equals the minimum over reorderings: {ok_bound}/{trials}")
# equal total but different multiset: E same, so ordering still alike
S = [3, 0, 1, 0]; Ta = [0.3, 0.3, 0, 0]; Tb = [0, 0.6, 0, 0]
print("equal total, different multiset: CO", co(S, Ta), co(S, Tb), "E", sum(S)*sum(Ta)/4, sum(S)*sum(Tb)/4)
