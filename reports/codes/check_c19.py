import itertools, numpy as np
rng=np.random.default_rng(6); H,n=4,4; L=list(itertools.product(range(H),repeat=n)); D=lambda a,b:sum(u!=v for u,v in zip(a,b))
bad=tot=0
for a in L[::5]:
    for c in L:
        if D(a,c)==2:
            tot+=1; i=[k for k in range(n) if a[k]!=c[k]][0]; b=list(a); b[i]=c[i]; b=tuple(b)      # b: one apart from a
            bad+= not (D(a,c)==2 and c not in (a,b))                                              # a sung as c: unheard with book {a,c}, heard with book {a,b}
print('F1 pairs two apart',tot,'without such a double miss',bad)
ok=True
for e in np.linspace(.01,.49,49):
    for kinds in (1,2,3):                 # a miss lands on one of so many other notes, evenly
        p=e/kinds; one=p*(1-e)**(n-1); two=p*p*(1-e)**(n-2); ok&=two<one
print('F2 two apart less often unheard for every e under a half:',bool(ok),'| at e=.6, a miss with one place to land: one apart',round(.6*.4**3,3),'two apart',round(.36*.16,3))
for k in range(1,7):
    x,y=rng.random((400000,k)),rng.random((400000,k)); print(f'F3 {k} jobs: {((x>=y).all(1)|(y>=x).all(1)).mean():.4f} against {2/2**k:.4f}',end=' | ')
print()
# linked jobs: each job's mark = shared part + own part
for c in (.3,.6,.9):
    z=lambda:np.sqrt(c)*rng.normal(size=(300000,1))+np.sqrt(1-c)*rng.normal(size=(300000,5)); x,y=z(),z(); print(f'   five jobs that agree by {c}: {((x>=y).all(1)|(y>=x).all(1)).mean():.3f}')
for name,sd in (('bottoms spread over an octave, widths 10 to 20',6),('over two octaves',12)):
    lo=rng.uniform(0,2*sd,(400000,2)); w=rng.uniform(10,20,(400000,2)); hi=lo+w; ins=((lo[:,0]<=lo[:,1])&(hi[:,0]>=hi[:,1]))|((lo[:,1]<=lo[:,0])&(hi[:,1]>=hi[:,0])); print(f'F4 {name}: neither inside the other {100*(1-ins.mean()):.0f} in 100; no common room at all {100*((np.minimum(hi[:,0],hi[:,1])-np.maximum(lo[:,0],lo[:,1]))<0).mean():.0f}')
