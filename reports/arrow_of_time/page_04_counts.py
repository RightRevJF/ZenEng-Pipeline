"""Page 4: the two lines of account, tried on random laws, and the made-up rules of section 3. No song is read."""
import math, random, itertools
from collections import defaultdict
def H(d): return -sum(p*math.log2(p) for p in d.values() if p>0)
def marg(P,f):
    m=defaultdict(float)
    for x,p in P.items(): m[f(x)]+=p
    return m
def I(P,f,g): return H(marg(P,f))+H(marg(P,g))-H(marg(P,lambda x:(f(x),g(x))))
random.seed(11)
# identity on random laws of songs (4 lines, 3 kinds), a random finite hearer (state table), a random belief
w1=w2=0
for _ in range(200):
    songs=list(itertools.product(range(3),repeat=4)); v=[random.random()**4 for _ in songs]; z=sum(v); P={x:a/z for x,a in zip(songs,v)}
    for way in (1,-1):
        Q={x[::way]:p for x,p in P.items()}
        m=random.choice((2,3)); T=[[random.randrange(m) for _ in range(3)] for _ in range(m)]
        def st(past):
            s=0
            for c in past: s=T[s][c]
            return s
        B=[[random.random()+.05 for _ in range(3)] for _ in range(m)]; B=[[b/sum(r) for b in r] for r in B]
        pays=sum(p*sum(-math.log2(B[st(x[:t])][x[t]]) for t in range(4)) for x,p in Q.items())
        news=H(Q); missed=0; mis=0
        for t in range(4):
            hs=H(marg(Q,lambda x:(st(x[:t]),x[t])))-H(marg(Q,lambda x:st(x[:t]))); hp=H(marg(Q,lambda x:x[:t+1]))-H(marg(Q,lambda x:x[:t]))
            missed+=hs-hp; mis+=sum(p*-math.log2(B[st(x[:t])][x[t]]) for x,p in Q.items())-hs
        w1=max(w1,abs(pays-news-missed-mis)); assert missed>-1e-9 and mis>-1e-9
        for t in range(1,4):
            S=lambda x:st(x[:t]); past=lambda x:x[:t]; fut=lambda x:x[t:]
            holds=I(Q,S,past); tog=I(Q,past,fut); use=holds-I(Q,S,fut); mi=tog-I(Q,S,fut)
            w2=max(w2,abs(holds-(tog+use-mi)))
print('identities, worst error %.1e %.1e'%(w1,w2))
# laws of songs as plans, the frugal hearer (least state that misses nothing)
def least(Q,t):
    fut=defaultdict(lambda:defaultdict(float))
    for x,p in Q.items(): fut[x[:t]][x[t:]]+=p
    lab={}
    for a,d in fut.items():
        z=sum(d.values()); lab[a]=tuple(sorted((k,round(v/z,9)) for k,v in d.items()))
    return lambda x:lab[x[:t]]
def account(P,name):
    n=len(next(iter(P))); out=[]
    for way in (1,-1):
        Q=defaultdict(float)
        for x,p in P.items(): Q[x[::way]]+=p
        h=u=g=0
        for t in range(1,n):
            S=least(Q,t); a=I(Q,S,lambda x:x[:t]); b=I(Q,lambda x:x[:t],lambda x:x[t:]); h+=a; g+=b; u+=a-b
        out.append((H(Q),g,h,u))
    print('%-34s news %.2f | together %.2f | holds %.2f fwd %.2f back | useless %.2f fwd %.2f back | arrow %+.2f'%(name,out[0][0],out[0][1],out[0][2],out[1][2],out[0][3],out[1][3],out[0][3]-out[1][3]))
def plan(form,K=4):
    k=sorted(set(form)); P={}
    for v in itertools.product(range(K),repeat=len(k)): P[tuple(v[k.index(c)] for c in form)]=1/K**len(k)
    return P
for f in ('AAAA','ABAB','ABCABC','ABCD','AABA','AABCA'): account(plan(f),' '.join(f))
def rangeplan(m,mid,notes=6):
    P={}; fs=list(itertools.combinations(range(notes),m))
    for a in fs:
        for y in a:
            for z in itertools.product(range(2),repeat=mid): P[(a,)+z+(('end',y),)]=1/(len(fs)*m*2**mid)
    return P
for mid in (0,1,2): account(rangeplan(3,mid),'ends on a note line 1 used, %d between'%mid)
# A54's sign: line 1 stops short or home; if short the next begins as it began, otherwise anywhere (two openings)
P={}
for o in (0,1):
    for s in ('short','home'):
        for o2 in ((o,) if s=='short' else (0,1)): P[((o,s),o2)]=P.get(((o,s),o2),0)+ .25/(1 if s=='short' else 2)
account(P,"A54's sign, two openings")

# causal irreversibility of two three-letter chains (section 3)
def stat(P):
    n=len(P); p=[1/n]*n
    for _ in range(5000): p=[sum(p[i]*P[i][j] for i in range(n)) for j in range(n)]
    return p
def carry(P,p):
    d=defaultdict(float)
    for i,r in enumerate(P): d[tuple(round(v,9) for v in r)]+=p[i]
    return H(d)
for name,P in (("Grok's circling song, one step in ten backwards",[[0,.9,.1],[.1,0,.9],[.9,.1,0]]),("A then B; after B or C a toss",[[0,1,0],[.5,.25,.25],[.5,.25,.25]])):
    p=stat(P); R=[[p[j]*P[j][i]/p[i] for j in range(3)] for i in range(3)]
    print(name,': holds forwards %.3f, backwards %.3f; news a line %.3f and %.3f'%(carry(P,p),carry(R,p),sum(p[i]*H(dict(enumerate(P[i]))) for i in range(3)),sum(p[i]*H(dict(enumerate(R[i]))) for i in range(3))))
