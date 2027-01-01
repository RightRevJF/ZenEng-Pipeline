"""Counts: if what came before TAKES AWAY from what comes now (body response, 1 Jan 01:42). Made-up numbers; no song opened."""
import itertools,random
def one(s,mu,lam):
    x=0;r=[]
    for v in s: r.append(v-mu*x); x=lam*(x+v)
    return r
def two(s,lam):
    y=0;r=[]
    for v in s: y=v+lam*y; r.append(y)
    return r
random.seed(2); b1=b2=f1=0; N=400
for _ in range(N):
    n=random.randint(3,6); s=[random.random() for _ in range(n)]; lam=random.uniform(.1,.95); mu=random.uniform(.05,.9)
    P=list(itertools.permutations(s)); M=max(max(one(q,mu,lam)) for q in P); b1+=M>max(s)+1e-12
    f1+=any(max(one(q,mu,lam))<M-1e-12 for q in P if q[0]==max(s))
    b2+=max(max(two(q,-lam)) for q in P)>max(s)+1e-12
print('(i) a peak above the strongest line:',b1,'of',N,'; strongest first not a best peak:',f1,'| (ii) above it:',b2)
S=list(range(1,8)); P=list(itertools.permutations(S))
for mu,lam in ((.3,.5),(.3,.8),(.1,.8)):
    out=[]
    for a in (0,.1,.3,.5,1,2,5):
        q=max(P,key=lambda q:sum(one(q,mu,lam))/len(q)+a*max(one(q,mu,lam))); out.append((a,''.join(map(str,q))))
    print('average + a*peak, mu',mu,'lam',lam,out)
# shape: after the top, rising; before it?
bad=0;T=0;ex=None
for _ in range(600):
    n=random.randint(3,6); s=[random.random() for _ in range(n)]; lam=random.uniform(.05,.97); mu=random.uniform(.02,.6); a=random.uniform(0,4)
    q=max(itertools.permutations(s),key=lambda q:sum(one(q,mu,lam))/n+a*max(one(q,mu,lam))); r=one(q,mu,lam); p=r.index(max(r)); T+=1
    t=q[p+1:]; ok=all(x<y for x,y in zip(t,t[1:])) and q[p]==max(s)
    if not ok: bad+=1; ex=(sorted(s).__len__(),[sorted(s).index(v)+1 for v in q],round(mu,2),round(lam,2),round(a,2))
print('not (strongest at the peak, and rising after it):',bad,'of',T,ex)
