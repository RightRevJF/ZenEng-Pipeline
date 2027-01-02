"""One law under four of the formulas on the notes: the notes may do a thing (S: the places where they do it) only where the words give leave (R). Without leave = S \\ R; leave not used = R \\ S. Made-up plans only.
FORECASTS, all by hand before the run:
 L1 the join, without a clock. For every cut c: how many joins at least c long stand where the thought runs on. x has no more than y at every cut <=> x is no heavier for EVERY hearer, however the cost grows with the length (any c(T) that never falls, also one that does not grow at all). No exception.
 L2 and the same joins in the other order of openness (longest where nothing is open) have the fewest at every cut at once. No exception.
 L3 joins of four lengths, three of seven places open: of two tunes with the same joins in another order, fewer than 1 in 4 pairs are left undecided.
 P1 a tune points once (arrow of time): how sure = 1/(1 + without leave) if leave is used, else 0, for every plan of up to seven lines and every pair.
 B1 begin apart (deep reading): nobody is lost <=> nothing without leave (alike only where the words tell them apart), for every plan of up to six lines and every way of stepping it; and more without leave never brings more lines home.
 C1 any prices, above nothing, for 'without leave' and for 'leave not used': the best S is R and no other; so 'nowhere' wins only if the words give leave nowhere and 'everywhere' only if everywhere.
 T1 turned about (leave where there was none and none where there was), for tunes that do the thing equally often, every verdict turns over."""
import random,itertools
r=random.Random(9)
def forms(n):
    def rec(p,k):
        if len(p)==n: yield p; return
        for x in range(k+1): yield from rec(p+(x,),max(k,x+1))
    yield from rec((0,),1)
bad=best=dec=und=tie=0; N=20000
for _ in range(N):
    n=7; o=[1]*3+[0]*4; r.shuffle(o); V=[r.choice([1,2,3,4]) for _ in range(n)]; x=V[:]; y=V[:]; r.shuffle(x); r.shuffle(y)
    cnt=lambda T:[sum(a>=c and b for a,b in zip(T,o)) for c in (1,2,3,4)]; cx,cy=cnt(x),cnt(y); le=all(a<=b for a,b in zip(cx,cy)); ge=all(a>=b for a,b in zip(cx,cy))
    ok=True
    for k in range(5): g=(lambda T:sum(b*(a>=k) for a,b in zip(T,o))) if k else (lambda T:sum(o)); ok&=g(x)<=g(y)
    for _ in range(20): s=[r.random()*r.choice([0,1]) for _ in range(4)]; C=[0]+list(itertools.accumulate(s)); ok&=sum(b*C[a] for a,b in zip(x,o))<=sum(b*C[a] for a,b in zip(y,o))+1e-9
    bad+=ok!=le; tie+=le and ge; dec+=le!=ge; und+=(not le) and (not ge)
    z=[0]*n
    for i,t in zip(sorted(range(n),key=lambda i:o[i]),sorted(V,reverse=True)): z[i]=t
    best+=not all(a<=b for a,b in zip(cnt(z),cx))
print('L1 exceptions',bad,'| L2',best,'| L3 decided',round(dec/N,3),'alike',round(tie/N,3),'undecided',round(und/N,3))
e=0
for n in range(2,8):
    for f in forms(n):
        for b in range(1,n):
            S={i for i in range(b) if f[i]==f[b]}
            for a in range(b): R={a}; sure=1/len(S) if a in S else 0; e+=abs(sure-((1/(1+len(S-R))) if R<=S else 0))>1e-12
print('P1 exceptions',e); e=m=0
for n in range(2,7):
    for cuts in itertools.product((0,1),repeat=n-1):
        st=[0]
        for c in cuts: st.append(st[-1]+c)
        res=[]
        for f in forms(n):
            W=frozenset((i,j) for i in range(n) for j in range(i+1,n) if f[i]==f[j] and st[i]==st[j]); home=len({(s,x) for s,x in zip(st,f)}); e+=(home==n)!=(not W); res.append((W,home))
        for (W,h),(W2,h2) in r.sample(list(itertools.product(res,res)),min(300,len(res)**2)): m+=W<=W2 and h<h2
print('B1 exceptions',e,m); e=t=0
for _ in range(3000):
    n=6; R={i for i in range(n) if r.random()<.5}; a,b=r.uniform(.01,1),r.uniform(.01,1); c=lambda S,R:a*len(S-R)+b*len(R-S); A=[set(s) for k in range(n+1) for s in itertools.combinations(range(n),k)]; lo=min(c(S,R) for S in A); w=[S for S in A if c(S,R)<lo+1e-9]; e+=w!=[R]
    k=r.randint(1,5); S1,S2=set(r.sample(range(n),k)),set(r.sample(range(n),k)); Q=set(range(n))-R; d,d2=c(S1,R)-c(S2,R),c(S1,Q)-c(S2,Q); t+=abs(d+d2)>1e-9
print('C1 exceptions',e,'| T1',t)
