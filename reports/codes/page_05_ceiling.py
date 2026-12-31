"""Page 5: k*b <= R(n-R), R = most carried at a join (R <= n/2). Copies: every form up to nine lines. Linear ties: random plans. Others: random plans."""
import itertools, math, random, sys, collections
sys.argv=['x']
exec(open('reports/codes/page_05_lapse.py').read().split("n=8; F=list")[0])
for n in range(2,10):
    bad=0; tops=collections.defaultdict(list); N=0
    for f in forms(n):
        c=carry(f); R=max(c); k=max(f)+1; b=b_of(f); N+=1
        if k*b>sum(min(R,t,n-t) for t in range(1,n)): bad+=1
        for r in range(max(R,1),n//2+1):
            if k*b==r*(n-r): tops[r].append(f)
    shape={r:sum(f[:r]==f[-r:] and len(set(f[:r]))==r and set(f)<=set(f[:r]) for f in v) for r,v in tops.items()}
    print(n,'lines',N,'forms, over the ceiling',bad,'| room: forms at the top, of them opening = closing:',{r:(len(v),shape[r],r**(n-2*r)) for r,v in tops.items()})
P=5
def rank(rows,p=P):
    rows=[list(r) for r in rows]; rk=0
    if not rows: return 0
    for c in range(len(rows[0])):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]; inv=pow(rows[rk][c],-1,p); rows[rk]=[x*inv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%p:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
random.seed(8); N=bad=over_copies=0
for _ in range(20000):
    n=random.randint(4,10); k=random.randint(1,n-1); w=random.choice((.3,.5,.8))
    C=[[random.randrange(P) if random.random()<w else 0 for _ in range(k)] for _ in range(n)]
    if rank(C)<k: continue
    b=0
    for L in range(1,n):
        if all(rank(C[:i]+C[i+L:])==k for i in range(n-L+1)): b=L
        else: break
    if not b: continue
    s=[rank(C[:t])+rank(C[t:])-k for t in range(1,n)]; R=max(s); N+=1
    bad+= k*b>sum(s) or k*b>sum(min(R,t,n-t) for t in range(1,n))
print('linear ties:',N,'plans that survive some lapse; over the ceiling',bad)
# ties of every kind
random.seed(9); N=bad=0
for _ in range(6000):
    q=random.choice((2,3)); m=random.randint(3,7); allw=list(itertools.product(range(q),repeat=m)); want=random.randint(1,4); code=[]
    for w in random.sample(allw,min(len(allw),300)):
        if all((lambda D:D[-1]-D[0]+1>want)([i for i in range(m) if w[i]!=y[i]]) for y in code): code.append(w)
    if len(code)<2: continue
    b=min((lambda D:D[-1]-D[0])([i for i in range(m) if u[i]!=v[i]]) for u,v in itertools.combinations(code,2))
    if b<1: continue
    st=[]
    for t in range(1,m):
        fut={}
        for w in code: fut.setdefault(w[:t],set()).add(w[t:])
        st.append(math.log(len({frozenset(v) for v in fut.values()}),q))
    N+=1; bad+= math.log(len(code),q)*b>sum(st)+1e-9
print('ties of every kind:',N,'plans; k*b over the sum of what is carried:',bad)
