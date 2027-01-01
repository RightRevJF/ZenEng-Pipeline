"""Page 7, looked at after the first count: bigger hubs; the whole song in place of lines home; where climbing ends. Exact."""
import sys; sys.path.insert(0,'reports/codes')
from page_07_counts import *
def e(i,k): return [int(i==j) for j in range(k)]
def hub(t):
    k=t+1; L=[e(0,k)]; nm='A'
    for j in range(1,k): L+=[e(j,k),[1]+[int(x==j) for x in range(1,k)]]
    return L
def cross(L):
    n=len(L);T=table(L); lo=None
    for s in range(1,1000):
        a=s/1000; t=top(needs(T,n,[1]*n,a),1e-9)
        if 0 in t and len(t)==1: return a
for t in (2,3,4): print('hub of',t,'ties: the hub alone is in need from a loss of',cross(hub(t)))
def whole(T,n,mult,a):
    p=[1-a**r for r in mult]; s=0
    for m,c in T.items():
        if c<n: continue
        w=1
        for i in range(n): w*=p[i] if m>>i&1 else 1-p[i]
        s+=w
    return s
for nm,L in (('hub of two',hub(2)),('hub of three',hub(3))):
    n=len(L);T=table(L); r=[]
    for s in range(1,100):
        a=s/100; h=whole(T,n,[1]*n,a); v=[whole(T,n,[1+(i==j) for j in range(n)],a)-h for i in range(n)]; r.append(0 in top(v,1e-9))
    print(nm,'| whole song: is the hub ever in need?',any(r), [i+1 for i,x in enumerate(r) if x][:3])
print('where climbing ends: singings of each line after 21 more')
for nm,L in (('hub of two',hub(2)),('hub of three',hub(3))):
    n=len(L);T=table(L)
    for a in (.3,.5,.6,.7,.8,.9):
        mult=[1]*n; first=None
        for s in range(21):
            i=top(needs(T,n,mult,a),1e-9)[0]; mult[i]+=1
        mult2=[1]*n; most=0
        for s in range(21):
            i=top(needs(T,n,mult2,a),1e-9)[0]; mult2[i]+=1; most=max(most,mult2[0]-max(mult2[1:]))
        print('  ',nm,'loss',a,'singings',mult,'| most the hub is ever ahead of every other line:',most)
