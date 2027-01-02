"""Keep to the cheap way, and break it only on the word that matters. First principles, 2 Jan 2027. Made-up lines only.
A line of notes on a few heights. Pegs: its first note, its last, and the notes on the words the writer names.
Going from height a to height b costs |F(b) - F(a)|, F any rising function: any voice for which further is never cheaper.
Needless = what the line costs over the cheapest line through the same pegs.
FORECASTS, written before the one run:
 N1 (proved) nothing needless for ANY voice <=> between pegs the line goes one way only. No exception.
 N2 (proved) x no more needless than y for EVERY voice <=> at every height between two notes, x has no more needless crossings of it than y. No exception either way.
 N3 lines of eight notes on seven heights, one named word, the fifth: between 1 and 4 in 100 have nothing needless.
 N4 two lines drawn by lot, one named word: in 40 to 70 of 100 pairs every voice agrees which is the less needless (ties apart).
 N5 (proved) two lines that each turn once, on different words: name the one word and the one line is clean and the other not; name the other and it is the other way about.
 N6 the swap test, on clean lines of eight notes that turn on the named word: the inner heights changed about spoil them in over 80 of 100.
 N7 clean, and the steps between pegs as even as can be: at most 2000 lines of the 5,764,801.
"""
import itertools, random
random.seed(4); H=7
def need(l,peg,F=None):
    F=F or list(range(H)); s=0; p=sorted({0,len(l)-1}|set(peg))
    for a,b in zip(p,p[1:]): s+=sum(abs(F[l[i+1]]-F[l[i]]) for i in range(a,b))-abs(F[l[b]]-F[l[a]])
    return s
def cross(l,peg): return [need(l,peg,[1 if h>c else 0 for h in range(H)]) for c in range(H-1)]
def oneway(l,peg):
    p=sorted({0,len(l)-1}|set(peg))
    return all(all(x<=y for x,y in zip(l[a:b],l[a+1:b+1])) or all(x>=y for x,y in zip(l[a:b],l[a+1:b+1])) for a,b in zip(p,p[1:]))
def voice():
    f=[0]
    for _ in range(H-1): f.append(f[-1]+random.choice([.01,.2,1,1,3,20])*random.random())
    return f
rl=lambda n=8:[random.randrange(H) for _ in range(n)]
b1=b2=0
for _ in range(40000):
    l=rl(); pg=random.sample(range(1,7),random.randint(0,2)); b1+= (need(l,pg,voice())<1e-9)!=oneway(l,pg)
settled=opp=level=0
for _ in range(20000):
    x,y=rl(),rl(); cx,cy=cross(x,[4]),cross(y,[4]); le=all(a<=b for a,b in zip(cx,cy)); ge=all(a>=b for a,b in zip(cx,cy))
    d=[need(x,[4],v)-need(y,[4],v) for v in [voice() for _ in range(8)]+[[1e-3*h+(h>c) for h in range(H)] for c in range(H-1)]]
    if le and max(d)>1e-9 and not any(a<b for a,b in zip(cx,cy)) is False and False: b2+=1
    if le: b2+= max(d)>1e-9
    if ge: b2+= min(d)<-1e-9
    if not le and not ge: b2+= not(max(d)>1e-9 and min(d)<-1e-9); opp+=1
    elif le and ge: level+=1
    else: settled+=1
print('N1 exceptions',b1,'| N2 exceptions',b2,'| N4 settled',settled/200,'level',level/200,'voices differ',opp/200)
def ways(n,even=False):
    """number of one-way stretches of n steps from a to b"""
    from functools import lru_cache
    W={}
    for a in range(H):
        for b in range(H):
            D=abs(a-b)
            import math
            W[a,b]= math.comb(D+n-1,n-1) if not even else math.comb(n,D%n)
    return W
for ev in (False,True):
    A,B=ways(4,ev),ways(3,ev); print('N7' if ev else 'N3',sum(A[a,c]*B[c,b] for a in range(H) for b in range(H) for c in range(H)),'of',H**8, '' if ev else round(100*sum(A[a,c]*B[c,b] for a in range(H) for b in range(H) for c in range(H))/H**8,2))
t=0
def arch(k):
    while 1:
        l=rl()
        if oneway(l,[k]) and not oneway(l,[]) and (l[k-1]-l[k])*(l[k+1]-l[k])>0: return l
b5=0
for _ in range(300):
    i,j=random.sample(range(2,6),2); x,y=arch(i),arch(j)
    b5+= not(need(x,[i])==0<need(y,[i]) and need(y,[j])==0<need(x,[j]))
print('N5 exceptions',b5)
sp=n=0
while n<1500:
    l=arch(4); inn=sorted({h for h in l}-{max(l),min(l),l[-1]})
    if len(inn)<2: continue
    q=inn[:]; random.shuffle(q)
    if q==inn: continue
    m=dict(zip(inn,q)); n+=1; sp+= not oneway([m.get(h,h) for h in l],[4])
print('N6 spoiled',round(100*sp/n,1))
