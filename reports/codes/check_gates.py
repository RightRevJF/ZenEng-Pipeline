import numpy as np
from statistics import NormalDist
nd=NormalDist(); rng=np.random.default_rng(1); i=lambda s: nd.pdf(nd.inv_cdf(1-s))/s
print('i(s):',{s:round(i(s),2) for s in (.9,.75,.5,.25,.1,.01)})
N=4_000_000; r=.4
print('two judges, each r=0.4, agreeing by c: counted | 0.40 r/P | share passing both')
for c in (0,.3,.6,.9,.999):
    x=rng.normal(size=N); y=c*x+np.sqrt(1-c*c)*rng.normal(size=N); b=r/(1+c); v=1-2*b*b*(1+c)
    w=b*(x+y)+np.sqrt(v)*rng.normal(size=N); k=(x>0)&(y>0)
    print(f'  {c}: {w[k].mean():.3f} | {nd.pdf(0)*r/k.mean():.3f} | {k.mean():.3f}')
ss=np.exp(-np.linspace(1e-4,14,20000)); e=np.array([i(float(s)) for s in ss])/np.log2(1/ss)
print('gain for each bit falls without a turn:',bool((np.diff(e)<1e-9).all()),'; at keep 99, 90, 50, 10, 1 in 100:',[round(i(s)/np.log2(1/s),2) for s in (.99,.9,.5,.1,.01)])
m10=np.sort(rng.normal(size=(400000,10)),1)[:,-1].mean(); B=np.log2(10)
print(f'best of ten by one judge: {m10:.2f} r'); 
for J in (1,2,3,4,6,10): s=2**(-B/J); print(f'  {J} unlike judges sharing the same {B:.1f} bits, each keeps {100*s:.0f} in 100: {J*i(s):.2f} r, {J*i(s)/m10:.2f} times')
# long tail: worth = r*mark + rest, rest and mark skewed
def sk(n): z=rng.exponential(size=n)**1.6; return z
z=sk(N); mu,sd=z.mean(),z.std()
for name,mark,rest in (('tail in the rest, marks bell-shaped',rng.normal(size=N),(sk(N)-mu)/sd),('tail in the marks too',(sk(N)-mu)/sd,(sk(N)-mu)/sd)):
    w=r*mark+np.sqrt(1-r*r)*rest; h=mark>np.median(mark); t=w[:N//10*10].reshape(-1,10); a=mark[:N//10*10].reshape(-1,10).argmax(1)
    print(f'  {name}: half gate adds {w[h].mean()/r:.2f} r; best of ten {t[np.arange(len(t)),a].mean()/r:.2f} r')
# judge's mark bends: worth goes with exp(mark)
x=rng.normal(size=N); g=(np.exp(x)-np.exp(.5))/np.sqrt(np.exp(2)-np.exp(1)); w=.4*g+np.sqrt(1-.16)*rng.normal(size=N); rr=np.corrcoef(x,w)[0,1]; a=x.reshape(-1,10).argmax(1)
print(f'  worth bends upward with the mark (r={rr:.2f}): half gate {w[x>0].mean()/rr:.2f} r; best of ten {w.reshape(-1,10)[np.arange(len(a)),a].mean()/rr:.2f} r')
