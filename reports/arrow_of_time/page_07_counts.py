"""Counts for PAGE_07. Made-up letters and numbers only; no song opened. Forecasts are on the page, with the one that failed."""
import math
N=4000; EM=16.0
Es=[EM*(i+.5)/N for i in range(N)]
def run(h,w,r,after=()):
    # u = settled share toward home's asking; away asks for something unrelated (home share decays, away share grows)
    H=[1-math.exp(-h*math.exp(-E)) for E in Es]
    K=[a*math.exp(-w*math.exp(-E/r)) for a,E in zip(H,Es)]
    d=EM/N
    left=sum(H)*d; kept=sum(K)*d
    ans=lambda U:sum((1-u)*math.exp(-E)*1 for u,E in zip(U,Es))*d  # answer = settling now going on
    rows=[]
    for t in after:
        U=[1-(1-k)*math.exp(-t*math.exp(-E)) for k,E in zip(K,Es)]; rows.append(ans(U))
    return left,kept,ans(H),ans(K),rows
g=0.5772
for r in (.5,1,2):
    for h in (16,256,4096):
        row=[]
        for x in (.25,.5,.75,1.0,1.25):
            w=h**(x/r); l,k,_,_,_=run(h,w,r); row.append((x,round(k/l,2)))
        print('kept/home  r',r,'h',h,'at log(w^r)/log h =',row)
print('P3 answer: when left, on return, after 1,2,4.. of home; h=256')
for r,w in ((.5,256),(1,16),(1,256),(2,16)):
    l,k,a0,a1,rows=run(256,w,r,(1,4,16,64,256)); print(' r',r,'w',w,'left %.4f back %.4f'%(a0,a1),[round(z,4) for z in rows],'w^r',w**r)
print('P4',[(a,b,[round(run(a,b,r)[1],2) for r in (.5,1,2)]) for a,b in ((64,8),(4,8))])

# ---- who wins if a homecoming is climbed
import math
def forms(n):
    def rec(s,k):
        if len(s)==n: yield s; return
        for i in range(k+1): yield from rec(s+chr(65+i),max(k,i+1))
    yield from rec('',0)
L=lambda x:math.log2(1+x)
def worth(f,r,kind):
    age={};last={};t=0
    for i,c in enumerate(f):
        if c in last and i-last[c]>1:
            w=(i-last[c]-1)**r; fresh=L(w); kept=L(age[c])-L(w)
            if kept>1e-12: t+=min(fresh,kept) if kind=='min' else fresh
            else: age[c]=0
        age[c]=age.get(c,0)+1; last[c]=i
    return t
F=list(forms(8)); print(len(F))
for kind in ('min','fresh'):
    for r in (.5,1,2):
        v={f:worth(f,r,kind) for f in F}; m=max(v.values()); w=[f for f in F if v[f]>m-1e-9]
        print(kind,'r',r,round(m,2),len(w),w[:6],'backwards',round(worth(w[0][::-1],r,kind),2),{s:round(v[s],2) for s in ('AAAAAAAA','ABCDABCD','ABABABAB','ABCDEFGH','AABAAABA','AABACCBA')if s in v})
