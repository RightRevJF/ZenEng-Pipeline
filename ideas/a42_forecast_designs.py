import numpy as np
rng=np.random.default_rng(11); p=101
def rank(M):
    M=M.copy()%p; r=0; R,C=M.shape
    for c in range(C):
        nz=np.nonzero(M[r:,c])[0]
        if len(nz)==0: continue
        piv=r+nz[0]
        M[[r,piv]]=M[[piv,r]]; M[r]=(M[r]*pow(int(M[r,c]),p-2,p))%p
        f=M[:,c].copy(); f[r]=0
        M=(M-np.outer(f,M[r]))%p
        r+=1
        if r==R: break
    return r
def whole(H,kept):  # H parity checks (m x L); recover iff erased columns independent in H
    er=np.where(~kept)[0]
    return len(er)==0 or rank(H[:,er])==len(er)
def H_repeat(L):
    H=np.zeros((L//2,L),int)
    for j in range(L//2): H[j,2*j]=1; H[j,2*j+1]=p-1
    return H
def H_local(L):   # F T F T ...; tied line 2j+1 = combo of lines 2j and 2j+2 (wrap)
    H=np.zeros((L//2,L),int)
    for j in range(L//2):
        H[j,2*j+1]=1; H[j,2*j]=rng.integers(1,p); H[j,(2*j+2)%L]=rng.integers(1,p)
    return H
def H_reg(L,dv,dc,far):
    m=L*dv//dc
    while True:
        H=np.zeros((m,L),int)
        if far=='mixed':  # check j: lines 2j,2j+1 (neighbours) + two far lines; each line once near, once far
            perm=rng.permutation(L).reshape(m,2)
            if all(abs(int(x)-2*j)>2 and abs(int(x)-2*j-1)>2 for j in range(m) for x in perm[j]) or L<=8:
                for j in range(m):
                    for c in (2*j,2*j+1,*perm[j]): H[j,c]=(H[j,c]+rng.integers(1,p))%p
                return H
        else:
            s=np.repeat(np.arange(L),dv); rng.shuffle(s); ch=s.reshape(m,dc)
            if all(len(set(r))==dc for r in ch):
                for j,r in enumerate(ch): H[j,r]=rng.integers(1,p,dc)
                return H
a=0.3
print("lines missed 0.3; half of song free in every design; chance the whole song comes back")
for L in (8,16,32,64):
    N=400
    res={}
    for name,f in [('every line twice',H_repeat),('each 2nd line from neighbours',H_local),
                   ('each line in 3 ties, random reach',lambda L:H_reg(L,3,6,'rand')),
                   ('each tie: 2 neighbours + 2 far',lambda L:H_reg(L,2,4,'mixed'))]:
        res[name]=np.mean([whole(f(L),rng.random(L)>a) for _ in range(N)])
    print(L,{k:round(v,2) for k,v in res.items()})
