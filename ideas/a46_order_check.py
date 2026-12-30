import itertools, math, numpy as np
from collections import Counter
n=6
cnt=Counter(sum(1 for i in range(n) for j in range(i+1,n) if p[j]>p[i]) for p in itertools.permutations(range(n)))
E=np.array(sorted(cnt)); N=np.array([cnt[e] for e in E])
qs=np.linspace(1e-4,1-1e-4,4000)
Z=np.array([(N*q**E).sum() for q in qs])
priors={'even q':np.ones_like(qs),'leans plain (q^3)':qs**3*0+ (1-qs)**3,'leans free (q^3)':qs**3,'point-ish q~0.5':np.exp(-((qs-0.5)/0.05)**2)}
def H_next(D,k,prior):
    post=prior*qs**D/Z**k; post/=post.sum()
    pe=np.array([(post*q_e).sum() for q_e in (qs[:,None]**E/Z[:,None]).T])  # chance of one line of cost e
    return -(N*pe*np.log2(pe)).sum(), pe
# (ii): majorization check
bad=0
for name,pr in priors.items():
    for k in range(0,4):
        prev=None
        for D in range(0,15*k+1):
            _,pe=H_next(D,k,pr)
            v=np.sort(np.repeat(pe,N))[::-1]; cs=np.cumsum(v)
            if prev is not None and np.any(cs>prev+1e-12): bad+=1
            prev=cs
print('(ii) majorization violations:',bad)
rng=np.random.default_rng(2); viol={'min':0,'max':0}; total=0
for name,pr in priors.items():
    for _ in range(150):
        L=rng.integers(2,5); costs=list(rng.integers(0,16,L))
        res={}
        for order in set(itertools.permutations(costs)):
            tot=0;D=0
            for k,c in enumerate(order):
                tot+=H_next(D,k,pr)[0]; D+=c
            res[order]=tot
        r=tuple(sorted(costs)); f=tuple(sorted(costs,reverse=True))
        total+=1
        if res[r]>min(res.values())+1e-9: viol['min']+=1
        if res[f]<max(res.values())-1e-9: viol['max']+=1
print('(iii) sets',total,'rising not least',viol['min'],'falling not most',viol['max'])
# worked example: 1,1,2,3,4,6,7,9 under even prior
for order in ((1,1,2,3,4,6,7,9),(9,7,6,4,3,2,1,1)):
    tot=0;D=0
    for k,c in enumerate(order): tot+=H_next(D,k,priors['even q'])[0]; D+=c
    print(order,'unsureness summed',round(tot,1))
