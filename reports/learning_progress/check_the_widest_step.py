# The widest step to the words that come back. Made-up lines and rooms only. Learning progress, 2 Jan 2027.
import random, itertools
r=random.Random(12)
def steps(x): return [abs(a-b) for a,b in zip(x,x[1:])]
def room():                                    # comings needed for a step this wide: never fewer for a wider one
    t=[0]
    for _ in range(12): t.append(t[-1]+r.choice([0,0,1,2,r.randint(0,9)]))
    return t
def sharp(w,c): return [0 if i<w else c+1 for i in range(13)]       # a room that minds only steps of w and up, and needs more than c comings
def held(song,c,t): return max(-(-t[s]//k) for x,k in zip(song,c) for s in steps(x))       # whole singings
def line(n=7,H=8): return [r.randrange(H) for _ in range(n)]
bad=0
for _ in range(4000):
    k=r.randint(2,5);S=[line() for _ in range(k)];c=sorted((r.randint(1,4) for _ in range(k)),reverse=True)
    best=sorted(S,key=lambda x:-max(steps(x)));t=room()
    bad+=held(best,c,t)>min(held(list(p),c,t) for p in itertools.permutations(S))
print('H1a sets of lines 4000, a room that has another giving-out sooner:',bad)
b1=b2=n=0
for _ in range(6000):
    k=r.randint(2,3);c=[r.randint(1,3) for _ in range(k)];x=[line(4) for _ in range(k)];y=[line(4) for _ in range(k)]
    P=[(s,q) for l,q in zip(x,c) for s in steps(l) if s];Q=[(s,q) for l,q in zip(y,c) for s in steps(l) if s]
    ok=all(any(w2>=w and q2<=q for w2,q2 in Q) for w,q in P)
    later=any(held(x,c,t)>held(y,c,t) for t in [room() for _ in range(25)])
    b1+=ok and later
    if not ok:
        n+=1
        b2+=not any(held(x,c,sharp(w,q))>held(y,c,sharp(w,q)) for w,q in P)
print('H1b pairs of tunes 6000: called sure and later for somebody',b1,'| not called sure',n,'and no room built that disagrees',b2)
turn=dif=0
for _ in range(4000):
    a,b=line(),line();A,B=max(steps(a)),max(steps(b))
    if A!=B: dif+=1;turn+=(A>=B)!=(B>=A)
print('H2 songs where the widest steps differ',dif,', verdict turns in',turn)
def verdict(S): return max(steps(S[-1]))>=max(max(steps(l)) for l in S[:-1])
v=0;tot=0;ch=0
for _ in range(1500):
    S=[line() for _ in range(4)];w=verdict(S);v+=w
    for _ in range(20):
        inner=list(range(1,7));q=inner[:];r.shuffle(q);m={0:0,7:7,**dict(zip(inner,q))}
        if q==inner: continue
        tot+=1;ch+=verdict([[m[h] for h in l] for l in S])!=w
print('H3 swaps that turn the verdict',round(ch/tot,2),'| H4 songs by lot that pass',round(v/1500,2))
def walk(n=7):
    x=[r.randrange(8)]
    while len(x)<n: x.append(min(7,max(0,x[-1]+r.choice([0,0,1,-1,1,-1,2,-2,3,-3,4,-4]))))
    return x
v=0;tot=0;ch=0
for _ in range(1500):
    S=[walk() for _ in range(4)];w=verdict(S);v+=w
    for _ in range(20):
        inner=list(range(1,7));q=inner[:];r.shuffle(q);m={0:0,7:7,**dict(zip(inner,q))};tot+=1;ch+=verdict([[m[h] for h in l] for l in S])!=w
print('   the same for lines that go mostly by step: turned',round(ch/tot,2),'| pass',round(v/1500,2))
