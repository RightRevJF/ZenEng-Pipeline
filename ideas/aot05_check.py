import math, itertools
def h(x): return 0 if x<=0 or x>=1 else -x*math.log2(x)-(1-x)*math.log2(1-x)
def H(q): return -sum(v*math.log2(v) for v in q if v>0)
# 1. pointwise: one song, J joins, S stopped short (all kept), and m-S chance repeats among the home joins.
worst=-9
for K in (2,3,4,8):
    for J in range(1,13):
        for S in range(J+1):
            for extra in range(J-S+1):
                m=S+extra
                rule=-(J-S)*math.log2(K)
                r=m/J
                hab=(m*math.log2(r) if m else 0)+((J-m)*math.log2((1-r)/(K-1)) if J>m else 0)
                D=rule-hab
                worst=max(worst,D-J*h(S/J))
print('one song: largest excess of rule-over-best-habit above joins x h(own share): %.2e'%worst)
# 2. uneven openings: arrow per join = h(p) - (1-p) H(q)
for p in (.5,.75):
    for name,qf in (('even',lambda K:[1/K]*K),('halving',lambda K:[2.0**-(i+1) for i in range(K-1)]+[2.0**-(K-1)])):
        print(p,name,[(K,round(h(p)-(1-p)*H(qf(K)),2)) for K in (2,4,8,16,64)])
