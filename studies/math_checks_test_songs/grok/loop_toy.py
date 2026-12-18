"""Grok's J (EQUATIONS.md section 2) on a one-stream toy, any alpha, beta > 0 and any increasing w: a two-state loop
between home and the far edge beats every other path of the same length. Test songs, 18 Dec. State = distance from
home 0..3; kernel = predict the state two steps back (a period-two memory, inside a horizon of tau); S = |x - x_hat|."""
import itertools, random
def J(xs, a=1.0, b=1.0, w=lambda u: 0.5 + u, lam=1.0, mu=1.0):
    N = len(xs) - 1; tot = disch = 0.0
    for t in range(1, N + 1):
        res = max(xs[t - 1] - xs[t], 0); disch += res
        S = abs(xs[t] - xs[t - 2]) if t >= 2 else 0
        tot += w(t / N) * (a * res - b * S)
    return tot - lam * xs[-1] + mu * disch
N = 12
loop = [0, 3] * (N // 2) + [0]
best = max(itertools.product(range(4), repeat=N - 1), key=lambda m: J([0, *m, 0]))
rng = random.Random(1); rand = [J([0, *[rng.randrange(4) for _ in range(N - 1)], 0]) for _ in range(2000)]
print("loop 0,3,0,3...:", round(J(loop), 3)); print("best of all 4^11 paths:", [0, *best, 0], round(J([0, *best, 0]), 3))
print("random paths: mean", round(sum(rand) / len(rand), 3), "max", round(max(rand), 3))
