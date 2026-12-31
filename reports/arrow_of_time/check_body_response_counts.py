"""Counts for CHECK_the_body_response.md. Made-up letters and numbers only; no song is opened.
Forecasts were written before each run and are given on the page, with the one that failed."""
import itertools, math, random
def fill(s,lam):
    y=0; r=[]
    for v in s: y=v+lam*y; r.append(y)
    return r
def felt(form,lam,g):
    x={}; tot=0
    for c in form:
        for k in x: x[k]*=lam
        tot+=g(x.get(c,0)); x[c]=x.get(c,0)+1
    return tot
g=lambda x:1/(1+x)
print('C1',{f:round(felt(f,.5,g),1) for f in('AAAAAAAA','AABAAABA','ABABABAB','ABCDABCD','ABCDEFGH')},'arrow',round(felt('ABCDEFAA'.replace('B','B'),.5,g),4))
a=felt('A'+'BCDEF'+'AA',.5,g); b=felt('AA'+'BCDEF'+'A',.5,g); print('   long gap first %.4f, short first %.4f'%(a,b))
def score(s,lam,a,b): r=fill(s,lam); return sum(r)/len(r)+a*max(r)+b*r[-1]
def shape(s):
    p=s.index(max(s)); up=all(x<y for x,y in zip(s[:p+1],s[1:p+1])); dn=all(x>y for x,y in zip(s[p:],s[p+1:]))
    if up and p==len(s)-1: return 'rising'
    if dn and p==0: return 'falling'
    if up and dn: return 'arch, top at %d of %d'%(p+1,len(s))
    return 'other %s'%(s,)
n=6; P=list(itertools.permutations(range(1,n+1)))
for lam in (.5,.8,.95):
    t=lam/(n*(1-lam)); row=[]
    for b in (.5*t,.98*t,1.02*t,2*t): row.append((round(b,2),shape(max(P,key=lambda s:score(s,lam,0,b)))))
    print('C2 lam',lam,'turn at',round(t,3),row)
    row=[]
    for a in (.05,.1,.2,.3,.5,.8,1.2,2,4,8): row.append((a,shape(max(P,key=lambda s:score(s,lam,a,0)))))
    print('C3 lam',lam,row)
    row=[]
    for a in (.2,.5,1,2):
        for b in (.05,.1,.3): row.append((a,b,shape(max(P,key=lambda s:score(s,lam,a,b)))))
    print('C4 lam',lam,row)

def best(sizes,lam,a,b):
    n=len(sizes); c=1/(n*(1-lam)); S=sorted(sizes); top=None
    for p in range(1,n+1):
        w=[c*(1-lam**(n-i+1))+(a*lam**(p-i) if i<=p else 0)+b*lam**(n-i) for i in range(1,n+1)]
        o=sorted(range(n),key=lambda i:w[i]); s=[0]*n
        for r,i in enumerate(o): s[i]=S[r]
        v=sum(x*y for x,y in zip(w,s))
        if top is None or v>top[0]+1e-12: top=(v,p,s)
    return top
print('orders, six lines:',{(lam,a):best(range(1,7),lam,a,0)[2] for lam,a in ((.5,.3),(.5,.5),(.8,.8),(.8,1.2))})
for n in (12,24):
    for lam in (.5,.7,.8,.9,.95):
        print('n',n,'lam',lam,[(a,'%d/%d'%(best(range(1,n+1),lam,a,0)[1],n)) for a in (.1,.2,.3,.5,.8,1.2,2,4)])
random.seed(1); bad=0; tot=0; ge=0
for _ in range(4000):
    k=random.randint(3,6); s=[random.random()**random.choice((1,3)) for _ in range(k)]; lam=random.uniform(.05,.97); c=1/(k*(1-lam)); a=random.uniform(0,4); b=random.uniform(0,1.5*c*lam)
    m=max(itertools.permutations(s),key=lambda q:score(q,lam,a,b)); sh=shape(m); tot+=1
    if sh.startswith('other'): bad+=1
    if abs(score(m,lam,a,b)-best(s,lam,a,b)[0])>1e-9: ge+=1
print('C7 random sizes and weights: not an arch',bad,'of',tot,'; the short way of finding it differs from trying every order',ge)
s=best(range(1,9),.6,.5,0)[2]; print('eight lines',s,'score %.2f, backwards %.2f, rising %.2f, falling %.2f'%tuple(score(q,.6,.5,0) for q in (s,s[::-1],sorted(s),sorted(s)[::-1])))

import itertools, math, random
random.seed(2)
def one(gaps,lam,g):
    x=0; tot=g(0)
    for d in gaps: x=(x+1)*lam**d; tot+=g(x)
    return tot
