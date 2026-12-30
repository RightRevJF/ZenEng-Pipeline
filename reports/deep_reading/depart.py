# A48 with another e_t: how far a note departs from where the line has been, either way
import numpy as np
from itertools import permutations
from collections import Counter
P=[p for p in permutations(range(6)) if sum(p[i]<p[j] for i in range(6) for j in range(i+1,6))==7]
climb=lambda p:np.array([sum(p[i]<p[t] for i in range(t)) for t in range(6)],float)
dep=lambda p:np.array([0]+[abs(p[t]-np.mean(p[:t])) for t in range(1,6)],float)
C=np.array([climb(p) for p in P]); D=np.array([dep(p) for p in P])
def best(M,w):
    s=np.round(M@np.array(w,float),6); m=s.max(); return [P[i] for i in np.where(s==m)[0]],len(set(s))
ws=[0,1,0,1,0,1]
for nm,M in (('climb',C),('departure',D)):
    b,k=best(M,ws); print(nm,'bare metre: steps',k,'best',b[:4],len(b))
    for f in range(6):
        w=list(ws); w[f]=w[f]+1; b2,k2=best(M,w); print('   bold on',f+1,'best',b2[:3],len(b2),'moved' if not set(b2)&set(b) else 'same')
    print('   strong-weak best',best(M,[1,0,1,0,1,0])[0][:3])
# rank agreement of the two readings among twins in weak-strong
from scipy.stats import spearmanr
print('agreement of climb and departure on the bare metre',round(spearmanr(C@ws,D@ws)[0],2))
# sum of departures among twins: tied?
print('total departure among twins, range',D.sum(1).min().round(2),D.sum(1).max().round(2))
# lengthened share: per-unit (what share of its departure falls on the strong places)
S=(D@np.array(ws))/D.sum(1); i=S.argsort()[::-1][:3]; print('largest share on strong',[(P[t],round(S[t],2)) for t in i])
