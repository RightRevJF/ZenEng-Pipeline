import numpy as np
g=np.random.default_rng(23)
def kept(N,a,n,p,f,T=3000):
    """each singer has the note with 1-a^n; else custom: maker's note p, favourite other f, the rest scattered over 5 others"""
    q=a**n; rest=max(0,1-p-f); pr=np.array([1-q+q*p,q*f]+[q*rest/5]*5); c=g.multinomial(N,pr/pr.sum(),T)
    return (c[:,0]>c[:,1:].max(1)).mean()
bad=0;tot=0
for _ in range(1500):
    a=g.uniform(.3,.95);n=g.integers(0,7);p=g.uniform(0,.9);f=g.uniform((1-p)/6,1-p)
    d=a**n*(1+f-p)-1
    if abs(d)<.12: continue
    tot+=1;bad+=(kept(3000,a,n,p,f,300)>.5)!=(d<0)
print('law against large rooms: tried',tot,'exceptions',bad)
a=.7;home=(.7,.2);away=(.2,.7)
need=lambda p,f,a:0 if p>=f else np.log(1+f-p)/np.log(1/a)
for nm,(p,f) in(('home, where the tune leads there',home),('away',away)):print(nm,'needs',round(need(p,f,a),2),'hearings; forty, kept after n=0..4:',[round(kept(40,a,n,p,f),2) for n in range(5)])
# the two clauses on four returns, both facts: which ending where
for last,ret in(('home','away'),('away','home'),('home','home'),('away','away')):
    P=dict(home=home,away=away);r=[]
    for j in(1,2,3,4):            # whole singings of the song behind them (led once at least)
        kr=kept(40,a,3*j,*P[ret]);kl=kept(40,a,j,*P[last]);r.append(round(kr**1*kl,2))
    print('returns',ret,', last',last,'| room keeps both endings after 1,2,3,4 singings:',r,'| last ending tells the end:',last!=ret)
