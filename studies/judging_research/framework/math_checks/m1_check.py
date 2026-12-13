"""M1 check (judging research, 13 Dec 2026): rerun research vectors' optimiser from 60 starts and by differential evolution, free the
song's two ends, and compare massing the first pair with massing the last. Reads m1_spacing_optimum.py from research-vectors at d8ab3abe:
    git show d8ab3abe:reports/research_vectors/code/m1_spacing_optimum.py > m1.py; python3 m1_check.py"""
import sys, math
import numpy as np
sys.path.insert(0, ".")
import m1
from scipy.optimize import minimize, differential_evolution
D,L,R=180.0,8.0,7
def times_free(x, n):
    # n+1 softmax shares: slack before first, n-1 gaps' free parts, slack after last
    w=np.exp(x-x.max()); w/=w.sum(); free=D-n*L
    lead=free*w[0]; gaps=L+free*w[1:n]
    t=np.concatenate([[lead], lead+np.cumsum(gaps)])
    return t
out={}
for name,P in m1.SETS.items():
    print('==',name)
    for n in range(3,11):
        mb,tb=m1.best_schedule(n,D,L,R,P)
        free=(D-L)-(n-1)*L
        f=lambda x: -m1.activation_after(list(np.concatenate([[0.0],np.cumsum(L+free*(np.exp(np.r_[0,x]-np.r_[0,x].max())/np.exp(np.r_[0,x]-np.r_[0,x].max()).sum()))])),D,R,P)
        rng=np.random.default_rng(7); best=None
        for k in range(60):
            x0=rng.normal(0,1.5,n-2)
            r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=20000,xatol=1e-8,fatol=1e-12))
            r=minimize(f,r.x,method='Powell')
            if best is None or r.fun<best.fun: best=r
        de=differential_evolution(f,[(-6,6)]*(n-2),seed=3,tol=1e-10,maxiter=3000,polish=True)
        m60=-best.fun; mde=-de.fun
        # free endpoints
        g=lambda x: -m1.activation_after(list(times_free(x,n)),D,R,P)
        bf=None
        for k in range(30):
            x0=rng.normal(0,1.5,n+1); r=minimize(g,x0,method='Nelder-Mead',options=dict(maxiter=20000,xatol=1e-8,fatol=1e-12))
            if bf is None or r.fun<bf.fun: bf=r
        tf=times_free(bf.x,n)
        me=m1.activation_after(m1.even(n,D,L),D,R,P)
        tbest = tb if mb>=max(m60,mde)-1e-9 else None
        g60=np.diff(np.concatenate([[0.0],np.cumsum(L+free*(np.exp(np.r_[0,best.x]-np.r_[0,best.x].max())/np.exp(np.r_[0,best.x]-np.r_[0,best.x].max()).sum()))]))
        print(f"n {n:2d} p: page {m1.recall(mb,P):.5f} 60starts {m1.recall(m60,P):.5f} DE {m1.recall(mde,P):.5f} even {m1.recall(me,P):.5f} freeends {m1.recall(-bf.fun,P):.5f} lead {tf[0]:.1f} tail {D-L-tf[-1]:.1f} | gaps60 {' '.join(f'{x:.0f}' for x in g60)} | page {' '.join(f'{x:.0f}' for x in np.diff(tb))}")
print("== massing one pair, from even spacing")
for name,P in m1.SETS.items():
  for n in (4,6):
    ev=m1.even(n,D,L); pe=m1.recall(m1.activation_after(ev,D,R,P),P)
    first=[0,L]+list(np.linspace(L,D-L,n-1))[1:]
    last=list(np.linspace(0,D-2*L,n-1))+[D-L]
    pf=m1.recall(m1.activation_after(first,D,R,P),P); pl=m1.recall(m1.activation_after(last,D,R,P),P)
    allm=m1.recall(m1.activation_after([i*L for i in range(n)],D,R,P),P)
    print(name,n,f"even {pe:.4f}  first pair massed {pf:.4f} ({(pf/pe-1)*100:+.1f}%)  last pair massed {pl:.4f} ({(pl/pe-1)*100:+.1f}%)  all massed {allm:.4f} ({(allm/pe-1)*100:+.1f}%)")
