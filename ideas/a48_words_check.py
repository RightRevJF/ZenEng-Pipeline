import itertools, math, numpy as np
n=6; P=list(itertools.permutations(range(n)))
def e(p): return [sum(1 for i in range(t) if p[i]<p[t]) for t in range(n)]
E=np.array([e(p) for p in P]); dear=E.sum(1)
def logP_direct(w,th=0.5,lam=1.0):
    s=((th-lam*np.array(w))*E).sum(1); lw=-s*math.log(2); return lw-np.logaddexp.reduce(lw)
def logP_closed(w,th=0.5,lam=1.0):
    out=np.zeros(len(P))
    for t in range(n):
        q=0.5**(th-lam*w[t]); Zt=sum(q**k for k in range(t+1))
        out+=E[:,t]*math.log(q)-math.log(Zt)
    return out
rng=np.random.default_rng(0)
for _ in range(4):
    w=rng.random(n); print('closed vs direct max diff',np.abs(logP_direct(w)-logP_closed(w)).max())
tw=np.where(dear==7)[0]
for name,w in (('w s w s w s',[0,1,0,1,0,1]),('s w s w s w',[1,0,1,0,1,0]),('first metre, 4th carries sense',[0,1,0,2,0,1])):
    f=E[tw]@np.array(w,float); steps=len(set(np.round(f,9))); best=P[tw[f.argmax()]]; worst=P[tw[f.argmin()]]
    print(f'{name:32s} steps {steps:3d} best {best} worst {worst}')
# best for metre 1 scored under metre 2
w1=np.array([0,1,0,1,0,1.]); w2=np.array([1,0,1,0,1,0.])
f1=E[tw]@w1; f2=E[tw]@w2; b1=tw[f1.argmax()]
print('metre-1 best under metre 2: rank from top',(f2>f2[list(tw).index(b1)]).sum()+1,'of 101; is it the minimum?',f2[list(tw).index(b1)]==f2.min())
# 1/V: tune drawn for the average weights of V verses; what it says of one verse's own sense beyond the bare metre
def info(V,R=4000,th=0.5):
    vals=[]
    wm=np.array([0,.5,0,.5,0,.5])
    lm=logP_closed(wm,th)
    for _ in range(R//100):
        ws=[]
        for v in range(V):
            w=np.zeros(n); w[[1,3,5]]=rng.permutation([1,.4,.1]); ws.append(w)
        wbar=np.mean(ws,0); pb=np.exp(logP_closed(wbar,th))
        lv=logP_closed(ws[0],th)
        vals.append((pb*(lv-lm)).sum()/math.log(2))
    return np.mean(vals)
print('bits a line beyond bare metre, V=1,2,4,8:',[round(info(V),3) for V in (1,2,4,8)])
def kl(V,R=3000,th=0.5):
    wm=np.array([0,.5,0,.5,0,.5]); lm=logP_closed(wm,th); out=[]
    for _ in range(R):
        ws=[np.zeros(n) for v in range(V)]
        for w in ws: w[[1,3,5]]=rng.permutation([1,.4,.1])
        lb=logP_closed(np.mean(ws,0),th); pb=np.exp(lb); out.append((pb*(lb-lm)).sum()/math.log(2))
    return np.mean(out)
print('KL(tune for the average of V verses || tune for bare metre), bits:',[round(kl(V),3) for V in (1,2,4,8)])
