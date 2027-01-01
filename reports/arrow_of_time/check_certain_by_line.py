"""Arrow of time, 1 Jan 2027: candidate 19, section 3, if each line may be learnt at its own pace. Forecast in CHECK_what_for_certain_can_mean.md, pushed before this was run.
Songs = orders of the same named lines (lines sung once are alike, written 0). Settled for all: for every line and every t, partial sums of its waits no greater in one of the two."""
import numpy as np
def parts(n,m=None):
    m=m or n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def orders(c):      # c: counts, last one the singles
    c=list(c); n=sum(c); out=[]
    def go(p):
        if len(p)==n: out.append(tuple(p)); return
        for i in range(len(c)):
            if c[i]: c[i]-=1; go(p+[i]); c[i]+=1
    go([]); return out
def vec(f,rep):
    v=[]
    for i,k in enumerate(rep):
        pos=[j for j,x in enumerate(f) if x==i]; g=np.diff(pos); v.append(np.cumsum(g))
    return v
for n in range(4,9):
    T=dict(byline=np.zeros(3,dtype=np.int64),lumped=np.zeros(3,dtype=np.int64),one=np.zeros(3,dtype=np.int64))
    for m in parts(n):
        rep=[k for k in m if k>1]; one=n-sum(rep)
        if not rep: continue
        O=orders(rep+[one]) if one else orders(rep); V=[vec(f,rep) for f in O]; K=max(rep)-1
        A=np.array([np.concatenate(v) for v in V],dtype=np.int16)
        B=np.array([sum(np.concatenate([x,np.full(K-len(x),x[-1])]) for x in v) for v in V],dtype=np.int16)
        for nm,M in (("byline",A),("lumped",B)):
            r=np.zeros(3,dtype=np.int64)
            for i in range(len(M)-1):
                d=M[i+1:]-M[i]; le=(d<=0).all(1); ge=(d>=0).all(1); al=le&ge; r+=[int((le^ge).sum()),int(al.sum()),int((~le&~ge).sum())]
            T[nm]+=r
            if nm=="byline" and len(rep)==1: T["one"]+=r
    f=lambda r:dict(zip(("settled","alike","unsettled"),(100*r/r.sum()).round(1)))
    print(n,"lines, pairs",T["byline"].sum(),"| each line its own pace",f(T["byline"]),"| all lines alike",f(T["lumped"]),"| only one line comes back",f(T["one"]))