G={'1/(1+x)':lambda x:1/(1+x),'exp(-x)':lambda x:math.exp(-x),'1/(1+x2)':lambda x:1/(1+x*x),'1-.2x-.05x2':lambda x:1-.2*x-.05*x*x,'1-.2x':lambda x:1-.2*x}
for k,g in G.items():
    m=max(abs(one(q,.5,g)-one(q[::-1],.5,g)) for r in (2,3) for q in itertools.product(range(1,7),repeat=r)); print('C8',k,'largest arrow %.2e'%m)
gs=G['1-.2x']
for d in (1,2,4):
    x=0; r=[1.0]
    for _ in range(7): x=(x+1)*.7**d; r.append(round(gs(x),3))
    print('C9 straight line, one place in',d,r,'after a rest of 10:',round(gs((x+1)*.7**10),3))
bad={k:0 for k in ('1/(1+x)','exp(-x)')}; T=3000; ex={}
for _ in range(T):
    r=random.randint(3,5); q=[random.randint(1,9) for _ in range(r)]; lam=random.uniform(.2,.97)
    for k in bad:
        best=max(set(itertools.permutations(q)),key=lambda p:one(p,lam,G[k]))
        if one(best,lam,G[k])>one(sorted(q,reverse=True),lam,G[k])+1e-10: bad[k]+=1; ex[k]=(q,round(lam,2),best)
print('C10 longest first is NOT best',bad,'of',T,ex)
# C11
b1=0;N=0
for _ in range(3000):
    n=random.randint(3,6); s=[random.random() for _ in range(n)]; lam=random.uniform(.05,.97); c=1/(n*(1-lam)); a=random.uniform(0,5); b=random.uniform(0,c*lam)
    m=max(itertools.permutations(s),key=lambda q:score(q,lam,a,b)); p=m.index(max(m)); N+=1
    if m[p+1:] and min(m[:p+1])<max(m[p+1:]) and p>0: b1+=1
print('C11 a line after the top stronger than one before it',b1,'of',N)
# C12 each line sung h times
def forms(k,h):
    n=k*h; out=[]
    def rec(s,cnt):
        if len(s)==n: out.append(s); return
        for i in range(len(cnt)):
            if cnt[i]<h: rec(s+chr(65+i),cnt[:i]+[cnt[i]+1]+cnt[i+1:])
        if len(cnt)<k: rec(s+chr(65+len(cnt)),cnt+[1])
    rec('',[]); return out
for k,h in ((2,2),(3,2),(4,2),(2,3),(3,3),(2,4)):
    F=forms(k,h)
    def rec(f,lam):
        last={}; t=0
        for i,c in enumerate(f):
            if c in last: t+=1-lam**(i-last[c])
            last[c]=i
        return t
    res=set()
    for lam in (.3,.6,.9):
        m=max(rec(f,lam) for f in F); res.add(tuple(f for f in F if rec(f,lam)>m-1e-12))
    print('C12 lines',k,'hearings',h,'best:',res)

def val(f,lam,u):
    last={};n={};t=0
    for i,c in enumerate(f):
        k=n.get(c,0)
        if k==1: t+=1+u*lam**(i-last[c])
        elif k>1: t+=1-lam**(i-last[c])
        else: t+=1
        last[c]=i;n[c]=k+1
    return t
for k,h in ((2,3),(3,3),(4,3),(2,4)):
    F=forms(k,h)
    for u in (.2,1):
        for lam in (.3,.6,.9):
            v={f:val(f,lam,u) for f in F}; m=max(v.values()); w=[f for f in F if v[f]>m-1e-12]
            print('C13',k,h,'u',u,'lam',lam,w[:4],len(w),'backwards %.3f less'%(m-max(val(f[::-1],lam,u) for f in w)))

def val4(f,lam,u):
    pos={};t=0
    for i,c in enumerate(f):
        P=pos.setdefault(c,[]); x=sum(lam**(i-j) for j in P)
        t+=1 if not P else (1+u*lam**(i-P[-1]) if len(P)==1 else 1/(1+x)); P.append(i)
    return t
for k,h in ((2,3),(3,3),(4,3)):
    F=forms(k,h)
    for u in (0,.05,.1,.2,.5,1):
        for lam in (.3,.6,.9):
            v={f:val4(f,lam,u) for f in F}; m=max(v.values()); w=[f for f in F if v[f]>m-1e-12]
            print('C14',k,h,'u',u,'lam',lam,w[:3],len(w),'forwards less backwards %.3f'%(m-val4(w[0][::-1],lam,u)))
