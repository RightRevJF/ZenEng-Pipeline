import numpy as np, itertools
W=np.zeros(16)
for l in itertools.permutations(range(6)): W[sum(l[i]<l[j] for i in range(6) for j in range(i+1,6))]+=1
e=np.arange(16); T=np.concatenate([[0],np.geomspace(1e-4,60,60000)])
L=np.log(W)[None]-T[:,None]*e; mx=L.max(1,keepdims=True); P=np.exp(L-mx); Z=P.sum(1,keepdims=True); P/=Z
E=(P*e).sum(1); S=(np.log(Z[:,0])+mx[:,0]+T*E)  # nats
def best(theta,n,r,M,c,told=None): # brute: the most over the whole family
    told=M if told is None else told
    v=told*np.minimum(S,r*c*np.log(2))-theta*n*r*E
    m=v.max(); return E[v>=m-1e-9*max(1,abs(m))].min()
print('two bits a hearing, price 1, twenty people: one voice three times %.2f; all, three times %.2f; one voice once %.2f'%(best(1,1,3,20,2),best(1,20,3,20,2),best(1,1,1,20,2)))
bad=[0,0]; tot=0; eq=0
for th in (.05,.2,1,4):
  for M in (2,6,30):
    for c in (.5,1,2,3,5,9):
      for r in (1,2,3,5):
        ns=sorted({1,2,M//2 or 1,M-1 or 1,M})
        for k,t in enumerate((lambda n:M,lambda n:M-n)):
            x=[best(th,n,r,M,c,t(n)) for n in ns]; bad[k]+=any(b>a+.02 for a,b in zip(x,x[1:]))
            if k==0: tot+=1; eq+=abs(x[0]-x[-1])<.02
print('settings',tot,'; more voices dearer: all counted as told',bad[0],'; singers not told',bad[1],'; who sings makes no difference in',eq)
