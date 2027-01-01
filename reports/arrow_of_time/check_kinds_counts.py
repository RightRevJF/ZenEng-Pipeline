"""Counts: a strike at the mend of A48 (iv), and the second sign of the body response page 5. Made-up points and numbers; no song opened."""
import random, itertools, math
random.seed(6)
P=[(a,tuple(i for i in range(4) if i not in a)) for r in (1,2) for a in itertools.combinations(range(4),r) if r==1 or 0 in a]
d=lambda p,q:math.dist(p,q)
def pairs(g): return list(itertools.combinations(g,2))
W={'squares':lambda X,pt:sum(sum(d(X[i],X[j])**2 for i,j in pairs(g))/len(g) for g in pt),
   'farthest pair':lambda X,pt:max([d(X[i],X[j]) for g in pt for i,j in pairs(g)]+[0]),
   'average pair':lambda X,pt:(lambda v:sum(v)/len(v) if v else 0)([d(X[i],X[j]) for g in pt for i,j in pairs(g)]),
   'neighbours':lambda X,pt:-min(d(X[i],X[j]) for i in pt[0] for j in pt[1])}
print('plans',len(P)); N=20000; dis=0; dis3=0; clear=0; cb=0; cl15=0; cb15=0
for _ in range(N):
    X=[(random.gauss(0,1),random.gauss(0,1)) for _ in range(4)]
    b={k:min(P,key=lambda pt:f(X,pt)) for k,f in W.items()}
    dis+=len(set(b.values()))>1; dis3+=len({b[k] for k in ('squares','farthest pair','average pair')})>1
def clump(m,ratio):
    while True:
        k=random.choice((1,2)); g=random.choice([p for p in P if len(p[0])==k])
        c=(0,0),(random.uniform(1,6),0); X=[None]*4
        for h in (0,1):
            for i in g[h]: X[i]=(c[h][0]+random.gauss(0,.6),random.gauss(0,.6))
        w=max([d(X[i],X[j]) for h in g for i,j in pairs(h)]); a=min(d(X[i],X[j]) for i in g[0] for j in g[1])
        if a>=ratio*w: return X,g
for ratio in (1.0,1.25,1.5,2.0):
    bad={k:0 for k in W}
    for _ in range(4000):
        X,g=clump(4,ratio)
        for k,f in W.items(): bad[k]+=min(P,key=lambda pt:f(X,pt))!=g
    print('across at least',ratio,'times within: misses by way of adding up',bad,'of 4000')
print('random verses: some two of the four ways disagree',round(dis/N,2),'; of the first three',round(dis3/N,2))
# heard
def heard(s,l):
    y=0;t=0
    for v in s: y=v-l*y; t+=y
    return t
print('HEARD, best order of 1..7:',[(l,''.join(map(str,max(itertools.permutations(range(1,8)),key=lambda q:heard(q,l))))) for l in (.2,.5,.8)])
