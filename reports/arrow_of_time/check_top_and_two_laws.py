"""Arrow of time, 1 Jan 2027: the table of first principles' NOTE_the_high_note_and_the_turn (11:09) worked again, and learning progress's two laws (NOTE_how_soon, section 4, 10:13). Made-up lines only.
Written from the pages' words, before reading high_note_and_turn_2.py."""
import itertools, random
from fractions import Fraction as F
from collections import Counter
L=[x for x in itertools.product(range(5),repeat=6) if x[-1]==0 and all(abs(a-b)<=2 for a,b in zip(x,x[1:]))]
P=[(a,b) for a,b in itertools.combinations(L,2) if max(a)==max(b) and sum(u!=v for u,v in zip(a,b))<=2]
print(len(L),"lines",len(P),"pairs")
last=lambda x:max(i for i,v in enumerate(x) if v==max(x))
settle=lambda x,T:all(x[i+1]<=x[i] for i in range(T,5))
Q=lambda x,T:last(x)<T and settle(x,T); W=lambda x,T:last(x)>=T
top=lambda x,T:max(x[T:])-max(x[:T]); ave=lambda x,T:F(sum(x[T:]),6-T)-F(sum(x[:T]),T)
for nm,f in (("average",ave),("top",top)):
    V={(x,T):f(x,T) for x in L for T in range(1,5)}; n=t=0; c={"forward":Counter(),"back":Counter()}; why=Counter()
    for a,b in P:
        for T in range(1,5):
            n+=1; d=V[a,T]-V[b,T]; t+=d==0
            for k,g,s in (("forward",W,1),("back",Q,-1)):
                if g(a,T)!=g(b,T):
                    w=1 if g(a,T) else -1; e=s*d*w; c[k]["same" if e>0 else "against" if e<0 else "tied"]+=1
                    if nm=="top" and k=="back" and e<=0: l=b if g(a,T) else a; why["loser: top before the turn, but lifts again" if last(l)<T else "loser: top after"]+=1
    print(nm,"tied",round(100*t/n),"in 100 |",{k:{u:round(100*v/sum(z.values())) for u,v in z.items()} for k,z in c.items()},"|",dict(why))
print("lines that end at home:",sum(x[-1]==0 for x in L),"of",len(L))
# the two laws
falls=lambda x:sorted((a-b for a,b in zip(x,x[1:]) if a>b),reverse=True)+[0,0]
def rule(x):
    h,l=max(x),min(x); return x.count(h)==1 and x.count(l)==1 and x.index(l)==x.index(h)+1
R=random.Random(7); bad=Counter(); rider=Counter()
def line(ok):
    while True:
        n=R.randint(5,9); x=[R.randint(-3,5) for _ in range(n)]
        if R.random()<.6: m=R.randint(-1,1); x=[max(m-1,min(m+2,v)) for v in x]
        if max(x)>min(x) and rule(x)==ok: return x
for _ in range(20000):
    K=[line(True) for _ in range(6)]; B=line(False); C=min(max(x)-min(x) for x in K); ks=range(1,12)
    fit1=[k for k in ks if all(falls(x)[0]>=k for x in K)]; one=lambda x,k:sum(f>=k for f in falls(x))==1; fit2=[k for k in ks if all(one(x,k) for x in K)]
    bad["law 1"]+=any(falls(B)[0]<k for k in fit1)!=(falls(B)[0]<C); s2=max(falls(x)[1] for x in K); bad["law 2"]+=bool(fit2)!=(s2<C)
    if fit2: rider["fits the kept lines"]+=1; rider["and finds the broken one wanting"]+=any(not one(B,k) for k in fit2)
print("exceptions in 20,000 tunes:",dict(bad),"| 'just one':",dict(rider))
muse=[[0,1,0,2,3,-2,-1,0],[1,2,1,0,1,2,4,-2,0,1,0],[0,-1,0,1,0,1,2,3,-2,0],[2,1,0,1,0,1,4,-1,0,1,0],[0,0,0,1,-1,0,0],[1,1,1,2,0,1,1]]; broken=[0,1,2,3,0,1,-2,0]
for nm,K in (("the Muse's",muse),("second line home at a leap",[muse[0],[1,2,0,1,2,4,-2,0,1,0]]+muse[2:])):
    print(nm,"| all keep the rule:",all(map(rule,K)),"| narrowest compass",min(max(x)-min(x) for x in K),"| widest second fall",max(falls(x)[1] for x in K),"| broken line's falls",falls(broken)[:2])
