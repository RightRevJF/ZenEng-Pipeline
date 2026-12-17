"""Does Q hold a copy against a change? (formulas window, 17 Dec 2026; the solver's own songs only.)

The clone test read form at 0.00 on Q: a blind climb, changing one note of one line at a time, lets every copy
dissolve. That reading stands. This check asks a narrower thing the clone test cannot: when a change to ONE copy of
a section raises Q, does the SAME change made in EVERY copy of that section raise it more?
If yes, the best song under Q keeps its copies alike, and what dissolved them was that the climb could only change
one at a time. If no, Q itself prefers the copies to drift apart.

For each of 30 written songs (A B A B C B), 400 random changes of one note's pitch (by one or two scale steps) in a
section that is sung more than once; each is made (a) in one copy only, (b) in every copy.

WHAT I EXPECT, written before the run:
  Of the changes that raise Q when made in one copy, the same change in every copy raises Q MORE in at least 0.7.
  Of all changes, "every copy" reads at or above "one copy" in at least 0.6.
  A change made in one copy only lowers Q more often than not (the copies were written to the field).
"""
import random
import numpy as np
import equations as E

if __name__ == "__main__":
    rng = random.Random(77)
    up_one = up_both_more = n_all = both_ge = lower_one = 0
    gain_one, gain_all = [], []
    for i in range(30):
        s = E.write("ABABCB", 7000 + i, key=i % 5)
        q0 = E.Q(s)
        for _ in range(400):
            kind = rng.choice("AB")
            idx = [k for k, sec in enumerate(s["sections"]) if sec["kind"] == kind]
            l = rng.randrange(len(s["sections"][idx[0]]["lines"]))
            j = rng.randrange(len(s["sections"][idx[0]]["lines"][l]))
            d, m = s["sections"][idx[0]]["lines"][l][j]
            step = rng.choice((-2, -1, 1, 2))
            deg = E._degree(m, s["key"]) + step
            m2 = 60 + s["key"] + 12 * ((m - 60 - s["key"]) // 12 + deg // 7) + E.SCALE[deg % 7]
            which = rng.choice(idx)

            def changed(targets):
                t = {**s, "sections": [dict(sec, lines=[list(x) for x in sec["lines"]]) for sec in s["sections"]]}
                for k in targets:
                    t["sections"][k]["lines"][l][j] = (d, m2)
                return E.Q(t)
            a, b = changed([which]) - q0, changed(idx) - q0
            n_all += 1
            lower_one += a < 0
            both_ge += b >= a
            if a > 0:
                up_one += 1; up_both_more += b > a
                gain_one.append(a); gain_all.append(b)
    print(f"{n_all} changes on 30 written songs (A B A B C B):")
    print(f"  a change in one copy only lowers Q on {lower_one / n_all:.2f} of them; raises it on {up_one / n_all:.2f}")
    print(f"  of the {up_one} that raise Q in one copy, the same change in every copy raises it more on {up_both_more / max(up_one, 1):.2f}"
          f"  (mean gain {np.mean(gain_one):.4f} in one copy, {np.mean(gain_all):.4f} in every copy)")
    print(f"  of all changes, 'every copy' reads at or above 'one copy' on {both_ge / n_all:.2f}")
