"""What can be 'for certain' when a fact about hearers is known only in part? One case worked out: the order of a song's lines, for one who must hold each line while it is away (wall 6).
L2: s(j), what a line weighs to him after its j-th singing, never grows. HOW it falls nobody knows. carried(x, s) = sum over lines and waits of g(j) s(j).
Every such s is a mixture of the plainest hearers, 'the line weighs 1 until its t-th singing is over, and then nothing' (t = 1, 2, ...). So with C_t(x) = the waits that follow a line's first t singings, added up,
   x is never heavier than y, for every hearer L2 allows   <=>   C_t(x) <= C_t(y) for every t.   Otherwise some t names a hearer who finds x the heavier.
Compared: only songs made of the same lines, each sung as often, in another order.
FORECASTS, before the run:
 K1 each line sung straight on, and done with, is never heavier than any other order, for every hearer.
 K2 at eight lines more than half of the pairs of orders are settled for every hearer.
 K3 the shortest song with a pair that two hearers settle oppositely has six lines.
 K4 nine in ten of the unsettled pairs at eight lines are settled oppositely by the quickest hearer (t = 1) and the slowest (never)."""
import numpy as np
from collections import defaultdict
def forms(n):
    def rec(p,k):
        if len(p)==n: yield p; return
        for x in range(k+1): yield from rec(p+(x,),max(k,x+1))
    yield from rec((0,),1)
def C(f):
    n=len(f); d=defaultdict(list)
    for i,x in enumerate(f): d[x].append(i)
    return [sum(b-a for v in d.values() for a,b in list(zip(v,v[1:]))[:t]) for t in range(1,n)]
nm=lambda f:''.join('ABCDEFGH'[x] for x in f)
for n in range(4,9):
    G=defaultdict(list)
    for f in forms(n): G[tuple(sorted((f.count(x) for x in set(f)),reverse=True))].append(f)
    tot=eq=less=un=ends=0; ex=None; k1=True
    for key,F in G.items():
        M=np.array([C(f) for f in F]); m=len(F)
        b=[i for i,f in enumerate(F) if all(f[i2]==f[i2+1] or f[i2+1] not in f[:i2+1] for i2 in range(n-1))]
        k1&=all((M[b[0]]<=M).all(1))
        for i in range(m-1):
            D=M[i+1:]-M[i]; lo=(D<=0).all(1); hi=(D>=0).all(1); e=lo&hi; u=~lo&~hi
            tot+=len(D); eq+=e.sum(); less+=(lo^hi).sum(); un+=u.sum(); ends+=(u&((D[:,0]>0)&(D[:,-1]<0)|(D[:,0]<0)&(D[:,-1]>0))).sum()
            if ex is None and u.any(): j=i+1+int(np.argmax(u)); ex=(nm(F[i]),C(F[i]),nm(F[j]),C(F[j]))
    print(n,'lines | pairs',tot,'| alike',round(eq/tot,3),'| settled for every hearer',round(less/tot,3),'| unsettled',round(un/tot,3),'| of these, first and last hearer oppose',round(ends/un,3) if un else None,'| K1',k1,'| first unsettled',ex)
print({nm(f):C(f) for f in forms(4) if sorted(f.count(x) for x in set(f))==[1,3]})
