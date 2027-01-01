"""Counts for the last two corners of the field, and for a check of first principles 1b. Made-up letters only; no song opened."""
import math
from collections import Counter
def forms(n):
    def rec(s,k):
        if len(s)==n: yield s; return
        for i in range(k+1): yield from rec(s+chr(65+i),max(k,i+1))
    yield from rec('',0)
def J(f): return {(a,b) for a,b in zip(f,f[1:]+f[0])}
def U(f):
    c=Counter(zip(f,f[1:]+f[0])); m=Counter(f); return sum(v/len(f)*math.log2(m[a]/v) for (a,b),v in c.items())
F=list(forms(8)); d={f:len(J(f))-len(set(f)) for f in F}; u={f:U(f) for f in F}
print('G1',{s:len(J(s))-len(set(s)) for s in ('AAAAAAAA','ABCDABCD','ABCDEFGH','AABA','AABAAABA','AABACADA')})
print('G2 nought together:',all((d[f]==0)==(u[f]<1e-12) for f in F))
print('G4 same backwards:',all(d[f]==len(J(f[::-1]))-len(set(f)) for f in F))
m=max(d.values()); w=[f for f in F if d[f]==m]; print('G3 most',m,len(w),w[:10])
def rank(v):
    s=sorted(v); pos={}
    for i,x in enumerate(s): pos.setdefault(round(x,9),[]).append(i)
    return [sum(pos[round(x,9)])/len(pos[round(x,9)]) for x in v]
a=rank([d[f] for f in F]); b=rank([u[f] for f in F]); ma=sum(a)/len(a); mb=sum(b)/len(b)
print('   rank tie with U %.3f'%(sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))))
t=[f for f in F if len(J(f))==8]; k=min(len(set(f)) for f in t); z=[f for f in t if len(set(f))==k]; print('G5 every place told; fewest lines',k,'songs',len(z),z[:8])
print('   four places:',[f for f in forms(4) if len(J(f))==4])

# ---- first principles, 1b
# first principles 1b with weights that rise and fall many times: gap <= C * (all the rises in the weights, added up)
import random
random.seed(3)
def best(n,S,K,nx,g,w):
    V=[0]*S
    for t in range(n-1,-1,-1): V=[max(w[t]*g[s][k]+V[nx[s][k]] for k in range(K)) for s in range(S)]
    return V[0]
def rep(n,S,K,nx,g,w,P=3,way=2):
    # a song that repeats, after a way in of at most `way` lines
    import itertools
    b=-1e9
    for q in range(way+1):
        for a in itertools.product(range(K),repeat=q):
            for p in range(1,P+1):
                for c in itertools.product(range(K),repeat=p):
                    s=0;v=0
                    for t in range(n): k=a[t] if t<q else c[(t-q)%p]; v+=w[t]*g[s][k]; s=nx[s][k]
                    b=max(b,v)
    return b
for way in (0,2):
    random.seed(3); r={'rise':[], 'top':[], 'saw':[]}
    for _ in range(40):
        S,K=3,2; nx=[[random.randrange(S) for _ in range(K)] for _ in range(S)]; g=[[random.random() for _ in range(K)] for _ in range(S)]
        for name in r:
            row=[]
            for n in (20,80,320):
                w=[(t+1)/n if name=='rise' else 1-abs(2*(t+1)/n-1) if name=='top' else (t%7)/6 for t in range(n)]
                row.append(best(n,S,K,nx,g,w)-rep(n,S,K,nx,g,w,way=way))
            r[name].append(row)
    for k,v in r.items(): print('way in up to',way,k,'largest gap at 20, 80, 320 lines',[round(max(x[i] for x in v),2) for i in range(3)])
# a sawtooth of seven: let the song repeat in step with it (7 or 14 lines)
random.seed(3); m=[0,0,0]; m3=[0,0,0]
for _ in range(12):
    S,K=3,2; nx=[[random.randrange(S) for _ in range(K)] for _ in range(S)]; g=[[random.random() for _ in range(K)] for _ in range(S)]
    for i,n in enumerate((20,80,320)):
        w=[(t%7)/6 for t in range(n)]; b=best(n,S,K,nx,g,w)
        # best cycle of (state, place in the seven): a song repeating every 7, 14 or 21 lines after a way in
        R=-1e9
        for per in (7,14,21):
            for s0 in range(S):
                # best loop from s0 back to s0 in per lines, and best way in of the first per lines, and best tail
                D={s0:0.0}
                for t in range(per):
                    E={}
                    for s,v in D.items():
                        for k in range(K): a=nx[s][k]; x=v+(t%7)/6*g[s][k]; E[a]=max(E.get(a,-1e9),x)
                    D=E
                if s0 not in D: continue
                W={0:0.0}
                for t in range(7):
                    E={}
                    for s,v in W.items():
                        for k in range(K): a=nx[s][k]; x=v+(t%7)/6*g[s][k]; E[a]=max(E.get(a,-1e9),x)
                    W=E
                if s0 in W and n>7+per: R=max(R,W[s0]+D[s0]*((n-7)//per))
        m[i]=max(m[i],b-R) if R>-1e8 else m[i]
print('sawtooth, song repeating in step with it: largest gap',[round(x,2) for x in m],'(a cut last turn counts as lost)')
