import random, itertools
def load(line,before,across=False,selfref=False):
    known=set(); srcs=[''.join(before)] if across else list(before)
    for l in srcs:
        for i in range(len(l)):
            for j in range(i+1,len(l)+1): known.add(l[i:j])
    n=len(line); f=[0]+[99]*n
    for j in range(1,n+1):
        for i in range(j):
            ok=j-i==1 or line[i:j] in known or (selfref and line[i:j] in line[:i])
            if ok: f[j]=min(f[j],f[i]+1)
    return f[n]
def loads(song,**k): return [load(song[t],song[:t],**k) for t in range(len(song))]
random.seed(2); bad={False:0,True:0}; N=0
alpha='abcdefghijklmnopqrstuvwxyz'
for _ in range(2000):
    w=random.randint(3,12); k=random.randint(2,min(4,w))
    notes=random.sample(alpha,w); cuts=sorted(random.sample(range(1,w),k-1)); parts=[''.join(notes[a:b]) for a,b in zip([0]+cuts,cuts+[w])]
    whole=''.join(notes); N+=1
    for across in (False,True):
        a=loads(parts+[whole],across=across); b=loads([whole]+parts,across=across)
        if sum(a)!=sum(b): bad[across]+=1
print('law (i), a whole cut into parts sharing nothing:',N,'cases; totals differ when stretches stop at joins:',bad[False],'; when a stretch may run over a join:',bad[True])
# (ii): longest line reachable, room R, n lines, with and without a line copying from itself
def longest(R,n,selfref):
    # greedy best: each line = R copies of the longest stretch available
    lines=['a']*0; L=[]; cur=1
    for t in range(n):
        if t==0: l=R
        else:
            m=max(L)
            if selfref:
                tot=0; seg=m
                for _ in range(R): tot+=seg; seg=max(m,tot)
                l=tot
            else: l=R*m
        L.append(l)
    return L
for R in (2,3): print('room',R,'longest line by line, pieces from earlier lines only:',longest(R,4,False),' a line may copy from itself:',longest(R,4,True))
