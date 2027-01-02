# Made-up lines only. Counts P1..P5 of FORECAST_a_line_points_by_turning_once.md
from itertools import permutations
from math import comb
def turns(x): return {i for i in range(1,len(x)-1) if (x[i]-x[i-1])*(x[i+1]-x[i])<0}
def picked(x):                                     # every inner note that is top or bottom of some stretch it is inside of
    n=len(x); s=set()
    for a in range(n):
        for b in range(a+2,n):
            w=x[a:b+1]
            for i in range(a+1,b):
                if x[i] in (max(w),min(w)): s.add(i)
    return s
bad=tot=0; bad2=0
for n in range(3,8):
    cnt={}
    for x in permutations(range(n)):
        t=turns(x); tot+=1; bad+= picked(x)!=t
        if len(t)==1: p=next(iter(t)); cnt[p]=cnt.get(p,0)+1
    bad2+=any(cnt[p]!=2*comb(n-1,p) for p in cnt)
print("P1 lines",tot,"where what some hearer picks is not just the turns:",bad,"| P2 formula broken for lengths:",bad2)
n=8; one=0; agree=0; agree_inner=0; ts=0; N=0
for x in permutations(range(n)):
    t=turns(x); N+=1; ts+=len(t)
    if len(t)==1:
        one+=1; p=next(iter(t)); d=[abs(x[i]-sum(x[:i])/i) for i in range(1,n)]
        m=max(d); agree+= d[p-1]==m; agree_inner+= d[p-1]==max(d[:-1])
print("P2 eight notes: turn once",one,"of",N,"= 1 in",round(N/one)); print("P4 the turn is what A48 marks most:",round(agree/one,3)," leaving out the last note:",round(agree_inner/one,3)); print("P5 mean number of turns",round(ts/N,2))
tw=[x for x in permutations(range(6)) if sum(x[j]>x[i] for i in range(6) for j in range(i+1,6))==7]
c={p+1:[x for x in tw if turns(x)=={p}] for p in range(1,5)}
print("P3 twins",len(tw),{p:len(v) for p,v in c.items()}); [print("   ",p,v) for p,v in c.items()]
print("   twins by number of turns",{k:sum(len(turns(x))==k for x in tw) for k in range(5)})
