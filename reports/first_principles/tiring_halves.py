"""WORKING SUMS (held; not a candidate): tiring and knowing as one quantity.
what a line gives when it comes = (share of it he knows) x (share of his answer that has come back).   known 1-a^j (j hearings, this one in); rested g(x), x = sum over earlier hearings of lam^gap.
FORECASTS by hand before the run (31 Dec, about 16:50; not committed first):
 1. lines only: the top is a round, for nearly every setting; which round is set by lam. Loop never; all-new when a is small.
 2. lines and pairs and every longer stretch, each tiring by itself: the top is neither loop, round nor all-new.
 3. a first hearing counted as nothing (he knows none of it): lines only, still a round."""
import math,itertools,sys
def forms(n):
    def rec(p,k):
        if len(p)==n: yield p; return
        for x in range(k+1): yield from rec(p+(x,),max(k,x+1))
    yield from rec((0,),1)
nm=lambda f:''.join('ABCDEFGHIJKL'[x] for x in f)
G={'1/(1+x)':lambda x:1/(1+x),'exp(-x/2)':lambda x:math.exp(-x/2),'exp(-x)':lambda x:math.exp(-x),'exp(-2x)':lambda x:math.exp(-2*x)}
def val(f,a,lam,g,sizes,first=True):
    n=len(f);tot=0
    for L in sizes:
        seen={}
        for t in range(L-1,n):
            w=f[t-L+1:t+1]; prev=seen.setdefault(w,[])
            x=sum(lam**(t-s) for s in prev); j=len(prev)+(1 if first else 0)
            tot+=(1-a**j)*g(x); prev.append(t)
    return tot
def kind(f):
    n=len(f);K=len(set(f))
    if K==1: return 'loop'
    if K==n: return 'all-new'
    for p in range(2,n):
        if all(f[i]==f[i-p] for i in range(p,n)) and len(set(f[:p]))==p: return f'round of {p}'
    return 'other'
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 8
    A=list(forms(n))
    for sizes,lab in (((1,),'lines only'),((1,2),'lines and pairs'),(tuple(range(1,n+1)),'every size')):
        for first in (True,False):
            print('==',lab,'| first hearing counts' if first else '| first hearing nothing')
            for gn,g in G.items():
                row=[]
                for a in (.3,.5,.8):
                    for lam in (.3,.6,.9):
                        best=max(A,key=lambda f:val(f,a,lam,g,sizes,first)); row.append(f'{nm(best)}({kind(best)})')
                print('  ',gn,' '.join(row))
