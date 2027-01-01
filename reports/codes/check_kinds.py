import numpy as np, collections
rng=np.random.default_rng(11)
def parts(n):
    def go(p,m):
        if len(p)==n: yield tuple(p); return
        for c in range(m+1): yield from go(p+[c],max(m,c+1))
    return list(go([],0))
P4=parts(4); name=lambda p:''.join('ABCDEFG'[c] for c in p)
def mis(x,p): # each group served by its own best tune (its mean)
    t=0
    for c in set(p):
        g=x[[i for i,q in enumerate(p) if q==c]]; t+=((g-g.mean(0))**2).sum()
    return t
def stages(x,P):
    m=[mis(x,p) for p in P]; k=[len(set(p)) for p in P]; out=[]; pr=0.0
    best={}
    for a,b,p in zip(m,k,P):
        if b not in best or a<best[b][0]-1e-15: best[b]=(a,p)
    # lower envelope in price
    ks=sorted(best,reverse=True); cur=ks[0]; res=[best[cur][1]]
    while cur>1:
        c=[((best[j][0]-best[cur][0])/(cur-j),j) for j in ks if j<cur]; q=min(c,key=lambda t:(t[0],t[1])); cur=q[1]; res.append(best[cur][1])
    return res
N=20000; cnt=collections.Counter(); ln=collections.Counter()
for _ in range(N):
    s=stages(rng.normal(size=(4,2)),P4); ln[len(s)]+=1
    for p in s: cnt[name(p)]+=1
print('four verses at random: plan is best at some price, in 100 songs:'); print('  ',{k:round(100*v/N,1) for k,v in cnt.most_common()}); print('   how many plans a song passes through:',{k:round(100*v/N,1) for k,v in sorted(ln.items())})
# F1: two verses at one spot, general misfit table: tunes = any list, misfit random
bad=0
for _ in range(4000):
    T=6; kinds=[0,1,0,2] if rng.random()<.5 else [0,1,2,0]; M=rng.random((3,T)); p=rng.random()*1.5
    best=None
    for mask in range(1,1<<T):
        S=[t for t in range(T) if mask>>t&1]; c=sum(min(M[k][t] for t in S) for k in kinds)+p*len(S)
        if best is None or c<best[0]: best=(c,S)
    ch=[min(best[1],key=lambda t:M[k][t]) for k in kinds]
    for i in range(4):
        for j in range(i): bad+= kinds[i]==kinds[j] and ch[i]!=ch[j]
print('same saying, different tune:',bad,'of 4,000 random songs, prices and misfits')
# F4
bad=0
for _ in range(20000):
    a,b=rng.integers(1,6,2); D=rng.random()*3; p=rng.random()*5
    x=np.array([[0.]]*a+[[D]]*b); one=mis(x,(0,)*(a+b))+p; two=2*p
    bad+=(two<one)!=(D*D*a*b/(a+b)>p)
print('rule D^2 ab/(a+b) > p wrong:',bad,'of 20,000')
# one turn among verses that are not quite alike
for D in (1,2,3,5):
    c=0
    for _ in range(4000):
        x=rng.normal(size=(4,2))*.5; x[2]+=[D,0]; c+='AABA' in [name(p) for p in stages(x,P4)]
    print(f'  third verse turned aside by {D} (the verses differ among themselves by about a half): AABA at some price for {100*c/4000:.0f} in 100')
