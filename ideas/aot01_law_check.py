import sys, math, random, itertools
sys.path.insert(0,'.')
from aot_page01_counts_copy import arrow, logP, forms, PHIS
# 1. the law: random gaps never shrinking, random falling fades (incl. ones far from the PHIS)
random.seed(7); bad=0; worst=0
def fade_random(L):
    v=sorted((random.random()**random.choice((1,3,8,30)) for _ in range(L)),reverse=True)
    return lambda a: v[a-1]
for _ in range(50000):
    n=random.randint(3,8); g=sorted(random.randint(1,9) for _ in range(n-1)); t=[0]
    for d in g: t.append(t[-1]+d)
    phi=fade_random(t[-1]+1)
    s=sum(math.log2(sum(phi(t[j]-t[k]) for k in range(j))) for j in range(1,n))
    s-=sum(math.log2(sum(phi(t[k]-t[j]) for k in range(j+1,n))) for j in range(n-1))
    if s< -1e-9: bad+=1; worst=min(worst,s)
print('law, 50000 random cases: against', bad, worst)
# 2. does the law need gaps monotone over the WHOLE line, or is any weaker condition enough? test: sum of gaps first half <= second half
cnt=0;tot=0
for _ in range(50000):
    n=random.randint(4,7); g=[random.randint(1,9) for _ in range(n-1)]
    if g==sorted(g): continue
    if sum(g[:len(g)//2])>sum(g[-(len(g)//2):]): continue
    t=[0]
    for d in g: t.append(t[-1]+d)
    phi=lambda a:1/a
    s=sum(math.log2(sum(phi(t[j]-t[k]) for k in range(j))) for j in range(1,n))
    s-=sum(math.log2(sum(phi(t[k]-t[j]) for k in range(j+1,n))) for j in range(n-1))
    tot+=1; cnt+= s<-1e-9
print('gaps not monotone but later half longer, 1/age: backwards in', cnt,'of',tot)
# 3. ceiling log2 (n-1)!: is it ever exceeded, and is it approached?
best={}
for _ in range(100000):
    n=random.randint(3,6); g=[random.randint(1,60) for _ in range(n-1)]; t=[0]
    for d in g: t.append(t[-1]+d)
    for nm,phi in PHIS.items():
        if nm=='no fade': continue
        try:
            s=sum(math.log2(sum(phi(t[j]-t[k]) for k in range(j))) for j in range(1,n))
            s-=sum(math.log2(sum(phi(t[k]-t[j]) for k in range(j+1,n))) for j in range(n-1))
        except ValueError: continue
        best[n]=max(best.get(n,0),abs(s))
print('largest |arrow| found vs ceiling:', {n:(round(b,3),round(math.log2(math.factorial(n-1)),3)) for n,b in sorted(best.items())})
# super-geometric gaps with 1/age approach the ceiling
for n in (3,4,5):
    g=[10**(2*i) for i in range(n-1)]; t=[0]
    for d in g: t.append(t[-1]+d)
    phi=lambda a:1/a
    s=sum(math.log2(sum(phi(t[j]-t[k]) for k in range(j))) for j in range(1,n))
    s-=sum(math.log2(sum(phi(t[k]-t[j]) for k in range(j+1,n))) for j in range(n-1))
    print(' gaps 1,100,10^4..., n',n,'arrow',round(s,3),'ceiling',round(math.log2(math.factorial(n-1)),3))
# with a fast fade (half each line) the ceiling can't be approached?
# 4. the cliff: no arrow at all? longer forms
def cliff(x,m,theta=1.0):
    r=0
    for i,c in enumerate(x):
        h=x[max(0,i-m):i]; r+=math.log2((h.count(c) or theta)/(len(h)+theta))
    return r
for L in (8,9,10):
    mx=0;ex=None
    for x in forms(L):
        for m in (2,3,4,5):
            d=abs(cliff(x,m)-cliff(x[::-1],m))
            if d>mx: mx=d;ex=(x,m)
    print('cliff, forms of',L,'largest arrow',round(mx,4),ex)
# 5. 'exactly one of fifteen' for every fade
for nm,phi in PHIS.items():
    print(nm, [x for x in forms(4) if arrow(x,phi)>1e-9], [x for x in forms(4) if arrow(x,phi)<-1e-9])
