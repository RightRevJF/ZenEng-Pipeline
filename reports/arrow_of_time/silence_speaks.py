"""Arrow of time, 1 Jan 2027. Forecasts G1 to G3 in CHECK_silence_speaks.md, pushed first. Hearers drawn as in first principles' whole_or_in_pieces.py.
Before the turn the refrain opens with chance a if the end is glad, b if it is sad; the hearer knows a, b and p and keeps his chances straight; then the turning line tells all."""
import random
def hearer(r):
    while True:
        ap=r.uniform(.2,3); bp=r.uniform(0,ap/2); an=r.uniform(.2,6); bn=r.uniform(0,an/2); mu=lambda x:(ap*x-bp*x*x) if x>=0 else (an*x+bn*x*x)
        if bp>.01*ap and bn>.01*an and all(-mu(-k/20)>=mu(k/20) for k in range(1,21)): return mu,an/ap
def feel(mu,p,a,b):
    g=s=0
    for op in (1,0):
        x,y=(a,b) if op else (1-a,1-b); d=p*x+(1-p)*y
        if d==0: continue
        q=p*x/d; g+=x*(mu(q-p)+mu(1-q)); s+=y*(mu(q-p)+mu(-q))
    return g,s
r=random.Random(5); G=[i/10 for i in range(11)]; bad=0; n=[0,0]; win=[0,0]; N=4000
for _ in range(N):
    mu,l=hearer(r); p=r.uniform(.2,.8); qg,qs=mu(1-p),mu(-p); Q=p*qg+(1-p)*qs
    for a in G[1:]:
        g,s=feel(mu,p,a,0); bad+=g>qg+1e-9 or s>qs+1e-9
    best=max((lambda t:p*t[0]+(1-p)*t[1])(feel(mu,p,a,b)) for a in G for b in G)
    for i,c in enumerate((l>=2,l<1.2)): n[i]+=c; win[i]+=c and best>Q+1e-9
print("G1 exceptions:",bad,"| G2 loss twice a gain or more:",n[0],"hearers, some habit beats quiet for",round(100*win[0]/n[0],1),"in 100 | G3 loss under a fifth more:",n[1],"hearers,",round(100*win[1]/max(1,n[1]),1),"in 100")
