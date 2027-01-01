"""Arrow of time, 1 Jan 2027: first principles' candidate 19, section 3, worked again from the page's words before its script was read. Made-up letters only.
A form = which lines are the same. Two songs are compared when their lines are sung equally often (same multiplicities). wait = places from one singing to the next.
x lighter for everybody <=> for every t the waits after a line's first t singings... i.e. partial sums over j<=t of (all j-th waits) are no greater, and somewhere less."""
import itertools, random
from collections import defaultdict, Counter
def forms(n):
    def go(p,m):
        if len(p)==n: yield tuple(p); return
        for v in range(m+1): yield from go(p+[v],max(m,v+1))
    yield from go([],0)
def waits(f):
    g=defaultdict(int); last={}; k=Counter()
    for i,v in enumerate(f):
        if v in last: k[v]+=1; g[k[v]]+=i-last[v]
        last[v]=i
    return g
def part(f,n):
    g=waits(f); s=0; out=[]
    for t in range(1,n): s+=g[t]; out.append(s)
    return tuple(out)
rel=lambda a,b: "alike" if a==b else "settled" if all(x<=y for x,y in zip(a,b)) or all(x>=y for x,y in zip(a,b)) else "unsettled"
name=lambda f:"".join("ABCDEFGH"[v] for v in f)
first=None
for n in range(4,9):
    G=defaultdict(Counter); ex={}
    for f in forms(n):
        p=part(f,n); G[tuple(sorted(Counter(f).values()))][p]+=1; ex.setdefault((tuple(sorted(Counter(f).values())),p),f)
    c=Counter(); opp=0
    for m,C in G.items():
        it=list(C.items())
        for (a,x) in it: c["alike"]+=x*(x-1)//2
        for (a,x),(b,y) in itertools.combinations(it,2):
            r=rel(a,b); c[r]+=x*y
            if r=="unsettled":
                if first is None: first=(n,name(ex[m,a]),name(ex[m,b]))
                j=max(m)-2; opp+=x*y*((a[0]-b[0])*(a[j]-b[j])<0)
    tot=sum(c.values()); print(n,"lines:",{k:f"{100*c[k]/tot:.1f}" for k in ("settled","alike","unsettled")},"of",tot,"| unsettled",c["unsettled"],"| quickest against slowest opposite",opp)
print("first unsettled:",first, [waits(tuple("ABCDEFGH".index(z) for z in w)) for w in ("AABCA","ABAAC")])
# the law itself: random never-growing s against the partial sums, both ways
R=random.Random(3); F=[f for f in forms(6)]; bad=0; seen=Counter()
for _ in range(3000):
    a,b=R.sample(F,2)
    if sorted(Counter(a).values())!=sorted(Counter(b).values()): continue
    ga,gb=waits(a),waits(b); r=rel(part(a,6),part(b,6)); S=[sorted((R.random()**3 for _ in range(6)),reverse=True) for _ in range(60)]+[[1]*t+[0]*(6-t) for t in range(1,7)]
    d=[sum((ga[j+1]-gb[j+1])*s[j] for j in range(6)) for s in S]; both=max(d)>1e-12 and min(d)<-1e-12
    seen[r]+=1; bad+=both!=(r=="unsettled")
print("law tried on",dict(seen),"exceptions",bad)
