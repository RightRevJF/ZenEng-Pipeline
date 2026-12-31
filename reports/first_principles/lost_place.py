import math,collections
def T_tau(s):
    P=len(s); d=[s[i:]+s[:i] for i in range(P)]
    p=next(k for k in range(1,P+1) if P%k==0 and s==s[k:]+s[:k]); E=math.log2(p); T=0;tau=0
    for L in range(0,p+1):
        c=collections.Counter(tuple((s*3)[i:i+L]) for i in range(p)); H=-sum(v/p*math.log2(v/p) for v in c.values()); T+=E-H
        tau+=sum(v for v in c.values() if v>1)/p      # still lost after L lines
    return p,E,T,tau
def forms(n):
    def rec(pre,k):
        if len(pre)==n: yield pre; return
        for x in range(k+1): yield from rec(pre+(x,),max(k,x+1))
    yield from rec((0,),1)
nm=lambda f:''.join('ABCDEFGH'[x] for x in f)
for n in (4,8):
    R=[(T_tau(f),f) for f in forms(n)]
    R.sort(key=lambda r:-r[0][2]); print(n,'most lost:',[(nm(f),round(t[2],2),round(t[3],2)) for t,f in R[:5]],' least:',[(nm(f),round(t[2],2)) for t,f in R[-3:]])
    print('  same turned round for all:',all(abs(T_tau(f)[2]-T_tau(f[::-1])[2])<1e-9 and abs(T_tau(f)[3]-T_tau(f[::-1])[3])<1e-9 for _,f in R))
for w in ('AABA','ABAB','ABCD','AAAA','ABAC','AABB','AABAAABA','ABABCBAB','AABAACAD'):
    print(w,[round(x,2) for x in T_tau(tuple(w))])
# marks: each A says at its end what comes next
for w in (('A1','A2','B','A1'),('A1','A2','B','A3')): print(w,[round(x,2) for x in T_tau(w)])
