import math, numpy as np
from scipy.optimize import minimize
def em(x,m):
    e=np.zeros(m+1); e[0]=1
    for v in x:
        e[1:]=e[1:]+v*e[:-1]
    return e[m]
def logP(p,m): return math.log2(math.factorial(m))+math.log2(max(em(p**2,m),1e-300))
rng=np.random.default_rng(0)
for m in (4,8,16):
    uni=max((math.lgamma(k+1)-math.lgamma(k-m+1)-2*m*math.log(k))/math.log(2) for k in range(m,20*m))
    best=uni
    for k in (m,m+1,m+2,2*m,3*m):
        for t in range(30):
            z0=rng.normal(size=k)
            f=lambda z: -logP(np.exp(z)/np.exp(z).sum(),m)
            r=minimize(f,z0,method='L-BFGS-B'); best=max(best,-r.fun)
    print('lines',2*m,'uniform best',round(uni,3),'any found',round(best,3), flush=True)
