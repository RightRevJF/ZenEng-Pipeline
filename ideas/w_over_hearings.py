import itertools, math, numpy as np
from scipy.stats import spearmanr
n=6; th=1.0; q=2**-th
def dear(p): return sum(1 for i in range(n) for j in range(i+1,n) if p[j]>p[i])
perms=list(itertools.permutations(range(n)))
w={p:q**dear(p) for p in perms}; pre={}
for p,v in w.items():
    for k in range(n+1): pre[p[:k]]=pre.get(p[:k],0)+v
def custom(prefix): 
    left=[x for x in range(n) if x not in prefix]; return {x:pre[prefix+(x,)]/pre[prefix] for x in left}
tw=[p for p in perms if dear(p)==7]
def W(p,r,which):
    tot=0; S=0
    for k in range(n):
        c=custom(p[:k]); hear={x:r*c[x]+(1-r)*(x==p[k]) for x in c}
        s_h=-math.log2(hear[p[k]]); u_h=-sum(v*math.log2(v) for v in hear.values() if v>0)
        s_c=-math.log2(c[p[k]]); u_c=-sum(v*math.log2(v) for v in c.values())
        if which=='hearer': tot+=u_h*s_h; S+=s_h
        elif which=='custom u, hearer s': tot+=u_c*s_h; S+=s_h
        else: tot+=u_c*s_c; S+=s_c
    return -tot,S
base=[W(p,1,'hearer')[0] for p in tw]
a=0.3
for which in ('hearer','custom u, hearer s','custom'):
    out=[]
    for j in (0,1,3,10):
        r=a**j; vals=[W(p,r,which) for p in tw]; Wv=[v[0] for v in vals]; Sv=[v[1] for v in vals]
        out.append((j, round(np.ptp(Wv),3), round(spearmanr(base,Wv)[0],2) if np.ptp(Wv)>1e-9 else None, round(np.ptp(Sv),3)))
    print(which, '(hearing j, spread of W over twins, spearman vs first hearing, spread of surprise sum):', out)
for p in ((5,3,0,1,2,4),(0,3,5,4,2,1)):
    print(p,[ (j, round(W(p,a**j,'hearer')[0],3), round(W(p,a**j,'hearer')[1],3)) for j in (0,1,2,3)])
