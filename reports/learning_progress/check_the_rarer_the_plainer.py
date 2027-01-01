import random,collections,itertools
import numpy as np
g=np.random.default_rng(21)
def sing(way,c,a=.7,h=4,s=.6,N=40,J=10,trials=4000):
    """way X: closes are O,O,O,H; way Y: H,H,H,O. returns for each singing: share of rooms whose whole song goes right; and wrong notes per singer, added up"""
    ok=np.zeros(J);wrong=np.zeros(J)
    for _ in range(trials):
        knows=g.random(N)<s                                   # who knows which return is the last (for good)
        old=g.random((N,))<1-a**(h-1); new=g.random(N)<1-a    # after the one led singing
        for j in range(J):
            good=True
            for i in range(h):
                last=i==h-1
                wantlast=np.where(knows,last,g.random(N)<1/h)
                has=np.where(wantlast,new,old)
                note=np.where(wantlast,'H' if way=='X' else 'O','O' if way=='X' else 'H')
                guess=np.where(g.random(N)<c,'H','O')         # the other note when he does not guess home
                sung=np.where(has,note,guess)
                right=('H' if way=='X' else 'O') if last else ('O' if way=='X' else 'H')
                k=(sung==right).sum(); wrong[j]+=N-k
                if k*2<N or (k*2==N and g.random()<.5): good=False
                if last:new|=g.random(N)<1-a
                else:old|=g.random(N)<1-a
            ok[j]+=good
    return np.round(ok/trials,2),round(float(wrong.sum()/trials/N),2)
for c in(.7,.8,.55,.2):
    for w in'XY':print('c',c,w,*sing(w,c))
print('two returns',[(w,sing(w,.7,h=2)[0][:6].tolist()) for w in'XY']);print('eight returns',[(w,sing(w,.7,h=8)[0][:8].tolist()) for w in'XY'])
# F4 my own build of codes' table
R=random.Random(9);E='$'
def ctx(s,i,m):
    c=s[max(0,i-m):i];return(('^',)+c) if i<m else c
def room(s,cnt,N=40,trials=1500):
    T=s+(E,);h=len(s);P={(i,m):[T[j] for j in range(h+1) if ctx(s,j,m)==ctx(s,i,m)] for i in range(h+1) for m in(1,2,3)};ok=0;K=round(cnt*N)
    for _ in range(trials):
        M=[R.choice((1,2,3)) for _ in range(N-K)];good=True
        for i in range(h):
            v=collections.Counter(R.choice(P[i,m]) for m in M);v[s[i]]+=K;v.pop(E,None);t=max(v.values()) if v else 0
            if not t or R.choice([x for x in v if v[x]==t])!=s[i]:good=False;break
        ok+=good and all(R.choice(P[h,m])==E for m in M)
    return round(100*ok/trials)
for nm,s in(('loop8',(0,)*8),('AB8',(0,1)*4),('ABCRx3',(0,1,2,3)*3),('AABAx2',(0,0,1,0)*2)):
    m=s[:-1]+(99,);print('F4',nm,'marked',[room(m,c) for c in(0,.1,.2,1/3,.6)],'unmarked .95',room(s,.95))
# F5
def forms(n):
    def rec(p,k):
        if len(p)==n: yield tuple(p);return
        for c in range(k+1): yield from rec(p+[c],max(k,c+1))
    yield from rec([0],1)
def stop(r,i):
    b=[j for j in range(i) if r[j]==r[i]];return i-b[-1] if b else 0
nm=lambda s:''.join('abcd'[x] for x in s)
debt=lambda r:[i for i in range(3) if stop(r,i)==stop(r,3)]
F=list(forms(4));print('F5 closing rhymes',[nm(r) for r in F if not debt(r)],'pairs closed',sum(all(t[i]!=t[3] for i in debt(r)) for r in F for t in F),'of',len(F)**2)
pr=collections.Counter()
for d in itertools.product((1,0),repeat=3):            # 818: line i sings line i-2 (line 1 if i=1) with chance .8, else new
    t=[0];k=1
    for i in(1,2,3):
        if d[i-1]:t.append(t[max(0,i-2)])
        else:t.append(k);k+=1
    pr[tuple(t)]+=np.prod([.8 if x else .2 for x in d])
print('couplets closed',round(sum(p for t,p in pr.items() if t[1]!=t[3]),2),'abcb',round(sum(p for t,p in pr.items() if all(t[i]!=t[3] for i in debt((0,1,2,1)))),2))
