import random, math
random.seed(2)
rest=[5,1,3,1,4,2,1,4,1,3,1,2]  # a made-up rank of rest for the 12 steps (fixed key)
def pull(a,b,r,law): return (r[b%12]/r[a%12])*law(abs(a-b))
laws={'1/d^2':lambda d:1/d**2,'1/d':lambda d:1/d,'e^-d':lambda d:math.exp(-d)}
worst=0
for _ in range(2000):
    t=[random.randint(0,23) for _ in range(random.randint(3,20))]
    t=[x for i,x in enumerate(t) if i==0 or x!=t[i-1]]
    for nm,law in laws.items():
        s=sum(math.log2(pull(a,b,rest,law)/pull(b,a,rest,law)) for a,b in zip(t,t[1:]))
        worst=max(worst,abs(s-2*math.log2(rest[t[-1]%12]/rest[t[0]%12])))
print('fixed rest: largest gap from 2 log2(last/first):',worst)
# rest that changes as the tune goes (a second chord half way): no longer telescopes
rest2=rest[5:]+rest[:5]
gaps=[]
for _ in range(2000):
    t=[random.randint(0,23) for _ in range(12)]
    t=[x for i,x in enumerate(t) if i==0 or x!=t[i-1]]
    h=len(t)//2
    def r(i): return rest if i<h else rest2
    s=sum(math.log2(pull(a,b,r(i),laws['1/d^2'])/pull(b,a,r(i),laws['1/d^2'])) for i,(a,b) in enumerate(zip(t,t[1:])))
    gaps.append(abs(s-2*math.log2(rest2[t[-1]%12]/rest[t[0]%12])))
print('rest changes once, half way: typical gap %.2f bits, largest %.2f; home to home no longer nought'%(sorted(gaps)[len(gaps)//2],max(gaps)))
