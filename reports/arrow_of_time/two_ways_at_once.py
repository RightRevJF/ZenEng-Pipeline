"""Arrow of time, 1 Jan 2027. Forecasts H1 to H4 in FORECAST_two_ways_at_once.md, pushed first. Made-up only."""
import random
from itertools import permutations, combinations
from fractions import Fraction as F
R=random.Random(19); same=0; qmin=dmin=0; N=20000
for _ in range(N):
    P=[(R.random(),R.random()) for _ in range(20)]; q=min(P,key=lambda t:abs(t[0]-t[1])); d=max(P,key=min); same+=q is d; qmin+=min(q); dmin+=min(d)
print("H1 quietest is most double in",round(100*same/N,1),"in 100 | the worse fit: quiet tune",round(qmin/N,2),"double tune",round(dmin/N,2))
bad=0
for _ in range(20000):
    g,s,q=R.uniform(.1,5),R.uniform(.1,5),R.random(); bad+=min(q*g,(1-q)*s)>g*s/(g+s)+1e-12 or g*s/(g+s)>min(g,s)
print("law in 2, exceptions in 20,000:",bad)
L=[p for p in permutations(range(6)) if sum(p[i]<p[j] for i,j in combinations(range(6),2))==7]; m=lambda p,t:abs(F(p[t])-F(sum(p[:t]),t))
named=set(); alone=0; most=0
for a,b in combinations(range(1,6),2):
    D=max(min(m(p,a),m(p,b)) for p in L); B=[p for p in L if min(m(p,a),m(p,b))==D]; A1={p for p in L if m(p,a)==max(m(x,a) for x in L)}; A2={p for p in L if m(p,b)==max(m(x,b) for x in L)}
    Qs=[p for p in L if m(p,a)==m(p,b)]; named|=set(B); most=max(most,len(B)); ok=not(set(B)&(A1|A2)); alone+=ok
    print("places",a+1,b+1,"| most double:",len(B),B[:2],"| best for neither alone:",ok,"| quiet lines:",len(Qs),"of them most double:",len(set(Qs)&set(B)))
print("H2 most in any pair:",most,"| H3:",alone,"of 10 | H4 lines named:",len(named))
