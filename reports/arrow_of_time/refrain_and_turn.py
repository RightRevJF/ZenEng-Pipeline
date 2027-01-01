"""Arrow of time, 1 Jan 2027. Forecasts: FORECAST_the_refrain_must_not_know_the_ending.md (pushed first). Made-up chances only.
Two readings or more of a refrain; r the one it turns out to have. Each line speaks for each reading by a likelihood; the hearer keeps his chances straight."""
import random, math
R=random.Random(11); log=math.log2
def song(k,n=8,strong=True):
    p=[R.random()+.05 for _ in range(k)]; s=sum(p); p=[x/s for x in p]
    L=[[math.exp(R.gauss(0,.5)) for _ in range(k)] for _ in range(n)]
    if strong: L[R.randrange(2,n)]=[math.exp(R.uniform(2,4)) if j==0 else 1.0 for j in range(k)]      # reading 0 is r
    return p,L
def walk(p,L,tune=None):
    q=p[:]; out=[]
    for l in ([tune] if tune else [])+L:
        z=[a*b for a,b in zip(q,l)]; s=sum(z); z=[a/s for a in z]; out.append(log(z[0]/q[0])); q=z
    return out,q[0]
bad=0
for _ in range(10000):
    k=R.randint(2,5); p,L=song(k,R.randint(3,10),R.random()<.5); t=[math.exp(R.gauss(0,1)) for _ in range(k)]; o,e=walk(p,L,t); bad+=abs(sum(o)-(log(1/p[0])-log(1/e)))>1e-9
print("F1 exceptions in 10,000:",bad)
N=20000; less=more=same=0; sh=[0,0,0]; first=None
for _ in range(N):
    k=R.randint(2,4); p,L=song(k); o0,_e=walk(p,L); F=[4.0]+[1.0]*(k-1); A=[.25]+[1.0]*(k-1); of=walk(p,L,F)[0][1:]; oa=walk(p,L,A)[0][1:]
    i=max(range(8),key=o0.__getitem__); less+=of[i]<o0[i]; more+=oa[i]>o0[i]; same+=i==max(range(8),key=of.__getitem__)==max(range(8),key=oa.__getitem__)
    for j,o in enumerate((of,o0,oa)): sh[j]+=o[i]
print("F2 the turn does less if the tune speaks for r:",round(100*less/N,1),"| more if it speaks against:",round(100*more/N,1),"| bits at the turn, tune for / neither / against:",[round(x/N,2) for x in sh])
print("F4 same line with all three tunes:",round(100*same/N,1))
miss=found=M=0
for _ in range(20000):
    k=2; p,L=song(k,8,False); L=[[math.exp(R.gauss(0,.15)) for _ in range(k)] for _ in range(8)]; a,b=sorted(R.sample(range(8),2)); H=[math.exp(R.uniform(2,4)),1.0]; M+=1
    def read(S):      # the hint counts once, whoever gives it
        q=p[:]; out=[]; known=False
        for i in S:
            l=[x for x in L[i]]
            if i in (a,b) and not known: l=[x*y for x,y in zip(l,H)]; known=True
            z=[x*y for x,y in zip(q,l)]; s=sum(z); z=[x/s for x in z]; out.append(log(z[0]/q[0])); q=z
        return out,q[0]
    o,e=read(range(8)); found+=max(range(8),key=o.__getitem__)==a
    c=[log(e/read([i for i in range(8) if i!=j])[1]) for j in range(8)]; miss+=max(range(8),key=c.__getitem__) not in (a,b) or max(c)<.5*o[a]
print("F3 a hint given twice: covering misses it in",round(100*miss/M,1),"| line by line finds the first in",round(100*found/M,1))
