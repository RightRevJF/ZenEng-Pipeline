import itertools, random, math
# (4) arch law
def score(order,lam,a,b):
    y=0; ys=[]
    for v in order: y=v+lam*y; ys.append(y)
    return sum(ys)/len(ys)+a*max(ys)+b*ys[-1]
def is_arch(o):
    p=o.index(max(o)); up=o[:p+1]; dn=o[p:]
    return all(u<=v for u,v in zip(up,up[1:])) and all(u>=v for u,v in zip(dn,dn[1:])) and (min(up)>=max(o[p+1:]) if o[p+1:] else True)
random.seed(4); bad=0; N=0
for _ in range(1500):
    n=random.randint(3,7); s=[round(random.random()*5,3) for _ in range(n)]
    lam=random.random(); a=random.random()*2; b=random.random()*2
    best=max(itertools.permutations(s),key=lambda o:score(o,lam,a,b)); N+=1
    bestv=score(best,lam,a,b)
    # some best order must be an arch
    if not any(is_arch(list(o)) and abs(score(o,lam,a,b)-bestv)<1e-9 for o in itertools.permutations(s)): bad+=1
print('arch law:',N,'cases; no arch among the best in',bad)
# (5b) each line three times; second singing worth u(gap) falling, third worth v(gap since second) rising, levelling off
def forms3(k):
    seen=set()
    for p in set(itertools.permutations([c for c in range(k) for _ in range(3)])):
        m={};c=[]
        for x in p:
            if x not in m: m[x]=len(m)
            c.append(m[x])
        seen.add(tuple(c))
    return seen
def worth(s,u,v):
    pos={}; 
    for i,x in enumerate(s): pos.setdefault(x,[]).append(i)
    return sum(u(p[1]-p[0])+v(p[2]-p[1]) for p in pos.values())
for k in (2,3):
    F=forms3(k)
    for (un,u),(vn,v) in itertools.product([('1/g',lambda g:1/g),('0.1/g',lambda g:.1/g),('0',lambda g:0)],[('1-.5^g',lambda g:1-.5**g),('log',lambda g:math.log(1+g)),('sqrt',math.sqrt)]):
        vals=sorted(((worth(s,u,v),s) for s in F),reverse=True)
        top=[s for w,s in vals if abs(w-vals[0][0])<1e-12]
        print(k,'lines',un,vn,': winners',[''.join('ABC'[x] for x in s) for s in top])
