"""Page 7 counts. need(i) = lines brought home, on the average, by one more singing of line i. Each singing missed by chance a. Exact, by listing
every pattern of misses. Ties linear; a line = one symbol over GF(11). Made-up plans only."""
import itertools, random
from functools import lru_cache
P=11
def span_basis(vs):
    B=[]                                  # reduced rows with pivots
    for v in vs:
        v=list(v)
        for p,b in B:
            if v[p]: f=v[p]; v=[(x-f*y)%P for x,y in zip(v,b)]
        p=next((i for i,x in enumerate(v) if x),None)
        if p is None: continue
        inv=pow(v[p],-1,P); v=[x*inv%P for x in v]
        B=[(q,[(x-b[p]*y)%P for x,y in zip(b,v)]) for q,b in B]+[(p,v)]
    return B
def inspan(v,B):
    v=list(v)
    for p,b in B:
        if v[p]: f=v[p]; v=[(x-f*y)%P for x,y in zip(v,b)]
    return not any(v)
def table(lines):
    """for every set of different lines heard: how many lines come home"""
    L=[tuple(x) for x in lines]; n=len(L); T={}
    for m in range(1<<n):
        B=span_basis([L[i] for i in range(n) if m>>i&1]); T[m]=sum(inspan(v,B) for v in L)
    return T
def home(T,n,mult,a):
    """average number of different lines home; line i is sung mult[i] times"""
    p=[1-a**r for r in mult]; s=0
    for m,c in T.items():
        w=1
        for i in range(n): w*= p[i] if m>>i&1 else 1-p[i]
        s+=w*c
    return s
def needs(T,n,mult,a):
    h=home(T,n,mult,a); return [home(T,n,mult[:i]+[mult[i]+1]+mult[i+1:],a)-h for i in range(n)]
def top(v,eps=1e-12): m=max(v); return [i for i,x in enumerate(v) if x>m-eps*max(1,m)]
def own_guard(lines):
    L=[tuple(x) for x in lines]; n=len(L); g=[]
    for i in range(n):
        for s in range(1,n+1):
            if any(i in D and not inspan(L[i],span_basis([L[j] for j in range(n) if j not in D])) for D in map(set,itertools.combinations(range(n),s))): g.append(s);break
    return g
if __name__=='__main__':
    # F1
    bad=N=0
    def forms(n):
        def go(f,m):
            if len(f)==n: yield tuple(f); return
            for c in range(m+1): yield from go(f+[c],max(m,c+1))
        yield from go([],0)
    for n in range(1,8):
        for f in forms(n):
            r=[f.count(c) for c in range(max(f)+1)]
            for a in (.1,.3,.5,.7,.9):
                v=[a**x*(1-a) for x in r]; N+=1; bad+= set(top(v))!={i for i,x in enumerate(r) if x==min(r)}
    print('F1',N,'cases, exceptions',bad)
    e=lambda i,k:[int(i==j) for j in range(k)]
    hub=[e(0,4),e(1,4),[1,1,0,0],e(2,4),[1,0,1,0],e(3,4),[1,0,0,1]]; hubfree=[v+[0] for v in hub]+[e(4,5)]
    chain=[e(0,4),e(1,4),[1,1,0,0],e(2,4),[1,1,1,0],e(3,4),[1,1,1,1]]
    tie_free=[e(0,3),e(1,3),[1,1,0],e(2,3)]; four=[e(0,3),e(1,3),e(2,3),[P-1,1,1]]
    small=[e(0,3),e(1,3),[1,1,0],e(2,3),[1,0,1]]                     # a hub with two ties
    random.seed(3); bad=N=0
    for _ in range(400):
        n=random.randint(3,7); k=random.randint(1,n); L=[[random.choice((0,0,1,2,5)) for _ in range(k)] for _ in range(n)]
        if any(not any(v) for v in L): continue
        T=table(L); g=own_guard(L); v=needs(T,n,[1]*n,1e-3); N+=1; t=max(range(n),key=lambda i:v[i]); bad+= g[t]!=min(g)
    print('F2',N,'random plans at a loss of one in a thousand: the line in need has not the least guard in',bad)
    for nm,L,names in (('one tie of three and a free line',tie_free,'ABDc'),('D to C as B to A',four,'ABCD'),('hub of two ties',small,'ABCDE'),('hub of three ties',hub,'ABCDEFG'),('hub of three and a free line',hubfree,'ABCDEFGz'),('chain',chain,'1234567')):
        n=len(L);T=table(L); prev=None; print(nm,'| own guard',dict(zip(names,own_guard(L))))
        for s in range(5,96):
            a=s/100; t=''.join(names[i] for i in top(needs(T,n,[1]*n,a),1e-9))
            if t!=prev: print(f'    from a loss of {a:.2f}: in need {t}'); prev=t
    print('climbing: one more singing at a time')
    for nm,L,names in (('hub of three ties',hub,'ABCDEFG'),('hub of two ties',small,'ABCDE'),('hub of three and a free line',hubfree,'ABCDEFGz')):
        n=len(L);T=table(L)
        for a in (.2,.3,.4,.5,.6,.7):
            mult=[1]*n; order=''
            for _ in range(7):
                t=top(needs(T,n,mult,a),1e-9); i=t[0]; order+=names[i]+('*' if len(t)>1 else ''); mult[i]+=1
            print(f'   {nm}, loss {a}: added in order {order}  (* = one of several alike)')
