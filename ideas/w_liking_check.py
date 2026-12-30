import itertools, math
import numpy as np
n=6
def dear(p): return sum(1 for i in range(n) for j in range(i+1,n) if p[j]>p[i])
perms=list(itertools.permutations(range(n)))
def run(theta):
    q=2**-theta
    # exact sequential predictive over all orders (brute force, no assumption)
    w={p:q**dear(p) for p in perms}
    prefix={}
    for p,v in w.items():
        for k in range(n+1): prefix[p[:k]]=prefix.get(p[:k],0)+v
    def step(pre,x):
        return prefix[pre+(x,)]/prefix[pre]
    U={}  # unsureness per place, check it depends only on place
    res={}
    for p in perms:
        u=[];s=[]
        for k in range(n):
            pre=p[:k]; left=[x for x in range(n) if x not in pre]
            probs=[step(pre,x) for x in left]
            u.append(-sum(pr*math.log2(pr) for pr in probs))
            s.append(-math.log2(step(pre,p[k])))
            U.setdefault(k,set()).add(round(u[-1],12))
        res[p]=(sum(s),-sum(a*b for a,b in zip(u,s)))
    return U,res
for th in (0.5,1,2):
    U,res=run(th)
    tw={p:v for p,v in res.items() if dear(p)==7}
    S=set(round(v[0],9) for v in tw.values()); Ws=[round(v[1],9) for v in tw.values()]
    best=max(tw,key=lambda p:tw[p][1]); worst=min(tw,key=lambda p:tw[p][1])
    print('theta',th,'unsureness values per place',[len(U[k]) for k in range(n)],
          'twins',len(tw),'distinct surprise sums',len(S),'distinct W',len(set(Ws)),
          'best',best,'worst',worst)
# rank agreement between thetas
_,r1=run(0.5);_,r2=run(2)
tw=[p for p in perms if dear(p)==7]
from scipy.stats import kendalltau, spearmanr
print('tau 0.5 vs 2', round(kendalltau([r1[p][1] for p in tw],[r2[p][1] for p in tw])[0],3),
      'spearman', round(spearmanr([r1[p][1] for p in tw],[r2[p][1] for p in tw])[0],3))
# last-note rival
_,r=run(1)
print('corr W with last note', round(np.corrcoef([r[p][1] for p in tw],[p[-1] for p in tw])[0,1],3))
for a in ((4,5,0,1,2,3),(4,2,1,0,5,3)): print(a, dear(a), round(r[a][1],3))
# a hearer who does not know theta: even prior on q in (0,1), mixture over orders
from scipy.integrate import quad
from collections import Counter
cnt=Counter(dear(p) for p in perms)
Zq=lambda q: sum(v*q**k for k,v in cnt.items())
mix={d:quad(lambda q:q**d/Zq(q),0,1)[0] for d in cnt}
w={p:mix[dear(p)] for p in perms}
prefix={}
for p,v in w.items():
    for k in range(n+1): prefix[p[:k]]=prefix.get(p[:k],0)+v
U={};res={}
for p in perms:
    u=[];s=[]
    for k in range(n):
        pre=p[:k]; left=[x for x in range(n) if x not in pre]
        pr=[prefix[pre+(x,)]/prefix[pre] for x in left]
        u.append(-sum(a*math.log2(a) for a in pr)); s.append(-math.log2(prefix[pre+(p[k],)]/prefix[pre]))
        U.setdefault(k,set()).add(round(u[-1],9))
    res[p]=(sum(s),-sum(a*b for a,b in zip(u,s)))
twm={p:res[p] for p in tw}
print('learning hearer: distinct unsureness per place',[len(U[k]) for k in range(n)],
      'distinct surprise sums',len(set(round(v[0],9) for v in twm.values())),
      'best',max(twm,key=lambda p:twm[p][1]),'worst',min(twm,key=lambda p:twm[p][1]),
      'spearman vs theta=1', round(spearmanr([twm[p][1] for p in tw],[r[p][1] for p in tw])[0],3))
