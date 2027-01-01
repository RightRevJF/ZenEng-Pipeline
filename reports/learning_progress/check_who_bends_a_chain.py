import numpy as np, itertools
rng=np.random.default_rng(11)
def stat(T):
    n=len(T); A=np.vstack([T.T-np.eye(n),np.ones(n)]); return np.linalg.lstsq(A,np.r_[np.zeros(n),1],rcond=None)[0]
tv=lambda a,b:.5*abs(a-b).sum()
# by hand: Navarro's first case
c=np.array([11/21,3/13]);m=np.array([1/11,2/3]);E=(c*m).sum()/c.sum();print('Navarro 1: end',round(E,4),'plain',round(m.mean(),3),'each kind sings',np.round((1-c)*E+c*m,4))
# simulate it too
y=np.full(100000,5)
for _ in range(60):
    k=rng.integers(0,2,len(y)); a=np.where(k==0,1,2)+y; b=np.where(k==0,10,1)+10-y; y=rng.binomial(10,rng.beta(a,b))
print('  simulated',y.mean()/10)
p,d=.142,.069;print('Navarro 2 (jury): formula',round((.4+p)/(1+p+d),4),'they print about .43')
# F1
n=125;w=np.array([.5,.3,.2]);cc=np.array([.05,.3,.9]);P=rng.dirichlet(np.full(n,.3),3)
T=sum(w[i]*((1-cc[i])*np.eye(n)+cc[i]*np.tile(P[i],(n,1))) for i in range(3));f=(w*cc)@P/(w*cc).sum()
print('F1 exact: miss',tv(stat(T),f),'; plain average misses by',round(tv(f,w@P),3))
# by lot, one long chain
S=0;cnt=np.zeros(n)
ks=rng.choice(3,2000000,p=w);own=rng.random(2000000)<cc[ks];draw=[iter(rng.choice(n,2000000,p=P[i])) for i in range(3)]
for k,o in zip(ks,own):
    if o:S=next(draw[k])
    cnt[S]+=1
print('   by lot, two million hands: miss',round(tv(cnt/cnt.sum(),f),4))
# F2
print('F2 nothing of the first left after 1000 hands, in chains of 1000:',round(1000*.99**1000,4),'; half gone after',round(np.log(.5)/np.log(.99)),'hands')
# F3: Bayes, one noisy hearing: what is handed is the line with slips (each note to a neighbouring height), posterior sampled
L=list(itertools.product(range(5),repeat=3))
def slip(e):
    M=np.zeros((5,5))
    for i in range(5):
        nb=[j for j in(i-1,i+1) if 0<=j<5]; M[i,i]=1-e
        for j in nb:M[i,j]=e/len(nb)
    return np.kron(np.kron(M,M),M)
res=[]
for t in range(200):
    e=rng.choice([.05,.1,.2,.3]);Q=slip(e);K=rng.integers(2,5);w=rng.dirichlet(np.ones(K));al=rng.choice([.05,.3,1,5],K);P=np.array([rng.dirichlet(np.full(n,a)) for a in al])+1e-9;P/=P.sum(1,keepdims=True)
    Ts=[]
    for i in range(K):
        post=(P[i][:,None]*Q);post/=post.sum(0,keepdims=True)   # post[h,data]
        Ts.append(Q@post.T)                                     # true line -> heard with slips -> chosen
    s=stat(sum(w[i]*Ts[i] for i in range(K)))
    chk=max(tv(stat(Ts[i]),P[i]) for i in range(K)) if t<20 else 0
    # c: how far his line goes with his own list and not with what was handed: 1 - average over eigen = trace based
    c=np.array([1-(np.trace(Ts[i])-1)/(n-1) for i in range(K)])
    c2=np.array([1-(s@np.diag(Ts[i])-s@P[i])/(1-s@P[i]) for i in range(K)])
    g=lambda c:(w*c)@P/(w*c).sum()
    res.append((tv(s,g(c)),tv(s,g(c2)),tv(s,w@P),chk))
r=np.array(res);print('F3 single-kind chains end at their own list, worst miss',r[:,3].max());print('   formula misses: median, 9 in 10, worst',np.round(np.quantile(r[:,0],[.5,.9,1]),3),'(c by the line handed)',np.round(np.quantile(r[:,1],[.5,.9,1]),3),'plain average',np.round(np.quantile(r[:,2],[.5,.9,1]),3));print('   nearer than the plain average:',(r[:,0]<r[:,2]).mean(),(r[:,1]<r[:,2]).mean())
# F4: always the likeliest; Navarro's own: 95 flat Beta(1,1), 5 Beta(100,1)
y=np.full(20000,5)
for g in range(1,401):
    k=rng.random(len(y))<.05; a=np.where(k,100,1)+y; b=1+10-y; mode=(a-1)/(a+b-2); y=rng.binomial(10,np.clip(mode,0,1))
    if g in(20,100,400):print('F4 hands',g,'average',round(y.mean()/10,3),'all ten',round((y==10).mean(),3))
y=np.full(20000,5)
for g in range(1,401):
    k=rng.random(len(y))<.05; a=np.where(k,100,1)+y; b=1+10-y; y=rng.binomial(10,rng.beta(a,b))
c=np.array([101/111,2/12]);m=np.array([100/101,.5]);w=np.array([.05,.95]);print('  the same by chance: simulated',round(y.mean()/10,3),'formula',round((w*c*m).sum()/(w*c).sum(),3),'plain average',round((w*m).sum(),3))
