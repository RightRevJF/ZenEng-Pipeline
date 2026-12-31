"""Can one plan have gain above par AND an arrow in what is carried? Made-up plans of four lines, three kinds of line."""
import itertools, random, math, sys
sys.path.insert(0,'reports/codes')
from carry import classes, rect
def props(code,n,q):
    k=math.log(len(code),q)
    d=min(sum(a!=b for a,b in zip(x,y)) for x,y in itertools.combinations(code,2)) if len(code)>1 else n
    arrow=sum(math.log2(classes(code,t)/classes([x[::-1] for x in code],n-t)) for t in range(1,n))
    return k*d/n, arrow, k, d
random.seed(4); q=3; n=4; allw=list(itertools.product(range(q),repeat=n)); best={}
for _ in range(60000):
    code=random.sample(allw,random.randint(2,30)); g,a,k,d=props(code,n,q)
    key='arrow' if abs(a)>1e-9 else 'none'
    if g>best.get(key,(0,))[0]: best[key]=(g,a,k,d,sorted(code))
for key,(g,a,k,d,code) in best.items(): print(key,'best gain %.3f  arrow %.2f  k %.2f d %d  size %d'%(g,a,k,d,len(code)))
g,a,k,d,code=best['arrow']; print(code)
