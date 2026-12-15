# needs research vectors m4a_shared_motifs_fan.py (as m4a.py) and m1_spacing_optimum.py beside it: git show origin/research-vectors:reports/research_vectors/code/<file>
import sys; sys.path.insert(0,'.')
import m4a
orig = m4a.build
def halves(shared):      # no sharing across types; each type is 8 motifs sung twice: 16 distinct items, as when all is shared
    V=[f"v{i%8}" for i in range(16)]; C=[f"c{i%8}" for i in range(16)]
    seq=[];sec=[]
    for k in range(12):
        t="V" if k%2==0 else "C"
        for x in (V if t=="V" else C): seq.append(x); sec.append(t)
    return seq,sec
for name,P in m4a.m1.SETS.items():
    for S in (1.5,2.0,3.0):
        a=m4a.score(set(),P,S); b=m4a.score(set(range(16)),P,S)
        m4a.build=halves; c=m4a.score(set(),P,S); m4a.build=orig
        print(f"{name:8s} S {S}: none shared (32 items) {a:.3f}; all shared (16 items) {b:.3f}; none shared, each type 8 motifs twice (16 items) {c:.3f}")
