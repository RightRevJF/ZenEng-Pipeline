import itertools, random, collections
def forms(n):
    def rec(p,k):
        if len(p)==n: yield tuple(p); return
        for c in range(k+1): yield from rec(p+[c],max(k,c+1))
    yield from rec([0],1)
F=list(forms(4)); nm=lambda s:''.join('ABCD'[x] for x in s)
def back(r): return [next((i-j for j in range(i-1,-1,-1) if r[j]==r[i]),0) for i in range(len(r))]
def stops(r,beats): return list(zip(beats,back(r)))
def debt(r,beats): s=stops(r,beats); return [i+1 for i in range(len(s)-1) if s[i]==s[-1]]
def closed(r,t,beats,m=1):   # goes by the last m lines, verse after verse
    n=len(r); u=[(a,b) for a,b in zip(stops(r,beats),t)]; c=[tuple(u[(i-d)%n] for d in range(m)) for i in range(n)]; return all(c[i]!=c[-1] for i in range(n-1))
E4=(4,4,4,4)
own=[nm(r) for r in F if not debt(r,E4)]; print('F1 rhymes that close a verse of even lines by themselves:',len(own),own); print('   the rest owe:',{nm(r):debt(r,E4) for r in F if debt(r,E4)})
for b in (E4,(4,3,4,3),(3,3,4,3),(4,4,4,3)):
    ok=sum(closed(r,t,b) for r in F for t in F); two=sum(closed(r,t,b,2) for r in F for t in F); print('F2/F3',b,f'closed {ok} of 225 ({100*ok/225:.0f} in 100); going by two lines {two}; rhymes free',sum(not debt(r,b) for r in F))
bad2=[(nm(r),nm(t)) for r in F for t in F if not closed(r,t,E4,2)]; print('   still open to one who goes by two lines:',bad2)
aabb=(0,0,1,1); print('   aabb on each plan (one line, two lines):',{nm(t):(closed(aabb,t,E4),closed(aabb,t,E4,2)) for t in F})
R=random.Random(2)
def dice():
    t=[0]; k=1
    for i in range(1,4):
        j=i-2 if i>=2 else i-1
        if R.random()<.8: t.append(t[j])
        else: t.append(k); k+=1
    return t
N=200000
for name,r in (('aabb',aabb),('abab',(0,1,0,1)),('abcb',(0,1,2,1)),('none',(0,1,2,3))):
    print('F4 dice of 818 on',name,'even lines: closed',round(100*sum(closed(r,tuple(dice()),E4) for _ in range(N//4))/(N//4)),'in 100; 4343:',round(100*sum(closed(r,tuple(dice()),(4,3,4,3)) for _ in range(N//4))/(N//4)))
# print's table of 601 folk verses by silence alone
T={'4444':203,'4343':188,'4G4G':38,'4443':35,'F3F3':29,'3f':0}
