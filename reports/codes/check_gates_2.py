import numpy as np
rng=np.random.default_rng(2); N=4_000_000; J=4
def go(name,f):
    X=rng.normal(size=(N,J)); G=f(X); G=(G-G.mean(0))/G.std(0); w=.35*G.sum(1)+np.sqrt(1-J*.35**2)*rng.normal(size=N)
    keep=np.ones(N,bool)
    for j in range(J): keep&=X[:,j]>np.quantile(X[:,j],1-.1**(1/J))
    a=X[:,0].reshape(-1,10).argmax(1); b1=w.reshape(-1,10)[np.arange(len(a)),a]
    s=X.sum(1).reshape(-1,10); b2=w.reshape(-1,10)[np.arange(len(a)),s.argmax(1)]
    top=np.quantile(w,.999)
    print(f'{name}: four loose gates (keep {100*keep.mean():.0f} in 100) add {w[keep].mean():.2f}; best of ten by one of the four {b1.mean():.2f}; best of ten by all four together {b2.mean():.2f} | chance the pick is among the best 1 in 1,000: gates {1000*(w[keep]>top).mean():.1f}, one {1000*(b1>top).mean():.1f}, four together {1000*(b2>top).mean():.1f} times what it was')
go('bell-shaped            ',lambda x:x)
go('worth climbs steeply at the top of each mark',lambda x:np.exp(x))
go('very steeply',lambda x:np.exp(1.6*x))
