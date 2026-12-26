"""What comes back (IDEA_what_comes_back.md). Formulas window, 26 Dec 2026. MADE-UP tunes only; no song, no instrument.
It only calls three_parts.py. For twelve plans it sets the three parts of the whole song beside three plain counts of
the plan itself:  K1 = kinds of line that come back at least once;  R = returns (lines that are not a kind's first);
K0 = kinds that never come back.  Every line is new at about 29 bits (seven notes).
Run: python3 what_comes_back.py
"""
import random, statistics as st
import three_parts as T
if __name__ == "__main__":
    md = st.median
    plans = ("ABCDEFGH", "AAAAAAAA", "ABACADAE", "ABACABAD", "ABCDEFEF", "ABCDABCE", "ABCDABEE", "AABACADD", "ABABACAC", "AABBCCDD", "ABABCDCD", "ABCDABCD")
    print("plan      | kinds that come back, returns, kinds that never do | understood, spared, left (bits) | a line's price | understood / (kinds that come back), spared / returns, left / (kinds that never do)")
    xs = []
    for plan in plans:
        k1 = sum(1 for k in set(plan) if plan.count(k) > 1); r = len(plan) - len(set(plan)); k0 = sum(1 for k in set(plan) if plan.count(k) == 1)
        W = [T.split(T.parts(T.song(random.Random(900 + s), plan))) for s in range(20)]
        new, sp, un, le = (md([w[i] for w in W]) for i in range(4)); line = new / 8
        print("%-9s | %d, %d, %d | %6.1f %6.1f %6.1f | %.1f | %s %s %s" % (plan, k1, r, k0, un, sp, le, line, ("%.1f" % (un / k1)) if k1 else "  - ", ("%.1f" % (sp / r)) if r else "  - ", ("%.1f" % (le / k0)) if k0 else "  - "))
        xs.append((k1, r, k0, un, sp, le, line))
    # how well the three plain counts give the three parts, at one price a line
    for nm, a, b in (("understood against kinds that come back", 0, 3), ("spared against returns", 1, 4), ("left against kinds that never come back", 2, 5)):
        n = len(xs); mx = sum(x[a] for x in xs) / n; my = sum(x[b] for x in xs) / n
        cov = sum((x[a] - mx) * (x[b] - my) for x in xs); vx = sum((x[a] - mx) ** 2 for x in xs); vy = sum((x[b] - my) ** 2 for x in xs)
        print("%s: slope %.1f bits each; correlation %.3f" % (nm, cov / vx, cov / (vx * vy) ** 0.5))
