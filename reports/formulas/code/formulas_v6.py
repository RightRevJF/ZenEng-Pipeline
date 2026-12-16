"""FORMULAS v6: the margin, from P alone. Made-up values only; no song is read.

The maintainer's question (16 Dec 02:04): with every cue of two songs sound, what does the account still
differ by, which terms can a writer move and which way, and one pair it ranks that no convention does.
python3 reports/formulas/code/formulas_v6.py
"""
import math
import numpy as np


def head(s):
    print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


PHI = {
    "1 - exp(-x)        (concave)": lambda x: 1 - math.exp(-x),
    "x / (1 + x)        (concave)": lambda x: x / (1 + x),
    "logistic, knee 1.0 (S-shaped)": lambda x: 1 / (1 + math.exp(-4 * (x - 1.0))) - 1 / (1 + math.exp(4.0)),
    "logistic, knee 1.5 (S-shaped)": lambda x: 1 / (1 + math.exp(-4 * (x - 1.5))) - 1 / (1 + math.exp(6.0)),
}


def V(units, phi):
    """identity given back: sum of I * phi(E / I) over units (I bits, E note-hearings)"""
    return sum(I * phi(E / I) for I, E in units)


head("The value P gives a song whose cues are all sound:  V = sum over units of I_u x phi(E_u / I_u)")
print("I_u = the unit's identity in bits (its surprise under the lawful walk, first hearing only);")
print("E_u = its protection (notes x hearings); phi = the chance it is given back, rising in E/I.")

head("Pair 1 (the one offered): the hook, bold against plain")
print("A hook line of 8 notes heard 6 times (E = 48). Plain: 22 bits. Bold: one step made a leap, 26 bits.")
print("A line heard once (E = 8), the same two versions.")
for name, phi in PHI.items():
    hp, hb = V([(22, 48)], phi), V([(26, 48)], phi)
    op, ob = V([(22, 8)], phi), V([(26, 8)], phi)
    print(f"  {name}: hook plain {hp:5.2f}  bold {hb:5.2f}  -> {'BOLD' if hb > hp else 'plain'} ({100 * (hb - hp) / hp:+5.1f}%)"
          f"   | heard once: plain {op:5.2f}  bold {ob:5.2f} -> {'bold' if ob > op else 'PLAIN'} ({100 * (ob - op) / max(op, 1e-9):+5.1f}%)")
print("  In the hook, bold wins under every form. Heard once, plain wins under the S-shaped forms (the project's")
print("  own memory law is S-shaped) and under P read strictly (a bold line heard once is not given back at all).")
print("  d/dI [I phi(E/I)] = phi(r) - r phi'(r), r = E/I: positive wherever the unit is past the knee of phi.")

head("Pair 2 (shared with FRAMEWORK, from another ground): a chorus of four lines, A B C D against A A B A")
print("Each line 8 notes and 22 bits; the chorus returns H times. A B C D: four lines, each heard H times.")
print("A A B A: line A heard 3H times, line B heard H times. Identity is counted once, at first hearing.")
for name, phi in PHI.items():
    row = []
    for H in (1, 2, 3, 4, 5):
        abcd = V([(22, 8 * H)] * 4, phi)
        aaba = V([(22, 24 * H), (22, 8 * H)], phi)
        row.append(f"H {H}: {'ABCD' if abcd > aaba else 'aaba'} {abcd:5.1f}/{aaba:5.1f}")
    print(f"  {name}: " + "  ".join(row))
print("  Under the S-shaped forms A A B A wins while the chorus returns too few times to keep four lines,")
print("  and A B C D wins once it returns enough: the same condition FRAMEWORK reaches from memory's counts.")

head("The limit: the same lines moved between slots (nothing new, nothing cut)")
print("A bold line (26 bits) and a plain line (22 bits); a hook slot (E = 48) and a once-heard slot (E = 8).")
print("X = bold in the hook, plain heard once.   Y = plain in the hook, bold heard once.")
for scale, label in ((1.0, "protection as above"), (0.25, "protection four times scarcer")):
    print(f"  {label}:")
    for name, phi in PHI.items():
        x = V([(26, 48 * scale), (22, 8 * scale)], phi)
        y = V([(22, 48 * scale), (26, 8 * scale)], phi)
        print(f"    {name}: X {x:5.2f}  Y {y:5.2f} -> {'X' if x > y else 'Y'}")
print("  The side changes with the form and with how scarce protection is. Under P read strictly, X and Y")
print("  are equal whenever both are sound. So a pure re-arrangement is NOT ranked without a constant.")
