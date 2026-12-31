"""PAGE_01 3 (iii) for ties of every kind: the bound, and the song fixed by what is carried at the cuts. Made-up plans only."""
import math,random,itertools
def carry(code,n):
    out=[]
    for t in range(1,n):
        fut={}
        for x in code: fut.setdefault(x[:t],set()).add(x[t:])
        out.append(len(set(frozenset(v) for v in fut.values())))
    return out
random.seed(3); bad=uniq=diff=N=0
for _ in range(6000):
    q=random.choice((2,3)); n=random.randint(3,7); allw=list(itertools.product(range(q),repeat=n))
    code=random.sample(allw,random.randint(2,min(30,len(allw))))
    d=min(sum(a!=b for a,b in zip(x,y)) for x,y in itertools.combinations(code,2))
    S=carry(code,n); R=carry([x[::-1] for x in code],n)[::-1]; N+=1
    diff+= S!=R
    if d>1:
        cuts=list(range(d-1,n,d-1)); 
        # proof: states at the cuts determine the song; so |plan| <= product of state counts at the cuts
        if len(code)>math.prod(S[t-1] for t in cuts): bad+=1
        def st(x,t): return frozenset(y[t:] for y in code if y[:t]==x[:t])
        if len({tuple(st(x,t) for t in cuts) for x in code})!=len(code): uniq+=1
print(N,'plans of any kind; bound broken',bad,'; song not fixed by what is carried at the cuts',uniq,'; carry differs backwards in',diff)
# the smallest plan whose carry has a front and a back
code=[('a',1),('b',2),('c',1),('c',2)]; print('a1 b2 c1 c2: carry',carry(code,2),'backwards',carry([x[::-1] for x in code],2))
# A54's IF: opening o in 0..m-1, stop s (0 short,1 home), next opening p; p=o if short else free
for m in (2,4,8):
    code=[((o,s),p) for o in range(m) for s in (0,1) for p in range(m) if s==1 or p==o]
    print('IF tie, openings',m,': states',carry(code,2),'backwards',carry([x[::-1] for x in code],2))
# moves alone: r tunes each sung at the same m places
b=math.log2(720); tau=math.log2(7)
for r in (2,3,4,8): print('grid',r,'x',r,'gain',round((r+(r-1)*tau/b)*r/(r*r),3),'limit',round(1+tau/b,3))
