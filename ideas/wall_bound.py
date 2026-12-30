import itertools, math
from collections import Counter
for n in (5,6,7,8):
    P=list(itertools.permutations(range(n)))
    def key(p):
        return (sum(1 for i in range(n) for j in range(i+1,n) if p[j]>p[i]), sum(abs(p[i+1]-p[i]) for i in range(n-1)),
                sum((p[i+1]-p[i])**2 for i in range(n-1)), sum(i*p[i] for i in range(n)))
    c=Counter(key(p) for p in P)
    seen=math.log2(len(P))-sum(v*math.log2(v) for v in c.values())/len(P)
    ranges=[max(k[i] for k in c)-min(k[i] for k in c)+1 for i in range(4)]
    print(n,'freedom',round(math.log2(len(P)),2),'seen by 4 exact costs',round(seen,2),'hidden',round(math.log2(len(P))-seen,2),
          'bound sum log2(range+1)',round(sum(math.log2(r) for r in ranges),2),'one-number bound (dear)',round(math.log2(n*(n-1)/2+1),2))
