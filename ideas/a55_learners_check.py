import math
song=[1]*7+[0]   # eight chances, one break (last)
def run(g,H=200,breakpos=7):
    s=[1]*8; s[breakpos]=0
    p=0.5; t=0; out=None
    for h in range(H):
        for x in s:
            sur=-math.log2(p if x else 1-p)
            if h==H-1 and x==0: out=sur
            p+=g(t)*(x-p); t+=1
    return round(out,2)
for name,g in [('fair 1/(t+2)',lambda t:1/(t+2)),('recent: g=0.3',lambda t:0.3),('recent: g=0.1',lambda t:0.1),
               ('first: 1/(t+2)^1.5',lambda t:1/(t+2)**1.5),('first: 1/(t+2)^1.2',lambda t:1/(t+2)**1.2)]:
    print(name,'break at 200th hearing:',run(g))
# point 2: at first hearing, the break after t keepings is louder for larger t, any g in (0,1)
import random
random.seed(1); bad=0
for _ in range(20000):
    gs=[random.random() for _ in range(10)]; p=random.random(); prev=-1
    for t in range(10):
        sur=-math.log2(1-p)
        if sur<prev-1e-12: bad+=1
        prev=sur; p+=gs[t]*(1-p)
print('point 2: random step sizes, cases where a later break was quieter:',bad)
# break point 1: a learner that nearly freezes (sum of g small)
g=lambda t:0.05/(t+2)**1.5
s=[1]*7+[0]; p=0.5; t=0
for h in range(200):
    keeps=[];br=None
    for x in s:
        sur=-math.log2(p if x else 1-p)
        (keeps.append(sur) if x else None)
        if not x: br=sur
        p+=g(t)*(x-p); t+=1
print('frozen learner at 200th hearing: break',round(br,2),'mean keep',round(sum(keeps)/7,2))
