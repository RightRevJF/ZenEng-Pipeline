import itertools, math, numpy as np
from scipy.optimize import minimize
exec(open('/tmp/lf/a48.py').read().split("rng=np.random.default_rng(0)")[0])
rng=np.random.default_rng(3)
# row 3 under the climb
w3=np.array([0,.3,0,1,0,.3]); tw=np.where(dear==7)[0]; f=E[tw]@w3
print('row 3: steps',len(set(np.round(f,9))),'best',P[tw[f.argmax()]])
# 2/V-1 law, more samples
wm=np.array([0,.5,0,.5,0,.5]); lm=logP_closed(wm)
def fit(V,R=6000):
    out=[]
    for _ in range(R):
        ws=[np.zeros(n) for v in range(V)]
        for w in ws: w[[1,3,5]]=rng.permutation([1,.4,.1])
        pb=np.exp(logP_closed(np.mean(ws,0))); out.append((pb*(logP_closed(ws[0])-lm)).sum()/math.log(2))
    a=np.array(out); return a.mean(), a.std()/math.sqrt(R)
K,_=fit(1)
for V in (1,2,3,4,8):
    m,s=fit(V); print('V',V,'fit',round(m,4),'+-',round(s,4),' law K(2/V-1)',round(K*(2/V-1),4))
# S(e,f) by departure, weak-strong metre, mean effort 7
X=np.array(P,float)
Mk=np.zeros((len(P),n))
for t in range(1,n): Mk[:,t]=np.abs(X[:,t]-X[:,:t].mean(1))
F=Mk@np.array([0,1,0,1,0,1.])
D=dear.astype(float)
def S(e,fv):
    def g(v):
        th,la=v; a=(-th*D+la*F)*math.log(2); return th*e-la*fv+ (np.logaddexp.reduce(a))/math.log(2)
    r=minimize(g,[0,0],method='Nelder-Mead',options={'xatol':1e-9,'fatol':1e-11,'maxiter':20000}); return r.fun
f0=F.mean()   # at e=7 the free line has theta=0 (mean dear is 7.5? check)
print('mean dear over all',D.mean())
fmax=F[D==7].max()  # an upper reference: the best twin at effort 7
print('f0',round(f0,3),'fmax among dear 7',round(fmax,3),'max F overall',round(F.max(),3))
for frac in (0,.25,.5,.75,.9):
    print(frac, round(S(7,f0+frac*(fmax-f0)),2), ' (to overall max:',round(S(7,f0+frac*(F.max()-f0)),2),')')
