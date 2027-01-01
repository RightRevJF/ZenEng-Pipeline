import numpy as np
rng=np.random.default_rng(7)
def both(P): # rows words (equally likely), columns tunes
    m=P.mean(0); col=np.log2((P**2).sum(1).mean()/(m**2).sum())
    with np.errstate(divide='ignore',invalid='ignore'): sh=np.nansum(np.where(P>0,P*np.log2(P/m),0),1).mean()
    one=np.log2((P**2).sum(1)/(P*m).sum(1)); return col,sh,one
for a in (.3,1,3):
  for X in (2,8,50):
    neg=tot=0; bad=0; hi=0; D=[]
    for _ in range(3000):
        base=rng.dirichlet(np.ones(X)); P=rng.dirichlet(np.maximum(base*X*a,1e-3),size=10)
        c,s,o=both(P); neg+=(o<-1e-12).sum(); tot+=len(o); bad+=c<-1e-12; hi+=c>s; D.append((c,s))
    D=np.array(D); print(f'tunes {X:3}, leaning {a}: one verse under nought {100*neg/tot:.0f} in 100; average under nought {bad}; by pairs {D[:,0].mean():.2f} bits, plain average {D[:,1].mean():.2f}; pairs the larger in {100*hi/3000:.0f} in 100')
print('borrowers, a million tunes, many words')
for N in (1e3,1e6):
  for r in (0,.01,.03,.1,.3):
    C=10**9 # so many words that the known tunes are spread like all the rest
    same=r*r+2*r*(1-r)/N+(1-r)**2/N; col=np.log2(same*N)
    p1=r+(1-r)/N; p0=(1-r)/N; sh=p1*np.log2(p1*N)+(N-1)*p0*np.log2(p0*N) if r>0 else 0
    print(f'  tunes {int(N)}, borrowers {r}: by pairs {col:.1f} bits, plain average {sh:.2f}')
import math; print('fullest kind of 505 in 8:',math.ceil(505/8),'in 16:',math.ceil(505/16),'bits to name one:',round(math.log2(505),2))
