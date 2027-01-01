# second hand on codes' CHECK_what_choosing_adds: two halvings; gates against the best of ten when worth has a long tail. Made-up numbers.
import numpy as np
rng=np.random.default_rng(7)
N=4_000_000; r=.4
def marks(t,k,q):
    # k marks each corr r with t, pairwise corr q (q>=r*r)
    c=rng.standard_normal(t.size); s=np.sqrt(max(0.0,q-r*r)); u=np.sqrt(1-r*r-s*s)
    return [r*t+s*c+u*rng.standard_normal(t.size) for _ in range(k)]
t=rng.standard_normal(N)
for q in (.16,.4,.7):
    a,b=marks(t,2,q); ok=(a>0)&(b>0); P=ok.mean()
    print('two halvings q',q,'counted',round(t[ok].mean(),3),'formula',round(r*.39894/P,3))
def run(name,w):
    w=(w-w.mean())/w.std(); M=marks(w,4,.16)
    th=[np.quantile(m,1-.5623) for m in M]; ok=np.ones(N,bool)
    for m,h in zip(M,th): ok&=m>h
    W=w.reshape(-1,10); m0=M[0].reshape(-1,10); S=sum(M).reshape(-1,10); i=np.arange(W.shape[0])
    g=w[ok]; one=W[i,m0.argmax(1)]; four=W[i,S.argmax(1)]; top=np.quantile(w,.999)
    print(name,'share',round(ok.mean(),3),'gates',round(g.mean(),2),'best of ten, one',round(one.mean(),2),'four added',round(four.mean(),2),'top in 1000: x',*[round((v>top).mean()/.001,1) for v in (g,one,four)])
z=rng.standard_normal(N)
run('bell',z); run('steep',np.exp(z)); run('very steep',np.exp(1.6*z))
print('--- marks follow the RANK of worth (a bell), worth itself has the long tail')
def run2(name,f,r=.4):
    z=rng.standard_normal(N); w=f(z); w=(w-w.mean())/w.std()
    M=[r*z+np.sqrt(1-r*r)*rng.standard_normal(N) for _ in range(4)]
    h=0.1569*-1
    ok=np.ones(N,bool)
    for m in M: ok&=m>np.quantile(m,1-.5623)
    W=w.reshape(-1,10); i=np.arange(W.shape[0]); m0=M[0].reshape(-1,10); S=sum(M).reshape(-1,10)
    g=w[ok]; one=W[i,m0.argmax(1)]; four=W[i,S.argmax(1)]; top=np.quantile(w,.999)
    print(name,'share',round(ok.mean(),3),'gates',round(g.mean(),2),'one',round(one.mean(),2),'four',round(four.mean(),2),'top x',*[round((v>top).mean()/.001,1) for v in (g,one,four)])
run2('bell',lambda z:z); run2('steep',np.exp); run2('very steep',lambda z:np.exp(1.6*z))
run2('bell r.6',lambda z:z,.6); run2('steep r.6',np.exp,.6); run2('very steep r.6',lambda z:np.exp(1.6*z),.6)
