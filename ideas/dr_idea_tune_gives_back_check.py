import itertools, random
n=6
inv=lambda p: sum(1 for i in range(n) for j in range(i+1,n) if p[i]>p[j])
T=[p for p in itertools.permutations(range(n)) if inv(p)==8]
print('orders:',len(T))
ham=lambda a,b: sum(x!=y for x,y in zip(a,b))
pairs=[(a,b) for a,b in itertools.combinations(T,2)]
dmin=min(ham(a,b) for a,b in pairs); close=[(a,b) for a,b in pairs if ham(a,b)==dmin]
part=lambda a,b: next(i for i in range(n) if a[i]!=b[i])
from collections import Counter
c=Counter(part(a,b) for a,b in close)
print('least distance',dmin,'pairs',len(close),'part at note 1: %.2f, not before note 4: 1 in %.1f'%(c[0]/len(close), len(close)/sum(v for k,v in c.items() if k>=3) if sum(v for k,v in c.items() if k>=3) else float('inf')))
random.seed(1); N=200000; a1=a2=0
for _ in range(N):
    s=random.sample(T,4)
    a1+= len({x[0] for x in s})==4; a2+= len({x[:2] for x in s})==4
print('four at random: all part at once %.2f, by the second note %.2f'%(a1/N,a2/N))
print('example lines in the 101:', all(tuple(x) in set(T) for x in [(2,1,4,5,3,0),(2,1,5,3,4,0),(1,4,2,5,3,0)]))
