import random, itertools, collections
random.seed(5)
def misses(x): return [(i,abs(x[i]-x[i-1])) for i in range(1,len(x)) if x[i]!=x[i-1]]
def miss(x,i): y=list(x); y[i]+= 1 if x[i-1]>x[i] else -1; return tuple(y)
mv=lambda x:sum(abs(a-b) for a,b in zip(x,x[1:]))
def one_apart(a,b): return any(miss(a,i)==b for i,_ in misses(a)) or any(miss(b,i)==a for i,_ in misses(b))
def run(a,b):
    a0=(mv(a)+mv(b))/2; n=0
    while a!=b:
        c=[(0,i,w) for i,w in misses(a)]+[(1,i,w) for i,w in misses(b)]
        if not c: return None
        k=random.choices(c,[w for *_,w in c])[0]; n+=1
        if k[0]==0: a=miss(a,k[1])
        else: b=miss(b,k[1])
    return n, mv(a)/a0 if a0 else 0
# every line ends flat
N=6
for _ in range(2000):
    x=tuple(random.randrange(6) for _ in range(N)); f=x[0]
    while misses(x):
        c=misses(x); x=miss(x,random.choices([i for i,_ in c],[w for _,w in c])[0])
    assert x==(f,)*N
print('2,000 lines: every one ends as its first note over and over')
res=collections.defaultdict(list); nxt=[]; never=0
for _ in range(20000):
    a=tuple(random.randrange(6) for _ in range(N))
    if random.random()<.35:
        c=misses(a)
        if not c: continue
        b=miss(a,random.choice(c)[0])
    else: b=(a[0],)+tuple(v if random.random()<.5 else random.randrange(6) for v in a[1:])
    if a==b: continue
    d=sum(u!=v for u,v in zip(a,b)); key='one slip' if one_apart(a,b) else f'{d} notes differ'
    if key=='one slip':
        c=[(miss(a,i)==b,w) for i,w in misses(a)]+[(miss(b,i)==a,w) for i,w in misses(b)]
        nxt.append(sum(w for h,w in c if h)/sum(w for _,w in c))
    r=run(a,b)
    if r is None: never+=1
    else: res[key].append(r)
print('never became one:',never)
print(f'one slip apart: chance that the very next slip makes them one: {sum(nxt)/len(nxt):.3f}')
for k in sorted(res):
    v=res[k]; n=sorted(q[0] for q in v); print(f'  {k}: {len(v)} pairs; slips until one: middle {n[len(n)//2]}; movement left {100*sum(q[1] for q in v)/len(v):.0f} in 100; flat or under a tenth left: {100*sum(q[1]<.1 for q in v)/len(v):.0f} in 100')
# wall 6
def plans(n):
    def go(p,m):
        if len(p)==n: yield tuple(p); return
        for c in range(m+1): yield from go(p+[c],max(m,c+1))
    yield from go([],0)
def waits(p):
    d=collections.defaultdict(list)
    for i,c in enumerate(p): d[c].append(i)
    return [[b-a for a,b in zip(v,v[1:])] for v in d.values()]
ok6=lambda p:all(all(a<=b for a,b in zip(w,w[1:])) for w in waits(p))
def never_heavier(p): # for every way of learning: s falls only; extreme ways are steps: s(j)=1 for j<=k else 0
    for k in range(1,8):
        t=0
        for w in waits(p):
            h=len(w)+1
            t+=sum(g*((j+1<=k)-(h-(j+1)<=k)) for j,g in enumerate(w))
        if t>0: return False
    return True
P=list(plans(8)); A=[p for p in P if ok6(p)]; B=[p for p in P if never_heavier(p)]
print(len(P),'plans; keep wall 6 as worded',len(A),'; never heavier than themselves backwards, however fast he learns',len(B),'; the first within the second:',set(A)<=set(B))
for s in ('AABAAABA','AABBAABB','ABACABAC','ABABABAB','ABACADAE','AABACADA','ABABCAB A'.replace(' ',''),'AAAAAAAA'):
    p=[]; m={}
    for c in s: p.append(m.setdefault(c,len(m)))
    print('  ',s,'wall 6 as worded:',ok6(p),' never heavier than backwards:',never_heavier(p))
