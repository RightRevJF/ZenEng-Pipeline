# Made-up numbers only. A judge that knows the notes and facts true of hearers in general: how well can it foretell one hearer, and a room?
import numpy as np
rng=np.random.default_rng(3)
def R(n,a): return (n*a/(1+(n-1)*a))**.5
print('1. ceiling, formula and count (judge = the shared part itself)')
J=20000
for a in (.10,.20,.46):
    s=rng.normal(0,a**.5,J); row=[]
    for n in (1,10,30,100):
        L=s+rng.normal(0,((1-a)/n)**.5,J); row.append(f'{n}: {R(n,a):.2f} {np.corrcoef(s,L)[0,1]:.2f}')
    print(a,row)
print('2. against print: averages of two groups of strangers (326 and 42): foretold, for agreement .07 and .10:',[round(R(326,a)*R(42,a),3) for a in (.07,.10)],'found .85')
w=.14; m=62; a=(m*w-1)/(m-1); print('   one hearer against the rest of 62, from W=.14:',round(a**.5*R(61,a),2),'found .36')
print('3. does sorting people into two heaps raise agreement by itself? 353 people, 25 pieces, agreement .10, no kinds of people in it')
def icc(X):
    X=X-0; n,k=X.shape[0],X.shape[1]; g=X.mean(); msr=n*((X.mean(0)-g)**2).sum()/(k-1)
    E=X-X.mean(0)-X.mean(1,keepdims=True)+g; mse=(E**2).sum()/((k-1)*(n-1)); return (msr-mse)/(msr+(n-1)*mse)
def km(X):
    best=None
    for _ in range(10):
        c=X[rng.choice(len(X),2,False)]
        for _ in range(60):
            l=((X[:,None]-c)**2).sum(2).argmin(1); c2=np.array([X[l==i].mean(0) if (l==i).any() else c[i] for i in (0,1)])
            if np.allclose(c,c2): break
            c=c2
        q=((X-c[l])**2).sum()
        if best is None or q<best[0]: best=(q,l)
    return best[1]
for name in ('no kinds of people, each man his own level','the same, no levels'):
    o=[]
    for _ in range(30):
        s=rng.normal(0,.10**.5,25); lev=rng.normal(0,.5,(353,1)) if 'own' in name else 0
        X=s+lev+rng.normal(0,.9**.5,(353,25)); l=km(X); o.append((icc(X),icc(X[l==0]),icc(X[l==1])))
    print('  ',name,np.round(np.mean(o,0),3))
print('4. the crowd that sways itself: part c common to all that night, as large as half the shared part (agreement .10 of it all from s)')
a=.10; c=.05
for n in (1,10,100,10**6): print('  ',n,round((a/(a+c+(1-a-c)/n))**.5,2))
print('5. two halves that lean opposite ways: -(x)^2 and -(1-x)^2: each has its best at an end; the average has it at',np.linspace(0,1,101)[np.argmax(-(np.linspace(0,1,101)**2)-(1-np.linspace(0,1,101))**2)])
