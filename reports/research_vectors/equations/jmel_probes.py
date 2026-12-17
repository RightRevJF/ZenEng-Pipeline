"""Made-up tunes only. Falsifiers 1 to 3 of EQUATIONS part 9, on the tune alone."""
import numpy as np
from jmel import Jreal as J
rng=np.random.default_rng(1)
C,D,E,F,G,A,B=0,2,4,5,7,9,11
a=[C,D,E,C, E,F,G,G]; a2=[C,D,E,C, E,D,C,C]      # motif with two endings (open, closed)
b=[G,A,G,F, E,D,E,G]; b2=[G,A,G,F, E,D,C,C]
tune=a+a2+b+b2+a+a2+b+b2                            # 64 notes: phrases in pairs, repetition with change
def report(name, pcs):
    j=J(pcs); js=J(pcs,use_self=False)
    print(f"{name:<34} J/note {j.mean():.3f}  J_style {js.mean():.3f}  J_self {j.mean()-js.mean():+.3f}  last third {j[-len(j)//3:].mean():.3f}",flush=True)
report("tune (pairs, repeat with change)", tune)
bars=[tune[i:i+4] for i in range(0,64,4)]
for s in range(3):
    o=rng.permutation(len(bars)); report(f"bars re-dealt {s}", [x for i in o for x in bars[i]])
report("retrograde", tune[::-1])
for s in range(3):
    t=list(tune); 
    for i in rng.choice(64,6,replace=False): t[i]=int(rng.integers(12))
    report(f"6 wrong notes {s}", t)
loop=[C,E,G,E, F,A,G,E]; report("vamp (8-note loop x8)", loop*8)
report("pure repeat of phrase a (x8)", a*8)
pool=[C,D,E,F,G,A,B]; report("random in key", [int(rng.choice(pool)) for _ in range(64)])
report("noise", [int(x) for x in rng.integers(0,12,64)])
