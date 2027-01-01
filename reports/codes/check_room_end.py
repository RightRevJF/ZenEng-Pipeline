import random, collections
R=random.Random(12); E='$'
def forms(n):
    def rec(p,k):
        if len(p)==n: yield tuple(p); return
        for c in range(k+1): yield from rec(p+[c],max(k,c+1))
    yield from rec([0],1)
nm=lambda s:''.join('ABCDEFGH'[x] if isinstance(x,int) else 'ABCDEFGH'[x[0]]+"'" for x in s)
def ctx(s,i,m): c=s[max(0,i-m):i]; return (('^',)+c) if i<m else c
def back(s,end=True):
    T=s+(E,)
    for m in range(1,len(s)+2):
        d={}
        if all(d.setdefault(ctx(s,i,m),T[i])==T[i] for i in range(len(s)+(1 if end else 0))): return m
for n in range(2,9):
    F=list(forms(n)); one=[s for s in F if back(s,False)==1]
    if n==8: print('F1 eight lines: plans that need only the line just sung, in the middle:',len(one),'of',len(F)); print('   ',[nm(s) for s in one])
    for k in range(1,n+1): assert back(tuple(i%k for i in range(n)),False)==1
print('   every loop and round of 2 to 8 lines: one. With the end counted in:',[(nm(s),back(s)) for s in ((0,)*8,(0,1)*4,(0,1,2,3)*2,(0,0,1,0))])
def room(s,N=40,trials=1500,ms=(1,2,3)):
    T=s+(E,); h=len(s); PL={(i,m):[T[j] for j in range(h+1) if ctx(s,j,m)==ctx(s,i,m)] for i in range(h+1) for m in ms}; ok=0
    for _ in range(trials):
        M=[R.choice(ms) for _ in range(N)]; g=True
        for i in range(h):
            v=collections.Counter(R.choice(PL[i,m]) for m in M); v.pop(E,None)
            if not v: g=False; break
            t=max(v.values())
            if R.choice([x for x in v if v[x]==t])!=s[i]: g=False; break
        ok+= g and all(R.choice(PL[h,m])==E for m in M)
    return ok/trials
mark=lambda s:s[:-1]+((s[-1],'x'),)
for t in ((0,0,1,0),(0,0,0,0),(0,1,0,1),(0,1,2,0),(0,1,1,0)): print('F2',nm(t),'unmarked',round(room(t),2),'| last line marked',round(room(mark(t)),2),'| one singer alone, marked',round(room(mark(t),1),2))
yes=[];no=[]
for n in (4,5,6):
    for s in forms(n):
        if s[-1] in s[:-1]: (yes if s.count(s[-2])==1 else no).append((room(mark(s),40,300),s))
print('F3 line before the last comes nowhere else:',len(yes),'plans, lowest',min(yes)[0],nm(min(yes)[1]),'; over .9 in',sum(a>.9 for a,_ in yes))
print('F4 the others:',len(no),'plans; over .9 in',sum(a>.9 for a,_ in no),f'({100*sum(a>.9 for a,_ in no)/len(no):.0f} in 100); examples',[nm(s) for a,s in no if a>.9][:14])
low=[(a,nm(s)) for a,s in yes if a<=.9]; print('   exceptions to F3:',low[:20])
