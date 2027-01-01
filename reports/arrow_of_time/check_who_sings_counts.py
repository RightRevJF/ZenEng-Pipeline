"""Counts for CHECK_who_sings_and_what_is_leaned_on. Made-up lines only; no song opened."""
import math,random,itertools
def mean(theta,n=6):
    q=2**-theta; m=0
    for k in range(1,n): 
        w=[q**i for i in range(k+1)]; m+=sum(i*x for i,x in enumerate(w))/sum(w)
    return m
print('K1 dear pairs: all sing, once %.1f; one of 20, once %.1f; one of 20, three times %.1f; all, three times %.1f; one sings then all twice %.1f; solo h=6 %.1f'%tuple(mean(t) for t in (1,1/20,3/20,3,(1+2*20)/20,6/20)))
for M in (1,5,20,100,1000): print('   solo, hearers',M,'once %.2f three times %.2f'%(mean(1/M),mean(3/M)))
print('K2',[(n,round(mean(n/20),2),round(mean(n/19),2)) for n in (1,10,20)])
a=.5
for n in (1,10,100,1000):
    nm=6*n; f=math.log(nm)/math.log(1/a); med=next(j/100 for j in range(1,4000) if (1-a**(j/100))**nm>=.5); sure=next(j/100 for j in range(1,4000) if (1-a**(j/100))**nm>=.9)
    ex=sum(1-(1-a**j)**nm for j in range(0,80)); print('K3 n',n,'formula %.1f even chance %.1f nine in ten %.1f mean wait %.1f'%(f,med,sure,ex))
# K4: world of habits. A song has one of G habits; a line is plain (any song, chance p) or from the habit's own stock of s lines
random.seed(4); G=64; s=8; top=0; T=4000; bigger=0; z=0
plain=[('p',i) for i in range(4)]
def draw(g): return random.choice(plain) if random.random()<.5 else ('h',g,random.randrange(s))
def like(l,g): return .5/4 if l[0]=='p' else (.5/s if l[1]==g else 0)
for _ in range(T):
    g=random.randrange(G); L=list({draw(g) for _ in range(6)})
    if len(L)<3: continue
    r=[]
    for x in L:
        post=[math.prod(like(y,k) for y in L if y!=x) for k in range(G)]; t=sum(post)
        px=sum(like(x,k) for k in range(G))/G; pxr=sum(p*like(x,k) for k,p in enumerate(post))/t
        r.append((math.log2(pxr/px),-math.log2(px),x[0]))
    z+=1; m=max(r); top+=m[2]=='h'; bigger+=m[1]>sum(q[1] for q in r)/len(r)
print('K4 songs',z,'most leaned on is a line of the song\'s own habit',top,'; dearer by custom than the song\'s mean',bigger,'; a plain line\'s leaning',max(abs(q[0]) for q in r if q[2]=='p') if any(q[2]=='p' for q in r) else None)
# deep reading 2(a): greedy
bad=0
for _ in range(3000):
    k=random.randint(1,7); need=[random.randint(1,6) for _ in range(k)]; N=random.randint(1,20)
    b=max(len(c) for r in range(k+1) for c in itertools.combinations(range(k),r) if sum(need[i] for i in c)<=N)
    t=0;m=0
    for x in sorted(need):
        if t+x<=N: t+=x;m+=1
    bad+=m!=b
print('DR 2(a) exceptions',bad)



m=lambda t:mean(t/math.log(2))
print('Q natural unit: all once %.1f, one of 20 once %.1f, one of 20 three times %.1f, all three times %.1f, one sings it then all sing it twice %.1f'%(m(1),m(1/20),m(3/20),m(3),m(41/20)))
print('Q solo once/three times by hearers',[(M,round(m(1/M),1),round(m(3/M),1)) for M in (1,2,5,20,200)])
