import csv, math, itertools, numpy as np
from scipy.stats import norm
rows=list(csv.DictReader(open('/tmp/lf/fig6.csv')))
o=[r['order_ranks'] for r in rows]
def dear(s): s=[int(c) for c in s]; return sum(1 for i in range(4) for j in range(i+1,4) if s[j]>s[i])
D=np.array([dear(s) for s in o]); L=np.array([int(s[-1]) for s in o])
assert all(D==np.array([int(r['dear_pairs']) for r in rows]))
pM=np.array([float(r['said_happy_with_major_third']) for r in rows]); pm=np.array([float(r['said_happy_with_minor_third']) for r in rows])
lean=(norm.ppf(pM)+norm.ppf(pm))/2
print('lean recomputed max diff', np.abs(lean-np.array([float(r['lean_probit']) for r in rows])).max().round(4))
def fit(X,y):
    X=np.column_stack([np.ones(len(y))]+X); b,*_=np.linalg.lstsq(X,y,rcond=None); r=y-X@b
    return b, 1-r.var()/y.var()
b,r2=fit([D,L],lean); print('dear+last: b',b.round(3),'R2',round(r2,3))
print('dear alone R2',round(fit([D],lean)[1],3),' last alone R2',round(fit([L],lean)[1],3))
def within(y):
    tot=((y-y.mean())**2).sum(); w=sum(((y[D==d]-y[D==d].mean())**2).sum() for d in set(D)); return w/tot
print('share of lean variance within equal-cost classes: data',round(within(lean),3),
      ' if lean = c*last only', round(within(L.astype(float)),3), ' if dear only',round(within(D.astype(float)),3),
      ' fitted line', round(within(np.column_stack([np.ones(24),D,L])@b),3))
for a,bb in (('2103','1230'),):
    i,j=o.index(a),o.index(bb); print(a,bb,'lean',lean[i].round(3),lean[j].round(3),'diff',(lean[i]-lean[j]).round(3),'line diff',(b[2]*(L[i]-L[j])).round(3))
H=lambda p: 0 if p<=0 or p>=1 else -p*math.log2(p)-(1-p)*math.log2(1-p)
def info(p):
    tot=0
    for d in set(D):
        idx=np.where(D==d)[0]; pb=p[idx].mean(); tot+=len(idx)*(H(pb)-np.mean([H(x) for x in p[idx]]))
    return tot/24
print('bits per answer given cost: major',round(info(pM),4),'minor',round(info(pm),4),'pooled (mean of the two)',round(info((pM+pm)/2),4))
print('open bits given cost', round(sum(np.log2((D==d).sum()) for d in D)/24,3))
# 6-note twins of dear 7: end known
n=6
def dear6(p): return sum(1 for i in range(n) for j in range(i+1,n) if p[j]>p[i])
tw=[p for p in itertools.permutations(range(n)) if dear6(p)==7]
from collections import Counter
c=Counter(p[-1] for p in tw)
after=sum(v*math.log2(v) for v in c.values())/len(tw)
print('twins',len(tw),'open',round(math.log2(len(tw)),2),'after end known',round(after,2),'=',round(2**after,1),'alike; by end',sorted(c.items()))
