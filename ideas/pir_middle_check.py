import numpy as np, math
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def stats(P):
    K=len(P); w,v=np.linalg.eig(P.T); pi=np.real(v[:,np.argmin(abs(w-1))]); pi=pi/pi.sum()
    H=lambda p: -sum(x*math.log2(x) for x in p if x>1e-15)
    h=sum(pi[i]*H(P[i]) for i in range(K))
    P2=P@P; h2=sum(pi[i]*H(P2[i]) for i in range(K))   # H(X_{t+1}|X_{t-1})
    b=h2-h      # I(X_t;X_{t+1}|X_{t-1}) for a first-order chain
    return h,b
def best(K,tries=60):
    out=[]
    def f(x):
        P=np.exp(np.clip(x.reshape(K,K),-30,30)); P/=P.sum(1,keepdims=True); return -stats(P)[1]
    bb=None
    for _ in range(tries):
        r=minimize(f,rng.normal(0,2,K*K),method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-8,'fatol':1e-10})
        if bb is None or r.fun<bb.fun: bb=r
    P=np.exp(np.clip(bb.x.reshape(K,K),-30,30)); P/=P.sum(1,keepdims=True); h,b=stats(P)
    return round(b,3),round(h,3),round(0.5*math.log2(K),3)
for K in (2,3,4,5): print('K',K,'max b, its h, half log K:',best(K))
viol=0
for _ in range(20000):
    K=rng.integers(2,6); P=rng.dirichlet(np.ones(K)*rng.choice([0.1,0.5,1,3]),size=K)
    h,b=stats(P)
    if b>min(h,math.log2(K)-h)+1e-9: viol+=1
print('random chains violating b <= min(h, log K - h):',viol,'of 20000')
