# How often does "what a room can hold" bite?  Made-up customs, made-up lines. Learning progress, 2 Jan 2027.
import random, math
r=random.Random(8); K=8; L=8
def custom():
    s=r.uniform(.25,1.2); home=r.uniform(0,1.5); rep=r.uniform(-.7,.7); T=[]
    for i in range(K):
        w=[math.exp(-s*abs(i-j)+(home if j in(0,7) else 0)+(rep if i==j else 0)+r.gauss(0,.35)) for j in range(K)]
        t=sum(w);T.append([x/t for x in w])
    return T
def line(T):
    x=[r.randrange(K)]
    while len(x)<L: x.append(r.choices(range(K),T[x[-1]])[0])
    return x
def plain(T,a,b): return T[a][b]==max(T[a])
N=P=last=notes=pn=0;ordered=pairs=0;best=0
for _ in range(400):
    T=custom(); best+=sum(max(t) for t in T)/K
    for _ in range(100):
        x=line(T);q=[plain(T,a,b) for a,b in zip(x,x[1:])]
        N+=1;P+=all(q);last+=q[-1];notes+=len(q);pn+=sum(q)
    for _ in range(50):
        m=r.choice((2,3));S=[not all(plain(T,a,b) for a,b in zip(x,x[1:])) for x in (line(T) for _ in range(m))]
        n=r.randint(4,8)
        def plan():
            c=[1]*m
            for _ in range(n-m): c[r.randrange(m)]+=1
            return c
        a,b=plan(),plan()
        if a==b: continue
        pairs+=1
        ge=all(i>=j for i,j,s in zip(a,b,S) if s);le=all(i<=j for i,j,s in zip(a,b,S) if s)
        ordered+=ge!=le
print('the likeliest next note has on the average a chance of',round(best/400,2))
print('notes that are the likeliest:',round(pn/notes,2),'| lines plain all through:',round(P/N,4),'| last note is the likeliest:',round(last/N,2))
print('pairs of plans of one length that the order settles:',ordered,'of',pairs)
