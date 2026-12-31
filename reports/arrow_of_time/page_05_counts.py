"""Page 5: where the small rule sits on the account. Made-up lines (an opening, and whether it stops short). No song is read."""
import math, itertools, random, sys
from collections import defaultdict
def H(d): return -sum(p*math.log2(p) for p in d.values() if p>0)
def h(p): return 0. if p in(0,1) else -p*math.log2(p)-(1-p)*math.log2(1-p)
def marg(P,f):
    m=defaultdict(float)
    for x,p in P.items(): m[f(x)]+=p
    return m
def I(P,f,g): return H(marg(P,f))+H(marg(P,g))-H(marg(P,lambda x:(f(x),g(x))))
def least(Q,t):
    fut=defaultdict(lambda:defaultdict(float))
    for x,p in Q.items(): fut[x[:t]][x[t:]]+=p
    lab={}
    for a,d in fut.items():
        z=sum(d.values()); lab[a]=tuple(sorted((k,round(v/z,9)) for k,v in d.items()))
    return lambda x:lab[x[:t]]
def rule(K,p,n):
    P={((o,s),):(1/K)*(p if s=='short' else 1-p) for o in range(K) for s in('short','home')}
    for _ in range(n-1):
        Q=defaultdict(float)
        for x,q in P.items():
            for o in ((x[-1][0],) if x[-1][1]=='short' else range(K)):
                for s in('short','home'): Q[x+((o,s),)]+=q*(1 if x[-1][1]=='short' else 1/K)*(p if s=='short' else 1-p)
        P=dict(Q)
    return P
for K,p,n in ((2,.5,4),(3,.5,4),(4,.5,4),(8,.5,3),(2,.75,4),(4,.75,4),(8,.875,3),(6,.3,3)):
    P=rule(K,p,n); res=[]
    for way in(1,-1):
        Q=defaultdict(float)
        for x,q in P.items(): Q[x[::way]]+=q
        for t in range(1,n):
            S=least(Q,t); a=I(Q,S,lambda x:x[:t]); b=I(Q,lambda x:x[:t],lambda x:x[t:]); res.append((way,t,b,a-b,len(set(S(x) for x in Q))))
    f=[r for r in res if r[0]==1]; b=[r for r in res if r[0]==-1]
    print('K',K,'p',p,'together',[round(r[2],3) for r in f],'by hand %.3f'%(p*math.log2(K)),'| for nothing fwd',[round(r[3],3) for r in f],'%.3f'%h(p),'back',[round(r[3],3) for r in b],'%.3f'%((1-p)*math.log2(K)),'| arrow a join %+.3f'%(h(p)-(1-p)*math.log2(K)),'| things to tell apart',f[0][4],b[0][4])
# S4
def proof(K,p): return h(p+(1-p)/K)-(1-p)*h(1/K)
for K,p in ((2,.5),(4,.5),(8,.5),(12,.5),(8,.75),(8,.875)):
    P=rule(K,p,2); same=lambda x:x[0][0]==x[1][0]; st=lambda x:x[0][1]
    print('S4',K,p,'count %.3f hand %.3f'%(I(P,st,same),proof(K,p)),'seven joins %.1f'%(7*proof(K,p)),'against no rule at all: a join %.2f, seven %.1f'%(p*math.log2(K),7*p*math.log2(K)))
# where the arrow turns
for p in (.25,.5,.625,.75,.875): print('turns at K =',round(2**(h(p)/(1-p)),1),'for p',p)
# S5 random memory
random.seed(5); w=0
for _ in range(300):
    songs=list(itertools.product(range(3),repeat=4)); v=[random.random()**3 for _ in songs]; z=sum(v); P={x:a/z for x,a in zip(songs,v)}
    t=2; ker={a:[random.random() for _ in range(3)] for a in itertools.product(range(3),repeat=t)}; ker={a:[c/sum(r) for c in r] for a,r in ker.items()}
    J={(x,s):p*ker[x[:t]][s] for x,p in P.items() for s in range(3)}
    S=lambda y:y[1]; past=lambda y:y[0][:t]; fut=lambda y:y[0][t:]
    holds=I(J,S,past); tog=I(J,past,fut); sf=I(J,S,fut); missed=H(marg(J,lambda y:(past(y),S(y))))+H(marg(J,lambda y:(fut(y),S(y))))-H(marg(J,S))-H(J)
    w=max(w,abs(holds-(tog+(holds-sf)-missed)))
    coin=H(marg(J,S))-holds
print('S5 with a coin in his memory: worst error %.1e (last coin share %.2f bits)'%(w,coin))

# section 2b: inside the line
def notes(K,p,n,mid):  # each line: opening, mid plain notes (always the same), stop
    P={():1.}
    for i in range(n):
        Q=defaultdict(float)
        for x,q in P.items():
            prev=None if i==0 else (x[-(mid+2)],x[-1])
            for o in (range(K) if prev is None or prev[1]=='home' else (prev[0],)):
                a=q*(1/K if prev is None or prev[1]=='home' else 1)
                for s in('short','home'): Q[x+(o,)+('.',)*mid+(s,)]+=a*(p if s=='short' else 1-p)
        P=dict(Q)
    return P
for K,p,mid in ((2,.5,1),(4,.5,1),(8,.5,1),(4,.75,2)):
    P=notes(K,p,3,mid); N=len(next(iter(P))); r={}
    for way in(1,-1):
        Q=defaultdict(float)
        for x,q in P.items(): Q[x[::way]]+=q
        for t in range(1,N):
            S=least(Q,t); u=I(Q,S,lambda x:x[:t])-I(Q,lambda x:x[:t],lambda x:x[t:]); r[(way,t if way==1 else N-t)]=u
    L=mid+2
    print('K',K,'p',p,'| at each join, for nothing (as sung, backwards, arrow):',[('LINE' if t%L==0 else 'note',round(r[(1,t)],2),round(r[(-1,t)],2),round(r[(1,t)]-r[(-1,t)],2)) for t in range(1,N)],'| sum %.2f'%sum(r[(1,t)]-r[(-1,t)] for t in range(1,N)))
