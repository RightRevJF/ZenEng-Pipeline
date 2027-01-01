import random,collections,itertools
def forms(n):
    def rec(p,k):
        if len(p)==n: yield tuple(p);return
        for c in range(k+1): yield from rec(p+[c],max(k,c+1))
    yield from rec([0],1)
nm=lambda s:''.join('ABCDEFGH'[x] for x in s)
S='^';E='$'
def ctx(s,i,m):                      # what was just sung, before place i (0..h), at most m lines; the start is known for the start
    c=s[max(0,i-m):i]; return ((S,)+c) if i<m else c
def lookback(s):
    h=len(s)
    for m in range(1,h+2):
        d={}
        if all(d.setdefault(ctx(s,i,m),(s+(E,))[i])==(s+(E,))[i] for i in range(h+1)): return m
def longest_twice(s):
    h=len(s);b=0
    for i in range(h):
        for j in range(i+1,h):
            r=0
            while j+r<h and s[i+r]==s[j+r]: r+=1
            b=max(b,r)
    return b
def endback(s):                      # 1 + the longest ending run that has come before
    h=len(s)
    for r in range(h-1,0,-1):
        if any(s[i:i+r]==s[h-r:] for i in range(h-r)): return r+1
    return 1
bad=0;tot=0
for h in range(1,9):
    for s in forms(h): tot+=1;bad+=lookback(s)!=1+longest_twice(s); bad+=h>len(set(s))**lookback(s)+lookback(s)-1
print('F1 plans',tot,'exceptions',bad)
P=list(forms(8));ok=[s for s in P if len(set(s))<=3 and lookback(s)<=2]
print('F2 eight lines',len(P),'at most three lines and look-back two:',len(ok),round(100*len(ok)/len(P),2),'in 100; e.g.',[nm(s) for s in ok[:12]])
T=collections.Counter((len(set(s)),lookback(s)) for s in P);print('   (different lines, look-back): plans',sorted(T.items()))
print('   longest song for k lines, look-back m:',{(k,m):k**m+m-1 for k in(1,2,3) for m in(1,2,3)})
print('four lines:',[(nm(s),len(set(s)),lookback(s),endback(s),'backwards',endback(tuple(reversed(s)))) for s in forms(4)])
R=random.Random(7)
def places(s,i,m):
    c=ctx(s,i,m);return [(s+(E,))[j] for j in range(len(s)+1) if ctx(s,j,m)==c]
def room(s,N,trials=4000,ms=(1,2,3)):
    full=mid=end=0;h=len(s);PL={(i,m):places(s,i,m) for i in range(h+1) for m in ms}
    for _ in range(trials):
        M=[R.choice(ms) for _ in range(N)];good=True
        for i in range(h):
            v=collections.Counter(R.choice(PL[i,m]) for m in M);v.pop(E,None)   # who stops makes no sound
            if not v: good=False;break
            top=max(v.values()); w=R.choice([x for x in v if v[x]==top])
            if w!=s[i]: good=False;break
        e=all(R.choice(PL[h,m])==E for m in M)
        mid+=good;end+=e;full+=good and e
    return round(mid/trials,2),round(end/trials,3)
print('F3/F4 (through the middle, ends as one): one singer | forty')
for s in forms(4): print('  ',nm(s),'look-back',lookback(s),'end',endback(s),room(s,1),room(s,40))
for t in('ABABAB','ABABB','ABABCB','ABAB','ABACAD','ABACADB'):
    s=tuple(ord(c)-65 for c in t);print('  ',t,'look-back',lookback(s),'end',endback(s),room(s,1),room(s,40))
for q in(.01,.05,.1): print('wrongly sure',q,'all of forty stop',round((1-q)**40,3))
