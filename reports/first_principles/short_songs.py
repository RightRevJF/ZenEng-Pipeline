"""How much of a best song is not the thing that goes round? (reading hour, 31 Dec 2026; the turnpike of economics and control, put to our additive judges)
FORECASTS, by hand, before the run:
 1. Random hearers of few states: the best song of n lines spends a number of lines off its best round that does not grow with n.
 2. The hearer who tires and recovers (tiring_cycles.py), all lines known: the best songs of n and n + one round have the same opening and the same close, and differ by one more round in the middle. In the close the strongest line comes oftener than in the round, since nothing need be saved.
 3. If he must still learn the lines as well: the opening grows longer, and it is there that lines come twice running or nearly.
"""
import math, random, itertools
def best(step,start,K,n,key):
    """best song of n lines. step(state,x) -> (worth, next state). States alike to within the key are merged."""
    F={key(start):(0.0,start,())}
    for _ in range(n):
        G={}
        for v,s,p in F.values():
            for x in range(K):
                w,t=step(s,x); k=key(t); u=v+w
                if k not in G or u>G[k][0]+1e-12: G[k]=(u,t,p+(x,))
        F=G
    return max(F.values(),key=lambda z:z[0])
nm=lambda p:''.join('ABCDEFG'[x] for x in p)
def tirer(S,lam,a=None,cap=7):
    K=len(S)
    def step(s,x):
        full,j=s; w=S[x]*math.exp(-full[x])*(1 if a is None else 1-a**(j[x]+1))
        return w,(tuple(lam*(f+(i==x)) for i,f in enumerate(full)),tuple(min(cap,c+(i==x)) if a is not None else 0 for i,c in enumerate(j)))
    return step,((0.0,)*K,(0,)*K),K
def sum_(st,s,p):
    v=0
    for x in p: w,s=st(s,x); v+=w
    return v
key=lambda s:(tuple(round(f,2) for f in s[0]),s[1])
if __name__=='__main__':
    random.seed(8); off={}
    for _ in range(60):
        Q,K=6,3; d=[[random.randrange(Q) for _ in range(K)] for _ in range(Q)]; r=[[random.random() for _ in range(K)] for _ in range(Q)]
        for n in (20,60,180):
            V=[(0.0,(q,)) for q in range(Q)]
            # backward values, keeping the path
            val=[0.0]*Q; pol=[]
            for t in range(n):
                new=[max((r[q][x]+val[d[q][x]],x) for x in range(K)) for q in range(Q)]; val=[u for u,_ in new]; pol.append([x for _,x in new])
            q=0; es=[]
            for t in range(n): x=pol[n-1-t][q]; es.append((q,x)); q=d[q][x]
            mid=set(es[n//2-Q:n//2+Q+1]); off.setdefault(n,[]).append(sum(e not in mid for e in es))
    print('1. lines off the round that stands in the middle, 60 random hearers:',{n:(sum(v)/len(v),max(v)) for n,v in off.items()})
    for S,lam in (((2,1,1,1),.3),((2,1,1,1),.5),((2,1.5,1),.5)):
        st,s0,K=tirer(S,lam); print('2. sizes',S,'lam',lam)
        for n in (8,12,18): v,_,p=best(st,s0,K,n,key); print('    ',n,nm(p),round(v,3),'| turned round',round(sum_(st,s0,p[::-1]),3))
    # the first run of part 3 took too much memory after its first line (AABABABA) and was stopped; this is the same question, every song tried, at ten lines and under
    for S,lam,a in (((2,1,1,1),.5,.5),((1,1,1,1),.5,.5),((1,1,1,1),.3,.7)):
        st,s0,K=tirer(S,lam,a); print('3. and learning: sizes',S,'lam',lam,'missed',a)
        for n in (6,8,9):
            top=(-1,None)
            for p in itertools.product(range(K),repeat=n):
                s=s0;v=0
                for x in p: w,s=st(s,x); v+=w
                if v>top[0]+1e-12: top=(v,p)
            print('    ',n,nm(top[1]),round(top[0],3),'| turned round',round(sum_(st,s0,top[1][::-1]),3))
