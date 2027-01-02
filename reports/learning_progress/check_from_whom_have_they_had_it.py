# From whom have they had it?  A leader stops when a share h have the written note. Made-up rooms only. Learning progress, 2 Jan 2027.
import random, math
r=random.Random(2)
def run(h,p,f,c,by,N):
    n=round(h*N); have=[1]*n+[0]*(N-n)                 # 1 the written note, 2 the likeliest other, 3 any other, 0 none for good
    first=None
    for t in range(4000):
        v=[]
        for x in have:
            if x: v.append(x)
            else:
                u=r.random(); v.append(1 if u<p else 2 if u<p+f else 3)
        k=[v.count(i) for i in (1,2,3)]
        if first is None: first=k[0]>max(k[1],0)
        if 0 not in have: break
        most=1+k.index(max(k))
        have=[x if x or r.random()>c else (most if by=='most' else v[r.randrange(N)]) for x in have]
    return first,have.count(1)/N,have.count(2)/N
bad=tot=0
for _ in range(400):
    p=r.uniform(0,.5);f=r.uniform(.4,1)*(1-p);h=r.random();m=(1-h)*(1+f-p)
    if abs(m-1)<.12 or 1-p-f>f: continue
    _,a,b=run(h,p,f,r.choice([.1,.4,.9]),'most',300); tot+=1; bad+=(a>b)!=(m<1)
print('H1 rooms',tot,'where it was not settled when the leader stopped:',bad)
out=0;tot=0;worst=0
for h in (.05,.1,.2,.35,.5,.8):
    for p,f in ((.05,.9),(.2,.6),(.4,.5)):
        for c in (.05,.3,1.):
            R=[run(h,p,f,c,'one',200)[1] for _ in range(60)]; m=sum(R)/60
            lo,hi=p+h*(2-h)*(1-p),p+h*math.exp(1-h)*(1-p); d=max(lo-m,m-hi,0); worst=max(worst,d); tot+=1; out+=d>.03
print('H2/H4 mixes',tot,'more than three in a hundred outside the two bounds:',out,'worst',round(worst,3))
for h in (.1,.2,.3,.5): print('   he leaves',h,'-> as if he had left at most',round(h*math.exp(1-h),2))
# H3: more led comings -> larger h -> right share at the end never smaller (exact recursion, both hearers)
def end(h,p,f,c):
    v=h+(1-h)*p;u=1-h
    for _ in range(3000): v+=c*u*(v-p);u*=1-c
    return v
b=0
for _ in range(3000):
    p=r.random();f=(1-p)*r.random();c=r.uniform(.01,1);h1,h2=sorted((r.random(),r.random()))
    b+=end(h2,p,f,c)<end(h1,p,f,c)-1e-9 or ((1-h1)*(1+f-p)<1 and not (1-h2)*(1+f-p)<1)
print('H3 cases 3000, more led comings and yet fewer with it at the end:',b)
