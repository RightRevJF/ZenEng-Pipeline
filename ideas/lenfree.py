import math
from functools import lru_cache
def partitions(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for k in range(min(n,maxp),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
def log2M(c):  # number of patterns (set partitions in first-seen order) with block sizes c
    n=sum(c); from collections import Counter
    v=math.lgamma(n+1)-sum(math.lgamma(x+1) for x in c)-sum(math.lgamma(m+1) for m in Counter(c).values())
    return v/math.log(2)
def log2_crp(c,th):  # exchangeable: theta^k Gamma(th)/Gamma(th+n) prod (c-1)!
    n=sum(c);k=len(c)
    v=k*math.log(th)+math.lgamma(th)-math.lgamma(th+n)+sum(math.lgamma(x) for x in c)
    return v/math.log(2)
def log2_py(c,a,th):
    n=sum(c);k=len(c)
    v=sum(math.log(th+i*a) for i in range(1,k))-sum(math.log(th+i) for i in range(1,n))
    v+=sum(sum(math.log(j-a) for j in range(1,x)) for x in c)
    return v/math.log(2)
def ceiling(n,f):
    # regret vs best steady habit <= max over profiles of -log2(M * q)
    return max(-(log2M(c)+f(c)) for c in partitions(n))
for n in (8,16,32):
    pn=sum(1 for _ in partitions(n))
    row=[n, round(math.log2(pn),2)]
    row.append(round(ceiling(n,lambda c:log2_crp(c,1.0)),2))
    best=min(((round(ceiling(n,lambda c,a=a,t=t:log2_py(c,a,t)),2),a,t) for a in (0.0,0.25,0.5,0.75) for t in (0.5,1,2,4)), key=lambda x:x[0])
    row.append(best)
    print(row, flush=True)
