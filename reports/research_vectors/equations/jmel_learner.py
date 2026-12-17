import numpy as np, jmel
from jmel import Jreal
C,D,E,F,G,A,B=0,2,4,5,7,9,11
a=[C,D,E,C,E,F,G,G]; a2=[C,D,E,C,E,D,C,C]; b=[G,A,G,F,E,D,E,G]; b2=[G,A,G,F,E,D,C,C]
tune=a+a2+b+b2+a+a2+b+b2; rng=np.random.default_rng(1)
bars=[tune[i:i+4] for i in range(0,64,4)]
probes={"tune":tune,"retrograde":tune[::-1],"vamp":[C,E,G,E,F,A,G,E]*8,"repeat a x8":a*8,
        "re-dealt 0":[x for i in rng.permutation(16) for x in bars[i]],"re-dealt 1":[x for i in rng.permutation(16) for x in bars[i]],
        "random in key":[int(rng.choice([0,2,4,5,7,9,11])) for _ in range(64)]}
for tau,k0 in [(16,2.0),(64,0.5),(64,0.1),(256,0.1)]:
    jmel.TAU_SELF, jmel.K0 = tau, k0
    print(f"tau={tau} K0={k0}: "+"  ".join(f"{n} {Jreal(p).mean():.2f}" for n,p in probes.items()),flush=True)
