import numpy as np, itertools
F=200; m=4; P=1/np.arange(1,F+1); P/=P.sum(); lg=np.log2
def song(rng):
    hab=rng.integers(40,F,2); L=[]
    for _ in range(3):
        while True:
            l=rng.choice(F,m,p=P); k=rng.random(m)<.5; l[k]=rng.choice(hab,k.sum())
            if k.any(): break
        L.append(tuple(l))
    L.append(tuple(rng.choice(F,m,p=P)))            # plain
    L.append(tuple(rng.integers(40,F,m)))           # strange, no kin
    return L
def lean(x,rest,a,place):
    # place: figures tied to their places
    t=0
    for i,f in enumerate(x):
        c=sum(r[i]==f for r in rest) if place else sum(r.count(f) for r in rest); N=len(rest) if place else len(rest)*m
        t+=lg((c/P[f]+a)/(N+a))
    return t
def both(L,a,place):
    A=[];B=[]
    for i,x in enumerate(L):
        rest=[r for j,r in enumerate(L) if j!=i and r!=x]
        A.append(lean(x,rest,a,place)); B.append(min(lean(x,rest[:j]+rest[j+1:],a,place) for j in range(len(rest))))
    return np.array(A),np.array(B)
S=lambda x:-sum(lg(P[f]) for f in x)
for place in (False,True):
  for a in (1,10,100):
    rng=np.random.default_rng(3); n=2000; r=np.zeros(8)
    for _ in range(n):
        L=song(rng); A,B=both(L,a,place); s=np.array([S(x) for x in L])
        r[0]+=s[A.argmax()]>s.mean(); r[1]+=A.argmax()<3; r[2]+=B.argmax()<3
        y=list(L[4]); y[rng.integers(m)]=rng.choice(F,p=P); L2=L+[tuple(y)]
        if L2[5]==L2[4]: r[3]+=1; continue
        A,B=both(L2,a,place); r[4]+=A.argmax()>=4; r[5]+=B.argmax()<3
        if place: # best line of all, place by place
            def best(rest): 
                w=[max(range(F),key=lambda f:sum(q[i]==f for q in rest)/P[f]) for i in range(m)]; return w
            b=best(L); r[6]+=max(sum(u==v for u,v in zip(b,q)) for q in L)>=m-1
            # mended: best under the least, search over pieces present in the song
            cand=[sorted({q[i] for q in L}) for i in range(m)]; bl=None
            if _<200:
                for x in itertools.product(*cand):
                    v=min(lean(x,L[:j]+L[j+1:],a,True) for j in range(len(L)))
                    if bl is None or v>bl[0]: bl=(v,x)
                r[7]+=max(sum(u==v for u,v in zip(bl[1],q)) for q in L)>=m-1
    print(f'figures {"tied to places" if place else "anywhere"}, stubborn {a}: most leaned on is dearer than the mean {100*r[0]/n:.0f}; is a habit line {100*r[1]/n:.0f}, mended {100*r[2]/n:.0f} | with a near copy of the strange line: one of that pair tops {100*r[4]/n:.0f}; mended, a habit line tops {100*r[5]/n:.0f}'+(f' | best line is a line of the song but for one figure: {100*r[6]/n:.0f}, mended {100*r[7]/200:.0f}' if place else ''))
