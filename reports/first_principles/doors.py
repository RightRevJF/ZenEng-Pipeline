"""Do two of the ways out close? (research vectors, 17:07: (e) weights that hang on the place; (f) a hearer whose state moves by chance)
FORECAST by hand (31 Dec, about 17:50; not committed first): (e) with weights that only rise, only fall, or rise and then fall, the best song beats the best repeating song by no more than a fixed amount times the largest weight: the gap does not grow with n.
(f) if he forgets, a repeating song comes as near as you like, line for line."""
import itertools, math, random
random.seed(4)
def cyc(delta,r,K,Q):          # best repeating song's worth a line, by value steps over a long horizon
    V=[0]*Q; N=4000
    for _ in range(N): V=[max(r[q][x]+V[delta[q][x]] for x in range(K)) for q in range(Q)]
    W=V[:]; 
    for _ in range(5040): W=[max(r[q][x]+W[delta[q][x]] for x in range(K)) for q in range(Q)]
    return (W[0]-V[0])/5040
def bestw(delta,r,K,Q,w):
    V=[0]*Q
    for wt in reversed(w): V=[max(wt*r[q][x]+V[delta[q][x]] for x in range(K)) for q in range(Q)]
    return V[0]
rows={}
for trial in range(200):
    K,Q=3,6; d=[[random.randrange(Q) for _ in range(K)] for _ in range(Q)]; r=[[random.random() for _ in range(K)] for _ in range(Q)]; mu=cyc(d,r,K,Q)
    for name,W in (('rises',lambda t,n:t/n),('falls',lambda t,n:1-t/n),('top inside',lambda t,n:1-abs(2*t/n-1)),('by turns',lambda t,n:t%2)):
        for n in (20,80,320):
            w=[W(t,n) for t in range(1,n+1)]; rows.setdefault((name,n),[]).append(bestw(d,r,K,Q,w)-mu*sum(w))
for k,v in rows.items(): print(k,'largest gap over the best repeating song',round(max(v),2))
