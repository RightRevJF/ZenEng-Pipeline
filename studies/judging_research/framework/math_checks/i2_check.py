"""Judging research, 14 Dec 2026: checking I2's step 3 (test songs, studies/invariance/I2_what_the_notes_can_rank.md).

No song and no data are read. Simulated recordings only, at the arena's sizes as TRIED §4 gives them:
745 works, 1,713 hit recordings (here 522 works with 2 recordings and 223 with 3; 522+223 = 745,
1,044+669 = 1,713). Questions:
 1. Under I2's own model (recordings of a work exchangeable: Y = a_w + e), how far from 0 does the
    one-way ANOVA ICC wander when the true between-work share is 0? (Is -0.090 a plausible draw?)
 2. If one recording of each work differs systematically from the rest (the original against its
    covers, or an older against a newer record: Y = a_w + B*orig + e), what does the ANOVA ICC read,
    and how well can a measure that is a pure function of the work (the oracle g(w) = a_w) correlate
    with Y?
"""
import random
import statistics as st

SIZES = [2] * 522 + [3] * 223


def anova_icc(groups):
    N = sum(len(g) for g in groups)
    n = len(groups)
    grand = sum(sum(g) for g in groups) / N
    ssb = sum(len(g) * (sum(g) / len(g) - grand) ** 2 for g in groups)
    ssw = sum(sum((y - sum(g) / len(g)) ** 2 for y in g) for g in groups)
    msb, msw = ssb / (n - 1), ssw / (N - n)
    k0 = (N - sum(len(g) ** 2 for g in groups) / N) / (n - 1)
    return (msb - msw) / (msb + (k0 - 1) * msw)


def corr(x, y):
    mx, my = st.fmean(x), st.fmean(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    return sxy / (sxx * syy) ** 0.5 if sxx > 0 and syy > 0 else 0.0


def draw(var_a, B, rng, var_e=1.0):
    groups, gw, ys = [], [], []
    for k in SIZES:
        a = rng.gauss(0, var_a ** 0.5)
        g = [a + (B if j == 0 else 0.0) + rng.gauss(0, var_e ** 0.5) for j in range(k)]
        groups.append(g)
        gw += [a] * k
        ys += g
    return anova_icc(groups), corr(gw, ys) ** 2


def main():
    rng = random.Random(20261214)
    print("1. Exchangeable recordings, true between-work share 0 (var_a = 0, B = 0), 400 draws:")
    null = [draw(0.0, 0.0, rng)[0] for _ in range(400)]
    sd = st.pstdev(null)
    print(f"   ICC mean {st.fmean(null):+.4f}, sd {sd:.4f}; draws at or below -0.090: "
          f"{sum(x <= -0.090 for x in null)} of 400 (the estimate is {0.090 / sd:.1f} sd below 0)")
    print("2. One recording per work set apart by B (the original, or the older record), 100 draws each:")
    print("   var_a   B     true share var_a/varY   ANOVA ICC (mean)   oracle notes measure r^2 (mean)")
    for var_a in (0.0, 0.05, 0.10, 0.20):
        for B in (0.0, 1.0, 1.5, 2.0):
            res = [draw(var_a, B, rng) for _ in range(100)]
            p = 745 / 1713
            vy = var_a + 1.0 + B * B * p * (1 - p)
            print(f"   {var_a:4.2f}  {B:4.1f}   {var_a / vy:10.3f}             {st.fmean(r[0] for r in res):+8.3f}"
                  f"           {st.fmean(r[1] for r in res):8.3f}")


if __name__ == "__main__":
    main()
