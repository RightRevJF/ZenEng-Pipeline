import numpy as np
from scipy.stats import binom
print("table (a): 1/P(fail), MDS half free")
for a in (0.3,0.5,0.6):
    print(a,[round(1/binom.sf(n//2,n,a),1) for n in (16,32,64,128)])
print("table (b)")
rng=np.random.default_rng(7)
def rank_gf(M,p=101):
    M=M.copy()%p; r=0; rows,cols=M.shape
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i,c]: piv=i;break
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]; inv=pow(int(M[r,c]),p-2,p); M[r]=(M[r]*inv)%p
        for i in range(rows):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%p
        r+=1
        if r==rows: break
    return r
def trial(n,mode,a=0.3,p=101):
    k=n//2
    if mode=='lean3':  # systematic: k free notes; k tied notes each a sum of 3 random free notes
        G=np.zeros((n,k),dtype=np.int64); G[:k]=np.eye(k,dtype=np.int64)
        for j in range(k):
            idx=rng.choice(k,3,replace=False); G[k+j,idx]=rng.integers(1,p,3)
    else:  # random dense ties
        G=rng.integers(0,p,(n,k))
    kept=rng.random(n)>a
    return rank_gf(G[kept],p)==k
def peel(n,a=0.3):
    k=n//2; nb=[rng.choice(k,3,replace=False) for _ in range(k)]
    kept=rng.random(n)>a; free=kept[:k].copy(); tied=kept[k:].copy()
    ch=True
    while ch:
        ch=False
        for j in range(k):
            unk=[i for i in nb[j] if not free[i]]
            if tied[j] and len(unk)==1: free[unk[0]]=True; ch=True
            if not tied[j] and not unk: tied[j]=True; ch=True
    return free.all()
for n in (12,24,48):
    N=1500
    print(n, round(0.7**n,3), round(0.91**(n//2),3),
          'lean3 full', round(np.mean([trial(n,'lean3') for _ in range(N)]),3),
          'lean3 peel', round(np.mean([peel(n) for _ in range(N)]),3),
          'dense', round(np.mean([trial(n,'dense') for _ in range(N)]),3),
          'MDS', round(binom.cdf(n//2,n,0.3),3))
# section 5 note: q-ary symmetric capacity
from math import log2
a=0.1;q=5;h=-a*log2(a)-(1-a)*log2(1-a)
print('qsc cap',1-(h+a*log2(q-1))/log2(q),'page',1-a-h/log2(q))
print('A35', 0.9**8+8*0.1*0.9**7)
