"""Test songs' check of research vectors' M2 (14 Dec 2026). Made-up bar labels only; no song read.
Needs M2's and M1's code from origin/research-vectors (reports/research_vectors/code/) beside it:
  git show origin/research-vectors:reports/research_vectors/code/m2_carried_share.py > m2_carried_share.py
  git show origin/research-vectors:reports/research_vectors/code/m1_spacing_optimum.py > m1_spacing_optimum.py
"""
import m2_carried_share as m2, m1_spacing_optimum as m1
P = m1.SETS
def carry(types, L=8.0):
    return {k: round(m2.carry(types, L, 7, p)[0], 4) for k, p in P.items()}
# bars as tokens; a song: intro rest 2 bars, V(8 bars) C(8 bars) V C bridge(4) C C
V = [f"v{i}" for i in range(8)]; C = ["c0","c1","c2","c3","c0","c1","c4","c5"]; B = ["b0","b1","b2","b3"]
R = ["r","r"]
song = V + C + V + C + B + C + C
def slots(bars, phase=0):
    bars = ["pad"]*phase + bars
    if len(bars) % 2: bars = bars + ["pad"]
    return [tuple(bars[i:i+2]) for i in range(0, len(bars), 2)]
s0 = slots(song); s1 = slots(song, 1)
print("types aligned", len(set(s0)), "offset", len(set(s1)))
print("aligned", carry(s0)); print("offset by one bar", carry(s1))
# rests: the same song with 2-bar rest gaps between sections (instrumental breaks) vs none
withgaps = V + R + C + R + V + R + C + R + B + R + C + C
print("no breaks", carry(slots(song)), "len", len(slots(song)))
print("rest breaks", carry(slots(withgaps)), "len", len(slots(withgaps)))
# tempo: two forms of like length, read at tempo x1 and x1.3 / x0.7 (slot length L scales)
f1 = slots(V + C + V + C + B + C + C)
f2 = slots(V + C + V[:4] + ["w%d"%i for i in range(4)] + C + B + C + C)
for L in (8.0*0.7, 8.0, 8.0*1.3):
    print("L", round(L,1), "f1", carry(f1, L), "f2", carry(f2, L))
