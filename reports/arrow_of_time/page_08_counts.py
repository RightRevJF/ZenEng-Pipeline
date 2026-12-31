"""Counts for PAGE_08. Made-up letters and random worths only; no song opened."""
import random
def forms(n):
    def rec(s,k):
        if len(s)==n: yield s; return
        for i in range(k+1): yield from rec(s+chr(65+i),max(k,i+1))
    yield from rec('',0)
def returns(f):
    pos={}
    for i,c in enumerate(f): pos.setdefault(c,[]).append(i)
    return [(j,p[j]-p[j-1],len(p)) for p in pos.values() for j in range(1,len(p))]
F=list(forms(8)); R={f:returns(f) for f in F}; B={f:returns(f[::-1]) for f in F}
random.seed(8); err=0; two=0
for _ in range(20):
    v={(j,g,h):random.gauss(0,1) for h in range(2,9) for j in range(1,h) for g in range(1,9)}
    for f in F:
        a=sum(v[x] for x in R[f])-sum(v[x] for x in B[f]); b=sum(v[j,g,h]-v[h-j,g,h] for j,g,h in R[f])
        err=max(err,abs(a-b))
        if max(f.count(c) for c in set(f))<=2: two=max(two,abs(a))
print('F1 largest error %.1e; F2 largest arrow with no line sung more than twice %.1e'%(err,two))
m=0
for _ in range(20):
    s={(j,h):random.gauss(0,1) for h in range(2,9) for j in range(1,h)}
    t={}
    for h in range(2,9):
        for j in range(1,h):
            for g in range(1,9): t[j,g,h]=t.get((h-j,g,h),random.gauss(0,1)) if j>h-j else random.gauss(0,1)
    v={(j,g,h):s[j,h]+(t[j,g,h] if j<=h-j else t[h-j,g,h]) for (j,g,h) in t}
    m=max(m,max(abs(sum(v[x] for x in R[f])-sum(v[x] for x in B[f])) for f in F))
print('F3 first and last unlike, gap felt alike: largest arrow %.1e'%m)
can=[f for f in F if sorted(R[f])!=sorted(B[f])]
print('F4 forms that can have an arrow',len(can),'of',len(F),'; with every line sung at most twice',sum(max(f.count(c) for c in set(f))<=2 for f in F))
print('F4b four lines:',[f for f in forms(4) if sorted(returns(f))!=sorted(returns(f[::-1]))],'five:',[f for f in forms(5) if sorted(returns(f))!=sorted(returns(f[::-1]))][:40])
print('F5',returns('XAAYAZ'),returns('XAYAAZ'),returns('AABA'),returns('ABAA'))
