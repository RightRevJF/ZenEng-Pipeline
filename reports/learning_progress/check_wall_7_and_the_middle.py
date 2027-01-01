import random,itertools
from functools import lru_cache
def weight(line,have):
    n=len(line);best=[0]+[99]*n
    for i in range(1,n+1):
        best[i]=best[i-1]+1
        for h in have:
            k=len(h)
            if k<=i and line[i-k:i]==h and best[i-k]+1<best[i]: best[i]=best[i-k]+1
    return best[n]
def hear(song,R,T):
    """for each coming: (followed?, cold weight, weight when it came)"""
    n={};have=set();out=[]
    for l in song:
        w=weight(l,have);ok=w<=R;out.append((ok,weight(l,()),w))
        if ok:
            n[l]=n.get(l,0)+1
            if n[l]>=T: have.add(l)
    return out
served=lambda song,R,T:any(ok and c>R for ok,c,w in hear(song,R,T))
H=[(R,T) for R in range(1,9) for T in(1,2,3,4,99)]
r=random.Random(3);ex=dict(a=0,a_all=0,loop=0,round=0,strangers=0,lucky=0,none=0,band=0,f4=0,f4more=0);N=4000
for _ in range(N):
    A=tuple(r.randrange(7) for _ in range(r.randint(2,4)))
    B=A+tuple(r.randrange(7) for _ in range(r.randint(1,2)))
    if r.random()<.5:B=B+A
    def stranger():return tuple(r.randrange(7) for _ in range(len(B)))
    S=[stranger() for _ in range(3)]
    for h in H:
        x=hear((A,A,B,A),*h);y=hear((A,B,A,A),*h)
        fx=x[2][0];fy=y[1][0]
        ex['a']+=fy and not fx
        ex['a_all']+=all(o for o,_,_ in y) and not all(o for o,_,_ in x)
        ex['loop']+=served((A,)*4,*h)
        ex['round']+=served((S[0],S[1],S[0],S[1]),*h)
        ex['strangers']+=served((A,S[0],S[1],S[2]),*h) and not any(A==s[i:i+len(A)] for s in S for i in range(len(s)))
        ok,c,w=x[2]; ex['band']+=(w<=h[0]<c)!=(ok and c>h[0])
        p=served((A,A,B,A),*h);q=served((A,A,A,B),*h);ex['f4']+=p and not q;ex['f4more']+=q and not p
    ex['none']+=not any(served((A,A,B,A),*h) for h in H)
print('songs',N,'hearers each',len(H));print(ex)
A=(0,2,4);B=(0,2,4,5,0,2,4)
print('one song: A',A,'B',B,'cold',weight(B,()),'when it comes',weight(B,{A}))
for s,nm in(((A,A,B,A),'AABA'),((A,B,A,A),'ABAA'),((A,A,A,B),'AAAB'),((A,)*4,'AAAA')):print(nm,'serves',[h for h in H if served(s,*h)])
