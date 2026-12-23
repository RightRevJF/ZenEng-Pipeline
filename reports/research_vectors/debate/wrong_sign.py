"""Research vectors, 23 Dec: the Muse's arrow (the maintainer's exact toy, arrow_hand_check.py, copied unchanged into
muse_arrow_toy.py) on common song forms, to look for forward forms it must read backwards. Symbol strings only."""
import math, muse_arrow_toy as M
def run(forms, closed):
    M.c = {k: (1 if k in closed else 0) for k in set("".join(f for f, _ in forms))}
    for f, name in forms:
        print(f"{name:42s} {f:12s} A {M.A(f):+.2f}   A per line {M.A(f)/len(f):+.3f}   (no interaction {M.A(f, inter=False):+.2f})")
run([("ABRABR", "verse-refrain (the Muse's case)"),
     ("RABRABR", "refrain first"),
     ("ABRABRAB", "ends open (fade-out)"),
     ("IABRABR", "intro, then verse-refrain"),
     ("ABRABRCDR", "bridge before the last refrain"),
     ("ABRABRR", "double refrain at the end"),
     ("ABRABRRR", "triple refrain at the end"),
     ("RRABRABR", "refrain twice, then verses")], closed="R")
print("-- AABA (A closes on home, B the bridge, open)")
run([("AABA", "32-bar AABA"), ("AABAABA", "AABA twice, last A"), ("ABAB", "binary, A closed")], closed="A")
print("-- A open, B closes (the answer phrase)")
run([("ABAB", "antecedent-consequent, twice"), ("ABABCB", "with a new third phrase"), ("AB", "one period")], closed="B")
