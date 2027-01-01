import numpy as np, itertools
g0=np.random.default_rng(17)
form=lambda g,s:s*g/(1-(1-s)*g)
def room(N,g,s,T=4000):
    """each waits for his own share; returns the mean share singing at the end"""
    know=g0.random((T,N))<g; thr=np.where(g0.random((T,N))<s,0.,g0.random((T,N))); x=np.zeros(T)
    for _ in range(N+1):
        y=(know&(thr<=x[:,None]+1e-12)).mean(1)
        if (y==x).all():break
        x=y
    return x
print('F1 know, formula, forty, four hundred (share singing in 100); silent or nearly (under 1 in 20) rooms of forty')
for s in(.1,.3):
    for g in(.5,.7,.8,.9,.95,1):
        a=room(40,g,s);b=room(400,g,s,600);print(s,g,round(100*form(g,s)),round(100*a.mean()),round(100*b.mean()),'| forty: quiet',round((a<.05).mean(),2))
def clap(N,g,s,lam,tau,T=3000,dt=.02):
    """nobody waits: rate of joining = s0+lam*share singing; over a line of length tau; returns average share singing over the line"""
    know=g0.random((T,N))<g; on=np.zeros((T,N),bool); tot=0;k=int(tau/dt)
    for _ in range(k):
        x=on.mean(1,keepdims=True); on|=know&(g0.random((T,N))<(s+lam*x)*dt); tot+=on.mean()
    return tot/k
a=.7
def splits(H,kmax=8):
    def rec(H,m):
        if H==0:yield ();return
        for i in range(min(H,m),0,-1):
            for r in rec(H-i,i):yield (i,)+r
    return list(rec(H,H))
for s in(.1,.3):
    X={n:room(40,1-a**n,s,6000).mean() for n in range(1,17)}
    F={n:form(1-a**n,s) for n in range(1,17)}
    for H in(8,16):
        sp=splits(H) if H==8 else [x for x in splits(16) if len(x)<=5]
        r=sorted(((sum(X[i] for i in q),q) for q in sp),reverse=True)[:3]; rf=sorted(((sum(F[i] for i in q),q) for q in sp),reverse=True)[:2]
        print('F2/F3 starters',s,'hearings',H,'room of forty',[(round(v,2),q) for v,q in r],'formula',[(round(v,2),q) for v,q in rf])
    print('   curve, forty:',[round(100*X[n]) for n in range(1,13)],'formula',[round(100*F[n]) for n in range(1,13)],'turns at',round(np.log((1-s)/s)/np.log(1/a),1))
print('alone: eight to one',round(1-a**8,2),'two',round(2*(1-a**4),2),'eight lines',round(8*(1-a),2))
for lam,tau in((2.15,4),(2.15,2),(5,2),(2.15,8)):
    C={n:clap(40,1-a**n,.1,lam,tau) for n in range(1,9)}
    r=sorted(((sum(C[i] for i in q),q) for q in splits(8)),reverse=True)[:2]
    print('F4 clapping rate',lam,'line lasts',tau,'curve',[round(100*C[n]) for n in C],'best share-out',[(round(v,2),q) for v,q in r],'all to one',round(C[8],2))
# any way of joining: random nondecreasing F
bad=0
for _ in range(3000):
    k=np.sort(g0.random(21));k[0]=g0.random()*.3*0+k[0]
    Fx=lambda x:np.interp(x,np.linspace(0,1,21),k)
    pr=-1
    for g in np.linspace(.05,1,20):
        x=0.
        for _ in range(400):x=g*Fx(x)
        if x/g<pr-1e-6:bad+=1
        pr=x/g
print('any way of joining: exceptions',bad)
