import math, random
# page 2, 6(c): value of a wait of n places, steady loss d, c a place while held, r at arrival if held
def V(n,c,r,d): return sum(c*(1-d)**t for t in range(1,n+1))+r*(1-d)**n
random.seed(3); inner=0
for _ in range(20000):
    c,r,d=random.random(),random.random()*5,random.random()*.5
    v=[V(n,c,r,d) for n in range(0,60)]; b=max(range(60),key=lambda i:v[i])
    if 0<b<59: inner+=1
print('steady loss: best wait strictly between none and the longest tried, in',inner,'of 20000')
# a loss that rises with the wait (he holds it whole, then it slips): interior best appears
def V2(n,c,r,R): held=lambda t:1.0 if t<=R else 0.3**(t-R); return sum(c*held(t) for t in range(1,n+1))+r*held(n)
print('loss that starts after R places, R=5: best wait',max(range(40),key=lambda n:V2(n,.2,1,5)))
# page 4, 6(c): three hearings, gaps a<b; long first vs short first, g convex (1/(1+x)) and g = 1/(1+x^2)
def moved(pos,lam,g):
    tot=0
    for i,p in enumerate(pos):
        x=sum(lam**(p-q) for q in pos[:i]); tot+=g(x)
    return tot
bad=0; turn=0; N=0
for _ in range(20000):
    lam=random.random(); a=random.randint(1,8); b=random.randint(a+1,12)
    lf=moved([0,b,a+b],lam,lambda x:1/(1+x)); sf=moved([0,a,a+b],lam,lambda x:1/(1+x)); N+=1
    if lf<sf-1e-12: bad+=1
    if moved([0,b,a+b],lam,lambda x:1/(1+x*x))<moved([0,a,a+b],lam,lambda x:1/(1+x*x))-1e-12: turn+=1
print('g = 1/(1+x): long gap first worth less in',bad,'of',N,'; with 1/(1+x^2) it turns in',turn)
# linear g: loss is the same both ways on random songs
def song_moved(s,lam,beta):
    tot=0
    for i,ch in enumerate(s):
        x=sum(lam**(i-j) for j in range(i) if s[j]==ch); tot+=1-beta*x
    return tot
worst=max(abs(song_moved(s,.6,.1)-song_moved(s[::-1],.6,.1)) for s in (''.join(random.choice('ABC') for _ in range(9)) for _ in range(3000)))
print('straight-line g, largest gap between a song and its reverse: %.1e'%worst)
