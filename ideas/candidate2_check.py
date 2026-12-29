import itertools, math
from functools import lru_cache
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
n=6
from collections import Counter
def dear(p): return sum(1 for i in range(n) for j in range(i+1,n) if p[j]>p[i])
cnt=Counter(dear(p) for p in itertools.permutations(range(n)))
def Zq(q): return sum(v*q**k for k,v in cnt.items())
def S(e):
    f=lambda th: th*e+math.log2(Zq(2**-th))
    r=minimize_scalar(f,bounds=(0,40),method='bounded'); return min(r.fun, math.log2(720))
print('S(e):',[round(S(e),1) for e in (0.0001,1,2,3,4,5,7.5)])
@lru_cache(None)
def part(Es):
    s=sum(Es); m=len(Es)
    return quad(lambda q: q**s/Zq(q)**m,0,1,limit=300)[0]
def one_rate(Es): return -math.log2(part(tuple(Es)))
def turns(Es):
    N=len(Es); tot=0.0
    for k in range(N):
        for gaps in itertools.combinations(range(1,N),k):
            cuts=[0]+list(gaps)+[N]; p=1/(N*math.comb(N-1,k))
            for a,b in zip(cuts,cuts[1:]): p*=part(tuple(Es[a:b]))
            tot+=p
    return -math.log2(tot)
for d in (3,4,5,7,12):
    Es=[1]*4+[d]*4
    print('dear',d,'one rate',round(one_rate(Es),1),'turns',round(turns(Es),1))
Es=[1]*4+[12]*4
lay=sorted(((round(turns(list(L)),1),L) for L in set(itertools.permutations(Es))))
print('least',lay[0],'most',lay[-1], 'alternating', [x for x in lay if x[1]==(1,12)*4 or x[1]==(12,1)*4])
