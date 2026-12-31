"""WORKING SUMS (held). Lines that are not alike: line x has size S_x (what it has to tell). what it gives = S_x (1-a^j) g(x). Every form of eight, sizes given to the letters in the best way.
FORECAST by hand: with one large line and the rest small, the large line is a refrain: it comes back oftener than the others, and the top is no round of unlike lines."""
import itertools
from tiring_halves import forms,nm,G,kind
def best(n,sizes,a,lam,g):
    top=(-1,None)
    for f in forms(n):
        K=len(set(f)); 
        if K>len(sizes): continue
        per=[0]*K; seen=[[] for _ in range(K)]
        for t,x in enumerate(f):
            fx=sum(lam**(t-s) for s in seen[x]); seen[x].append(t); per[x]+=(1-a**len(seen[x]))*g(fx)
        # best way to hand the sizes to the letters: largest size to largest per
        o=sorted(range(K),key=lambda x:-per[x]); v=sum(per[x]*sizes[i] for i,x in enumerate(o))
        if v>top[0]+1e-12: top=(v,f,[o.index(x) for x in range(K)])
    v,f,r=top; return ''.join(str(r[x]+1) for x in f)
for sizes in ([1]*8,[2]+[1]*7,[3]+[1]*7,[4,2,1,1,1,1,1,1],[4,2,1],[3,2,1.5,1,1,1,1,1]):
    print(sizes)
    for gn in ('1/(1+x)','exp(-x)','exp(-2x)'):
        print('   ',gn,[best(8,sizes,a,lam,G[gn]) for a in (.3,.5) for lam in (.3,.6,.9)])
