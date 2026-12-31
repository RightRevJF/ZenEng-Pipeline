"""Exact check of handing on's page 3, on made-up plans small enough to list whole.
A line = two notes, each one of K heights (counted round, so that changes can be added). D is to C as B is to A.
IF: a line ends on a note an earlier line used. Every song of the plan is listed; nothing is sampled. No song read."""
import numpy as np, itertools, math
rng=np.random.default_rng(1)
def plan(K,kind):
    L=[(a,b) for a in range(K) for b in range(K)]; q=len(L); N=np.array(L)
    idx=lambda n1,n2:(n1%K)*K+(n2%K)
    if kind.startswith('four'):
        A,B,C=[x.ravel() for x in np.meshgrid(*[np.arange(q)]*3,indexing='ij')]; fours=[(A,B,C)]
    else:
        G=[x.ravel() for x in np.meshgrid(*[np.arange(q)]*6,indexing='ij')]; fours=[G[:3],G[3:]]
    cols=[]
    for a,b,c in fours:
        d=idx(N[c,0]+N[b,0]-N[a,0],N[c,1]+N[b,1]-N[a,1]); cols+= [a,b,c,d]
    M=np.stack(cols,1); ends=lambda x,y:(N[M[:,x],1]==N[M[:,y],0])|(N[M[:,x],1]==N[M[:,y],1])
    if kind in('four+IF',): M=M[ends(3,0)]
    if kind=='eight+long IF': M=M[ends(7,0)]
    if kind=='eight+local IFs': M=M[ends(3,0)]; M=M[(N[M[:,7],1]==N[M[:,4],0])|(N[M[:,7],1]==N[M[:,4],1])]
    return M,q
def side(M,q,t):
    """different beginnings by what may follow, and the same from the end"""
    n=M.shape[1]; P=M[:,:t]@(q**np.arange(t)); F=M[:,t:]@(q**np.arange(n-t))
    def classes(X,Y):
        ux,ix=np.unique(X,return_inverse=True); uy,iy=np.unique(Y,return_inverse=True)
        h=rng.integers(0,2**63,size=(len(uy),2),dtype=np.uint64); out=np.zeros((len(ux),2),dtype=np.uint64)
        np.add.at(out,ix,h[iy]); return len(np.unique(out,axis=0))
    return classes(P,F),classes(F,P)
def report(K,kind):
    M,q=plan(K,kind); n=M.shape[1]; k=math.log(len(M),q)
    pairs=[side(M,q,t) for t in range(1,n)]; ar=[math.log2(f/b) for f,b in pairs]
    # d: is every line fixed by the rest, and can some two lines be lost?
    d=1 if any(len(np.unique(np.delete(M,i,1),axis=0))<len(M) for i in range(n)) else 2
    if d==2: assert any(len(np.unique(np.delete(M,[i,j],1),axis=0))<len(M) for i in range(n) for j in range(i))
    sets=K+K*(K-1)//2
    print(f'{kind:16s} K={K} songs {len(M):7d} k={k:.3f} d={d} k*d={k*d:.2f} par {n} | arrow at joins',[round(x,2) for x in ar],'sum',round(sum(ar),2),f'| one IF at one join = log2({sets}/{K}) = {math.log2(sets/K):.2f}',
          '| most carried, in lines:',round(max(math.log(f,q) for f,b in pairs),2))
for K in (3,4,5): report(K,'four'); report(K,'four+IF')
for kind in('eight','eight+long IF','eight+local IFs'): report(3,kind)
# learning progress's question: one promise open at every join, short ones in a chain against one long one. line=(which w notes it uses, its last note)
def chain(K,w,n,long):
    S=list(itertools.combinations(range(K),w)); lines=[(s,e) for s in S for e in s]
    songs=[[l] for l in lines]
    for i in range(1,n):
        songs=[x+[l] for x in songs for l in lines if (l[1] in x[-1][0] if not long else (i<n-1 or l[1] in x[0][0]))]
    ix={l:i for i,l in enumerate(lines)}; M=np.array([[ix[l] for l in x] for x in songs]); q=len(lines)
    return [round(math.log2(f/b),2) for f,b in (side(M,q,t) for t in range(1,n))]
for K,w in((4,2),(5,2)):
    print('K',K,'w',w,'one join =',round(math.log2(math.comb(K,w)/K),2),'| short chain',chain(K,w,4,False),'| one long',chain(K,w,4,True))
# first principles section 3: one purse. staircase check, and the condition
import random; random.seed(3); bad=0
for _ in range(3000):
    a=[random.randint(0,12) for _ in range(random.randint(1,9))]; b=[random.randint(0,12) for _ in range(random.randint(1,9))]; c=random.randint(0,20)
    R=[frozenset(j for j,y in enumerate(b) if x+y<=c) for x in a]; C=[frozenset(i for i,x in enumerate(a) if x+y<=c) for y in b]
    if len({r for r in R if r})!=len({z for z in C if z}): bad+=1
print('one purse: unequal',bad,'of 3000')
