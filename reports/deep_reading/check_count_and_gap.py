# Made-up lists only. In a sitting of N plays where a piece comes n times, how far apart do its returns stand? And: can one curve serve close and half listening?
import random
random.seed(1)
def order(counts):
    while True:
        L=[k for k,c in counts.items() for _ in range(c)]; random.shuffle(L)
        for _ in range(3000):
            bad=[i for i in range(1,len(L)) if L[i]==L[i-1]]
            if not bad: return L
            i=random.choice(bad); j=random.randrange(len(L)); L[i],L[j]=L[j],L[i]
def gaps(counts,rep=200):
    g={}
    for _ in range(rep):
        L=order(counts); last={}
        for i,x in enumerate(L):
            if x in last: g.setdefault(counts[x],[]).append(i-last[x]-1)
            last[x]=i
    return {c:(round(sum(v)/len(v),1),round(100*sum(a==1 for a in v)/len(v))) for c,v in sorted(g.items())}
print('84 plays: two pieces 2 times, two 8, two 32. Others in between (mean; in how many of 100 returns only ONE other):',gaps(dict(a=2,b=2,c=8,d=8,e=32,f=32)))
print('by hand, others in between = N/n - 1:',{(84,2):41,(84,8):9.5,(84,32):round(84/32-1,1),(168,64):round(168/64-1,1)})
print('in an eight-line song a line sung n times:',{n:round(8/n,1) for n in (2,3,4,8)})
# 45/35/10/10 of 20 listeners with a hill, rising, falling, and a dip: does their average have a hill?
x=[0,2,8,32]; hill=[0,1,1.2,-.3]; up=[0,.4,.8,1.2]; down=[0,-.3,-.7,-1.2]; dip=[0,-.6,-.6,0]
m=[.45*a+.35*b+.10*c+.10*d for a,b,c,d in zip(hill,up,down,dip)]; print('average of made-up curves in those shares:',[round(v,2) for v in m])
