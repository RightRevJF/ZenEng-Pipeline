import math, itertools
def line_arrow(t,phi):
    n=len(t)
    s=sum(math.log2(sum(phi(t[j]-t[k]) for k in range(j))) for j in range(1,n))
    s-=sum(math.log2(sum(phi(t[k]-t[j]) for k in range(j+1,n))) for j in range(n-1))
    return s
fades={'1/age':lambda a:1/a,'half each line':lambda a:.5**a,'0.8 each':lambda a:.8**a}
for L in (8,12,16):
    out={}
    for n in (3,4,5):
        for nm,phi in fades.items():
            best=0
            for t in itertools.combinations(range(L),n):
                best=max(best,line_arrow(t,phi))
            out[(n,nm)]=round(best,2)
    print('song of',L,'lines:',out,' ceilings',[round(math.log2(math.factorial(n-1)),2) for n in (3,4,5)])
# exponential fade, gaps unbounded: search
import random
random.seed(3)
for nm,phi in fades.items():
    for n in (3,4,5):
        best=0
        for _ in range(40000):
            g=[random.choice([1,2,3,5,8,13,30,80,200,1000]) for _ in range(n-1)]; t=[0]
            for d in g: t.append(t[-1]+d)
            try: best=max(best,line_arrow(t,phi))
            except (ValueError,ZeroDivisionError): pass
        print('unbounded gaps',nm,'n',n,round(best,3))
