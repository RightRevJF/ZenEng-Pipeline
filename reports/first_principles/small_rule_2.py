"""The small rule, second half: where in the line should the reason stand? And the uneven song. Made-up lines only. (31 Dec 2026)
FORECASTS, by hand, before the run:
 F7. The echo stays where it is (openings answer openings); only the reason moves, to place r of the line (the opening is place 0, the last place L-1).
     One who is finding the rule out holds in all exactly (n-1)(L-1-r)H(p) bits more than with the reason last. No condition on openings or endings: nothing else moves.
 F8. The same with openings as uneven as you like.
 F9. In pieces, with m asked by the line: at worst 1 + m with the reason last, 2 + m anywhere earlier (m >= 1).
 F10. The uneven song keeps the rule at all seven joins and teaches log2 C(7,4) = 5.13; its last line exchanged with a contrary song of the same layout: 2.32 each.
"""
import itertools, collections, math
from fractions import Fraction as Fr
from small_rule import held, taught, H, S, F
def songs(K,L,n,r):
    for t in itertools.product(itertools.product(range(K),(S,F)),repeat=n):
        yield sum((tuple(o if i==0 else (c if i==r else 0) for i in range(L)) for o,c in t),()), t
def prob(sk,q,p,e=Fr(1,10),rr=Fr(9,20)):
    def one(tied):
        v=q[sk[0][0]]
        for i,(o,c) in enumerate(sk):
            v*= p if c==S else 1-p
            if i:
                po,pc=sk[i-1]; ec=(1-e if pc==S else e) if tied else rr
                v*= ec if o==po else (1-ec)*q[o]/(1-q[po])
        return v
    return (one(True)+one(False))/2
def total(q,p,L,n,r): return sum(held({s:prob(k,q,p) for s,k in songs(len(q),L,n,r)},L*n)[0])
if __name__=='__main__':
    n=3
    for q,p,L in (([Fr(1,3)]*3,Fr(1,2),4),([Fr(1,5)]*5,Fr(1,2),4),([Fr(3,5),Fr(1,4),Fr(3,20)],Fr(1,2),4),([Fr(3,5),Fr(1,4),Fr(3,20)],Fr(7,10),5)):
        T=[total(q,p,L,n,r) for r in range(1,L)]
        print('openings',[str(x) for x in q],'short',p,'| more held than with the reason last:',[round(t-T[-1],3) for t in T],'forecast',[round((n-1)*(L-1-r)*H(float(p)),3) for r in range(1,L)])
    # F9, by hand on the plan: pieces held at the joins of one line and the join after it
    def worst(L,r,m):
        inside=[1+m+(1 if r<=t else 0) for t in range(1,L-1)]        # after place t: the opening, what the line asks, the reason if given
        return max(inside+[1+1])                                      # at the join between lines: opening and reason, and the line asks nothing
    print('pieces at worst, L=6:',{m:[worst(6,r,m) for r in range(1,6)] for m in (0,1,2)})
    song='0 2 4 3|0 2 4 1|0 2 4 5 3 1|5 4 2 1 2 0|1 3 5 4 2 3|4 2 1 2|4 2 1 5|4 2 1 3 1 0'.split('|')
    X=[(tuple(l.split()[:3]),S if len(l.split())<6 else F) for l in song]
    print('rule kept at',[ (a[1]==S)==(a[0]==b[0]) for a,b in zip(X,X[1:])],'no two lines alike',len(set(song))==8,'taught',round(taught(X),2))
    Y=[(o,F if c==S else S) for o,c in [('a',S),('a',S),('a',F),('b',F),('c',F),('d',S),('d',S),('d',F)]]
    print('contrary',round(taught(Y),2),'exchanged',round(taught(X[:7]+Y[7:]),2),round(taught(Y[:7]+X[7:]),2))
