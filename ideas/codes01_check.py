import math, random, itertools
from fractions import Fraction
# section 6, my own way: exact crossings by bisection
def parts(n,m=None):
    m=m or n
    if n==0: yield []; return
    for i in range(min(n,m),0,-1):
        for r in parts(n-i,i): yield [i]+r
def copies_best(n,a): return max(len(p)*math.prod(1-a**r for r in p) for p in parts(n))
def tie3(n,a): q=n//4; return 3*q*((1-a)**4+4*a*(1-a)**3)**q
for n in (4,8,16):
    xs=[i/20000 for i in range(1,12000)]
    win=[a for a in xs if tie3(n,a)>copies_best(n,a)]
    # is the window one piece?
    gaps=sum(1 for u,v in zip(win,win[1:]) if v-u>1.5/20000)
    print(n,'lines: tie of three wins for losses from %.4f (1 in %.1f) to %.4f (1 in %.2f); pieces %d'%(win[0],1/win[0],win[-1],1/win[-1],gaps+1))
# does a tie of three that reaches ACROSS fours (one plan for all 8 lines, not two separate fours) do better? e.g. a [8,6,3] linear plan
P=10007
def rank(rows,p=P):
    rows=[r[:] for r in rows]; rk=0
    if not rows: return 0
    for c in range(len(rows[0])):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]
        inv=pow(rows[rk][c],-1,p); rows[rk]=[x*inv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%p:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
def ok_counts(cols):
    n=len(cols);k=len(cols[0]); ok=[0]*(n+1)
    for m in range(n+1):
        for keep in itertools.combinations(range(n),n-m):
            if rank([cols[i] for i in keep])==k: ok[m]+=1
    return ok
def whole(ok,n,a): return sum(ok[m]*a**m*(1-a)**(n-m) for m in range(n+1))
rs=lambda n,k:[[pow(j,i,P) for i in range(k)] for j in range(1,n+1)]
oks={k:ok_counts(rs(8,k)) for k in (4,5,6,7)}
for a in (0.05,0.1,0.2,0.26,0.3):
    print('8 lines, loss %.2f: two separate fours %.2f, best copies %.2f, one plan over all eight (k free):'%(a,tie3(8,a),copies_best(8,a)), {k:round(k*whole(oks[k],8,a),2) for k in oks})
# 3(iii): try to break gain <= c + k/n on random linear plans over small fields
def state(cols,k,p):
    return max(rank(cols[:t],p)+rank(cols[t:],p)-k for t in range(1,len(cols)))
def dmin(cols,k,p):
    n=len(cols)
    for m in range(1,n+1):
        for keep in itertools.combinations(range(n),n-m):
            if rank([cols[i] for i in keep],p)<k: return m
    return n-k+1
random.seed(11); bad=0; tight=0; N=0
for _ in range(6000):
    p=random.choice((2,3,5)); n=random.randint(4,9); k=random.randint(1,n-1)
    cols=[[random.randrange(p) for _ in range(k)] for _ in range(n)]
    if rank(cols,p)<k: continue
    d=dmin(cols,k,p); c=state(cols,k,p); N+=1
    if k*d/n > c+k/n+1e-12: bad+=1
    if k <= c*(math.ceil(n/(d-1))-1) if d>1 else True: pass
    else: bad+=1
print('random linear plans over GF(2,3,5):',N,'tried; against the bound',bad)
# a non-linear tie: does the bound hold? lines from {0..q-1}, plan = any set of songs; k = log_q |plan|, carry = log_q (number of distinct pasts-that-matter) at worst join
def nl_props(code,n,q):
    code=list(code); k=math.log(len(code),q)
    d=min(sum(a!=b for a,b in zip(x,y)) for x,y in itertools.combinations(code,2))
    c=0
    for t in range(1,n):
        # Myhill-Nerode state count: distinct sets of futures among pasts
        fut={}
        for x in code: fut.setdefault(x[:t],set()).add(x[t:])
        c=max(c,math.log(len(set(frozenset(v) for v in fut.values())),q))
    return k,d,c
random.seed(5); badn=0; Nn=0; worst=0
for _ in range(4000):
    q=random.choice((2,3)); n=random.randint(4,7)
    allw=list(itertools.product(range(q),repeat=n)); m=random.randint(2,min(40,len(allw)))
    code=random.sample(allw,m); k,d,c=nl_props(code,n,q); Nn+=1
    g=k*d/n
    if g>c+k/n+1e-9: badn+=1; worst=max(worst,g-(c+k/n))
print('random non-linear plans:',Nn,'tried; against gain <= c + k/n:',badn,'largest excess',round(worst,3))
