import numpy as np
rng=np.random.default_rng(3)
def ldpc(n,dv=3,dc=6):
    m=n*dv//dc
    while True:
        sock=np.repeat(np.arange(n),dv); rng.shuffle(sock)
        chk=sock.reshape(m,dc)
        if all(len(set(r))==dc for r in chk): return [list(r) for r in chk]
def peel(chk,kept):
    k=kept.copy(); ch=True
    while ch:
        ch=False
        for r in chk:
            u=[i for i in r if not k[i]]
            if len(u)==1: k[u[0]]=True; ch=True
    return k.all()
def lean3(n):
    k=n//2; nb=[rng.choice(k,3,replace=False) for _ in range(k)]
    kept=rng.random(n)>0.3
    chk=[list(nb[j])+[k+j] for j in range(k)]
    return peel(chk,kept)
for n in (12,24,48,96,192):
    N=1000 if n<96 else 400
    r=[]
    for _ in range(N):
        c=ldpc(n); r.append(peel(c,rng.random(n)>0.3))
    print(n,'every note in 3 ties of 6 (peel)',round(np.mean(r),3),'lean3 peel',round(np.mean([lean3(n) for _ in range(N)]),3))
