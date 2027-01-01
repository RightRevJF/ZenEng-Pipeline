import numpy as np
rng=np.random.default_rng(4)
def stat(T):
    n=len(T); return np.linalg.lstsq(np.vstack([T.T-np.eye(n),np.ones(n)]),np.r_[np.zeros(n),1],rcond=None)[0]
w=0
for _ in range(500):
    n=rng.integers(3,12); A,B=rng.dirichlet(np.ones(n),n),rng.dirichlet(np.ones(n),n); q=rng.random()*.98
    w=max(w,abs(stat(q*np.eye(n)+(1-q)*(A+B)/2)-stat((A+B)/2)).max(),abs(stat(A@np.eye(n)@B)-stat(A@B)).max())
print('F1 largest difference a copier made:',f'{w:.1e}')
for r in (.9,.95):
    d=(1-r)*.4/((1-r)*.4+r*.6); p=(1-r)*.6/((1-r)*.6+r*.4); E=(.4+p)/(1+p+d)
    N=400000; v=np.zeros((12,N)); long=None
    for j in range(200):
        g=rng.random(N)<.5; u=rng.random(N)
        new=np.where(g,u<.4,(u<.6) if j==0 else np.where(x==1,u<1-d,u<p)).astype(int); x=new
        if j<12: v[j]=x
    print(f'F2 r={r}: p {p:.3f} d {d:.3f}; sheep alone end at {p/(p+d):.3f}; formula {E:.3f}; twelfth juror {v[11].mean():.3f}; all twelve {v.mean():.3f}; long row {x.mean():.3f}')
worst=0
for _ in range(40):
    K=rng.integers(2,5); a=rng.exponential(5,K)+.1; b=rng.exponential(5,K)+.1; n=int(rng.integers(1,60)); w_=rng.dirichlet(np.ones(K)); y=np.full(200000,n//2)
    for _g in range(150):
        k=rng.choice(K,len(y),p=w_); y=rng.binomial(n,rng.beta(a[k]+y,b[k]+n-y))
    c=(a+b)/(a+b+n); m=a/(a+b); worst=max(worst,abs(y.mean()/n-(w_*c*m).sum()/(w_*c).sum()))
print('F3 worst miss over 40 mixtures who weigh:',round(100*worst,2),'in 100')
for n in (10,100):
    a,b,q=np.array([1,100.]),np.array([1,1.]),np.array([.95,.05]); c=(a+b)/(a+b+n); m=a/(a+b); print(f'  95 flat and 5 very sure, each hears {n}: formula {(q*c*m).sum()/(q*c).sum():.3f}')
ends=0
for _ in range(2000):
    x=list(rng.integers(0,6,6)); f=x[0]; hands=0
    while len(set(x))>1:
        hands+=1
        if rng.random()<.01:
            i=[j for j in range(1,6) if x[j]!=x[j-1]]; j=i[rng.integers(len(i))]; x[j]+=1 if x[j-1]>x[j] else -1
        if hands>10**5: break
    ends+=x==[f]*6
print('F4 rows ending on the first note:',100*ends/2000,'in 100')
