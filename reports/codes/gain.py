"""Checks the arithmetic of PAGE_01 on made-up plans only. No song is read. Codes window, 31 Dec 2026."""
import itertools, math
from fractions import Fraction
from math import comb
def rank(rows,p):
    rows=[r[:] for r in rows]; rk=0
    if not rows: return 0
    for c in range(len(rows[0])):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]
        inv=pow(rows[rk][c],-1,p); rows[rk]=[x*inv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%p:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
P=10007
def form(s):
    L=sorted(set(s)); return [[1 if L[i]==c else 0 for i in range(len(L))] for c in s]
def props(cols):
    # cols: list of n vectors (line = combination of k free lines)
    n=len(cols);k=len(cols[0])
    ok=[0]*(n+1); d=n
    for m in range(n+1):
        for keep in itertools.combinations(range(n),n-m):
            if rank([cols[i] for i in keep],P)==k: ok[m]+=1
            else: d=min(d,m)
    # carry: state dim at each join = rank(past)+rank(future)-k
    st=[rank(cols[:t],P)+rank(cols[t:],P)-k for t in range(1,n)]
    return n,k,d,ok,st
def whole(ok,n,a): return sum(ok[m]*a**m*(1-a)**(n-m) for m in range(n+1))
prop=[[1,0,0],[0,1,0],[0,0,1],[-1,1,1]]
two=[r+[0]*3 for r in prop]+[[0]*3+r for r in prop]
rs=lambda n,k:[[pow(j,i,P) for i in range(k)] for j in range(1,n+1)]
walk=[[1,0],[0,1],[-1,2],[-2,3]]
songs={'loop4 AAAA':form('AAAA'),'round4 ABAB':form('ABAB'),'noise4 ABCD':form('ABCD'),'AABA':form('AABA'),'ABAC':form('ABAC'),'AABB':form('AABB'),'proportion':prop,'even walk':walk,
'loop8':form('AAAAAAAA'),'ABCABCAB':form('ABCABCAB'),'ABCDABCD':form('ABCDABCD'),'AABBCCDD':form('AABBCCDD'),'noise8':form('ABCDEFGH'),'AABAAABA':form('AABAAABA'),'ABACABAC':form('ABACABAC'),'two proportions':two,'7+1':rs(8,7),'6+2':rs(8,6),'5+3':rs(8,5),'4+4':rs(8,4)}
print(f"{'song':18s} n k d  kd/n  fatal@d carry  | k*P(whole) at a=.05 .1 .2 .3 .4 | P(whole) .1 .3")
for nme,c in songs.items():
    n,k,d,ok,st=props(c)
    print(f"{nme:18s} {n} {k} {d} {k*d/n:5.2f}  {comb(n,d)-ok[d]:3d}  {max(st)} {st} |",*[f"{k*whole(ok,n,a):5.2f}" for a in(.05,.1,.2,.3,.4)],'|',*[f"{whole(ok,n,a):.3f}" for a in(.1,.3)])
# reversal
for nme,c in songs.items():
    a=props(c);b=props(c[::-1]); assert a[:4]==b[:4] and a[4]==b[4][::-1]
print('reversal: k,d,every P alike; carry profile mirrored')
# all partitions of 8 lines: k*d<=n
def parts(n,m=None):
    m=m or n
    if n==0: yield []
    for i in range(min(n,m),0,-1):
        for r in parts(n-i,i): yield [i]+r
print('max kd over exact returns n=8',max(len(p)*min(p) for p in parts(8)), 'n=16',max(len(p)*min(p) for p in parts(16)))
for n in (4,8,12,16):
    for a in (.05,.1,.2,.3,.4):
        best=max(parts(n),key=lambda p:len(p)*math.prod(1-a**r for r in p)); print(n,a,best,round(len(best)*math.prod(1-a**r for r in best),2),end=' ; ')
    print()
# crossover proportion vs repeats
def f(n,a):
    q=n//4; k=3*q; Pp=((1-a)**4+4*a*(1-a)**3)**q
    b=max(len(p)*math.prod(1-a**r for r in p) for p in parts(n)); return k*Pp,b
for n in (4,8,12,16):
    lo=None
    for i in range(1,700):
        a=i/1000; x,y=f(n,a)
        if x>y: hi=a
        elif lo is None and i>5: lo=a
    s=[i/1000 for i in range(1,700) if f(n,i/1000)[0]>f(n,i/1000)[1]]
    print(n,'proportions beat every exact-return song for a in',s[0],s[-1])
# best kd given room c for n=8,16 : LV bound and Singleton
for n in (8,16):
    for c in range(1,n//2+1):
        best=max((k*d,k,d) for k in range(1,n+1) for d in range(1,n-k+2) if d==1 or k<=(math.ceil(n/(d-1))-1)*c)
        print(n,'room',c,'ceil kd',best, 'gain',round(best[0]/n,2),'MDS n-k=c gives',(n-c)*(c+1)/n)
