import random, itertools
def forms(n):
    def rec(p,k):
        if len(p)==n: yield p; return
        for x in range(k+1): yield from rec(p+(x,),max(k,x+1))
    yield from rec((0,),1)
def lean(p):       # for each speed of learning t: forwards less backwards, whole song
    d={}
    for i,x in enumerate(p): d.setdefault(x,[]).append(i)
    w=[[b-a for a,b in zip(v,v[1:])] for v in d.values()]; out=[]
    for t in range(1,len(p)):
        out.append(sum(g*((j+1<=t)-((len(v)+1-(j+1))<=t)) for v in w for j,g in enumerate(v)))
    return out
for n in range(4,11):
    F=N=D=0
    for p in forms(n):
        l=lean(p); F+=1; N+=max(l)>0; D+=max(l)>0 and min(l)>=0
    print(f'{n} lines: plans {F}, noticed by 6: {N} ({100*N/F:.0f} in 100); of these heavier than backwards for EVERY hearer: {D} ({100*D/F:.0f} in 100)')
V,V2,C,B='abcd','abcd','pqrs','wxyz'
for name,s in {'V C V C':V+C+V+C,'V C V C C':V+C+V+C+C,'V C V C B C':V+C+V+C+B+C,'V C V C B C C':V+C+V+C+B+C+C,'V V C V C':V+V+C+V+C,'AABA twice':'aabaaaba','AABA, CCDC, twice':'aabaccdc'*2,'C V C V C':C+V+C+V+C}.items():
    print('  ',name,'| noticed:',max(lean(tuple(s)))>0)
rng=random.Random(5); up=[0,2,4,5,7,9,11,12]
def line(n=None):
    n=n or rng.choice([6,7,8]); k=rng.randrange(8); L=[up[k]]
    while len(L)<n: k=max(0,min(7,k+rng.choice([-2,-1,-1,0,1,1,2]))); L.append(up[k])
    return L
def near(S): return [(i,j,[t for t in range(len(a)) if a[t]!=b[t]]) for (i,a),(j,b) in itertools.combinations(enumerate(S),2) if len(a)==len(b) and sum(u!=v for u,v in zip(a,b))==1]
T=20000
for K in (2,4,8): print(f'{K} different lines at random: a near copy among them in {100*sum(bool(near([line() for _ in range(K)])) for _ in range(T))/T:.2f} songs in 100; all lines of one length: {100*sum(bool(near([line(7) for _ in range(K)])) for _ in range(T))/T:.2f}')
ok=0
for _ in range(T):
    ch=[line() for _ in range(4)]; re=[list(x) for x in ch]
    for x in re[1:]: t=rng.randrange(len(x)); x[t]+=rng.choice([1,2,3,4])
    q=[(i,j) for i,j,_ in near(ch+re) if j==i+4]; ok+=q==[(1,5),(2,6),(3,7)]
print('chorus of four returns with one note lifted in each later line: exactly those three found',100*ok/T,'in 100')
