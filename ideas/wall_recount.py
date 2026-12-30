import itertools, math
from collections import Counter
n=6; P=list(itertools.permutations(range(n)))
dear=lambda p: sum(1 for i in range(n) for j in range(i+1,n) if p[j]>p[i])
steps=lambda p: sum(abs(p[i+1]-p[i]) for i in range(n-1))
sq=lambda p: sum((p[i+1]-p[i])**2 for i in range(n-1))
late=lambda p: sum(i*p[i] for i in range(n))   # height late in the breath (later places weigh more)
def hidden(key):
    c=Counter(key(p) for p in P); return sum(v*math.log2(v) for v in c.values())/len(P), max(c.values()), len(c)
for name,key in [('dear only',lambda p:dear(p)),('dear+steps',lambda p:(dear(p),steps(p))),
                 ('dear+steps+squared steps',lambda p:(dear(p),steps(p),sq(p))),
                 ('dear+steps+squared+late height',lambda p:(dear(p),steps(p),sq(p),late(p)))]:
    h,m,k=hidden(key); print(f'{name:34s} hidden {h:.2f} bits of {math.log2(720):.2f}; classes {k}; largest twin class {m}')
# the 101 at dear 7: how they split under the full cost
tw=[p for p in P if dear(p)==7]
c=Counter((steps(p),sq(p),late(p)) for p in tw)
print('dear-7 twins under full cost: classes',len(c),'largest',max(c.values()),'hidden',round(sum(v*math.log2(v) for v in c.values())/len(tw),2),'bits of',round(math.log2(101),2))
