"""IDENTITY 8.16: what the one piece of work would cost (formulas window, 17 Dec 2026). Arithmetic only.
Pairs of sound builds of one song; H hearers split at random into two halves; for each pair, do the two halves'
majorities agree? If a share theta of hearers prefer the same build of a pair, the halves agree with chance
m^2 + (1 - m)^2, m being the chance that a half's majority is on that side (ties split). With no margin it is 0.5.
How many pairs are needed for a one-sided sign test at 0.05 to find it four times in five?"""
from math import comb, sqrt


def majority(theta, h):
    p = 0.0
    for k in range(h + 1):
        b = comb(h, k) * theta ** k * (1 - theta) ** (h - k)
        p += b if 2 * k > h else 0.5 * b if 2 * k == h else 0.0
    return p


def pairs_needed(a):
    """normal approximation to the one-sided sign test at 0.05 with power 0.8 (exact counts would differ by a pair or two)"""
    if a <= 0.5:
        return None
    n = ((1.645 * 0.5 + 0.8416 * sqrt(a * (1 - a))) / (a - 0.5)) ** 2
    return int(n) + 1


if __name__ == "__main__":
    print(f"{'share of hearers who lean one way':>34s} {'hearers':>8s} {'halves agree':>13s} {'pairs needed':>13s}")
    for theta in (0.55, 0.6, 0.65, 0.7, 0.8):
        for H in (10, 20, 40):
            m = majority(theta, H // 2)
            a = m * m + (1 - m) * (1 - m)
            n = pairs_needed(a)
            print(f"{theta:34.2f} {H:8d} {a:13.3f} {str(n):>13s}")
