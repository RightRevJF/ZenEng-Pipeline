"""FORMULAS v9: after the dose form's kill. What forced its sign, and what P says with the singers in.
Made-up values only; no song is read; the 10:28 rows are not used.   python3 reports/formulas/code/formulas_v9.py
"""
import math
import numpy as np

rng = np.random.default_rng(20261216)


def spearman(x, y):
    rx, ry = np.argsort(np.argsort(x)), np.argsort(np.argsort(y))
    if np.std(rx) == 0 or np.std(ry) == 0:
        return 0.0
    return float(np.corrcoef(rx, ry)[0, 1])


print("1. Under section 8's three choices (one giver-back for every line; hearings the only protection; the returned")
print("   line itself carries the identity), a line's best identity is where d/dI [I phi(L h / I)] = 0, that is")
print("   phi(r) = r phi'(r) at r = L h / I. If that has a root x*, then I* = L h / x*: RISING in h. If it has none")
print("   (a concave phi), I* is the ceiling at every h: NO relation. A fall is not possible for any rising phi.")
L = 8
for name, phi in (("1 - exp(-x)", lambda x: 1 - math.exp(-x)), ("x/(1+x)", lambda x: x / (1 + x)),
                  ("logistic knee 1.0", lambda x: 1 / (1 + math.exp(-4 * (x - 1.0))) - 1 / (1 + math.exp(4.0))),
                  ("logistic knee 2.5", lambda x: 1 / (1 + math.exp(-2 * (x - 2.5))) - 1 / (1 + math.exp(5.0))),
                  ("x^3/(1+x^3)", lambda x: x ** 3 / (1 + x ** 3))):
    best = []
    for h in (1, 2, 3, 4, 6, 8):
        Is = np.linspace(L * 1.5, L * 5.0, 1500)
        best.append(Is[int(np.argmax([I * phi(L * h / I) for I in Is]))] / L)
    falls = any(b < a - 1e-9 for a, b in zip(best, best[1:]))
    print(f"   {name:18s}: bits a note at h = 1, 2, 3, 4, 6, 8: " + " ".join(f"{b:4.2f}" for b in best) + ("   FALLS" if falls else "   never falls"))
print("   So the bench's fall refutes the three choices together, whatever the curve. The curve decided only")
print("   whether there was a relation, never its sign.")

print("\n2. With the singers in. Two losses, not one: memory (helped by hearings) and the voice (not helped).")
print("   A line that everyone must sing is capped by the least exact voice: s <= s_crowd. A line only the lead")
print("   sings is capped by the lead's voice: s <= s_lead > s_crowd. Everyone's lines must be learnt inside the")
print("   song, so they need hearings; the lead's lines need none. Made-up songs (x = 1.4 hearings for each bit a note):")


def song(n_crowd, n_lead, s_crowd=2.2, s_lead=5.0, s_min=1.5, x=1.4, stanzas=1):
    s, h = [], []
    for _ in range(n_crowd):
        b = rng.uniform(s_min, s_crowd)
        s.append(b)
        h.append(max(2, math.ceil(x * b) + rng.integers(0, 3)) * stanzas)
    for _ in range(n_lead):
        b = rng.uniform(s_min, s_lead)
        s.append(b)
        h.append(int(rng.integers(1, 3)))
    return np.array(h), np.array(s)


def tally(maker, n=2000):
    up = down = 0
    for _ in range(n):
        h, s = maker()
        r = spearman(h, s)
        up += r > 0
        down += r < 0
    return up, down


u, d = tally(lambda: song(4, 8))
print(f"   lead and crowd lines mixed (4 of everyone's, 8 of the lead's): boldness up with hearings in {u}, down in {d} of 2000")
u, d = tally(lambda: song(8, 0, stanzas=4))
print(f"   every line everyone's, sung through 4 stanzas (a hymn):          up in {u}, down in {d} of 2000")
print("   Mixed songs fall, by who sings what. A book where every line is everyone's does not fall.")
print("   (Made-up values show only that the reasoning gives these signs. They are not evidence.)")
