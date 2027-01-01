"""Counts for the mend of L2 (31 Dec): which of my arrows need to know how fast a new thing becomes one piece. Made-up letters and sizes; no song opened."""
import random
random.seed(9)
def waits(f):
    p={}
    for i,c in enumerate(f): p.setdefault(c,[]).append(i)
    return [[b-a for a,b in zip(v,v[1:])] for v in p.values()]
def load(f,s): return sum(g*s[len(w)+1][j] for w in waits(f) for j,g in enumerate(w))
def forms(n):
    def rec(s,k):
        if len(s)==n: yield s; return
        for i in range(k+1): yield from rec(s+chr(65+i),max(k,i+1))
    yield from rec('',0)
F=list(forms(8)); grow=[f for f in F if all(all(a<=b for a,b in zip(w,w[1:])) for w in waits(f))]
bad=0; ab=0; T=300
for _ in range(T):
    base=sorted([1+5*random.random() for _ in range(9)],reverse=True); s={h:base for h in range(2,10)}
    bad+=sum(load(f,s)>load(f[::-1],s)+1e-12 for f in grow); ab+=load('AABA',s)>=load('ABAA',s)
print('Q1 forms whose waits only grow',len(grow),'heavier forwards:',bad,'; AABA not lighter:',ab,'of',T)
heavier=0; lighter={}; N=20000
for q in (0,.1,.35,.7,1):
    L=0; tp=tw=0
    for _ in range(N):
        k=random.randint(2,4); ln=[random.randint(2,5) for _ in range(k)]; w=sum(ln)
        a=[1 if random.random()<q else x for x in ln]; b=[1 if random.random()<q else x for x in ln]
        pf=max(max(ln),sum(a)); wf=max([w]+b); heavier+=pf>wf; L+=pf<wf; tp+=w+sum(a); tw+=w+sum(b)
    lighter[q]=round(L/N,2); print('Q2 q',q,'parts first lighter in',lighter[q],'totals',round(tp/N,2),round(tw/N,2))
print('Q2 parts first heavier, ever:',heavier)
