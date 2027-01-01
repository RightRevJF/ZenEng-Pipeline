import random, collections, numpy as np
rng=np.random.default_rng(3)
for N in (40,400):
    for p in (.1,.25,.4):
        s=(.5-p)/(1-p); o=[]
        for d in (-.1,0,.1):
            k=int(round(max(0,s+d)*N)); r=k+rng.binomial(N-k,p,200000); o.append(round(100*((r>N/2)+.5*(r==N/2)).mean()))
        print(f'G1 N {N}, p {p}: must know {100*s:.0f} in 100; a tenth under, at it, a tenth over: {o}')
R=random.Random(4); E='$'
def ctx(s,i,m): c=s[max(0,i-m):i]; return (('^',)+c) if i<m else c
def room(s,count,N=40,trials=1500):
    T=s+(E,); h=len(s); PL={(i,m):[T[j] for j in range(h+1) if ctx(s,j,m)==ctx(s,i,m)] for i in range(h+1) for m in (1,2,3)}; ok=0
    for _ in range(trials):
        M=[0 if x<round(count*N) else R.choice((1,2,3)) for x in range(N)]; g=True; pick=lambda i,m:T[i] if m==0 else R.choice(PL[i,m])
        for i in range(h):
            v=collections.Counter(pick(i,m) for m in M); v.pop(E,None)
            if not v: g=False; break
            t=max(v.values())
            if R.choice([x for x in v if v[x]==t])!=s[i]: g=False; break
        ok+= g and all(pick(h,m)==E for m in M)
    return round(ok/trials,3)
mark=lambda s:s[:-1]+((s[-1],'x'),)
for nm,s in (('loop of 8',(0,)*8),('round A B, 8 lines',(0,1)*4),('A A B A twice',(0,0,1,0)*2),('verse, refrain x3, in lines A B C R',(0,1,2,3)*3)):
    print('G2/G3',nm,'| marked, share that count 0, .1, .2, 1/3, .6:',[room(mark(s),c) for c in (0,.1,.2,1/3,.6)],'| unmarked, .6 and .95:',[room(s,c) for c in (.6,.95)])
