"""Page 5 counts: a whole stretch of neighbouring lines is lost at once. Made-up plans only; letters for lines."""
import itertools, math, random, collections
def forms(n):
    def go(f,m):
        if len(f)==n: yield tuple(f); return
        for c in range(m+1): yield from go(f+[c],max(m,c+1))
    yield from go([],0)
name=lambda f:''.join('ABCDEFGH'[c] for c in f)
def b_of(f):
    """longest stretch that may be lost anywhere, counted by trying every stretch"""
    n=len(f); S=set(f); b=0
    for L in range(1,n+1):
        if all(set(f[:i])|set(f[i+L:])==S for i in range(n-L+1)): b=L
        else: break
    return b
def carry(f): return [len(set(f[:t])&set(f[t:])) for t in range(1,len(f))]
n=8; F=list(forms(n)); bad=[0]*4; T=[]
for f in F:
    k=max(f)+1; b=b_of(f); c=max(carry(f)); span=min(max(i for i in range(n) if f[i]==x)-min(i for i in range(n) if f[i]==x) for x in range(k))
    bad[0]+= k>n-b; bad[1]+= b>0 and k>c*(math.ceil(n/b)-1); bad[2]+= b!=span
    r=f[::-1]; m={}; r=tuple(m.setdefault(x,len(m)) for x in r); bad[3]+= (max(r)+1,b_of(r),max(carry(r)))!=(k,b,c)
    T.append((k*b,k,b,c,name(f)))
print(len(F),'forms; exceptions to 1, 2, 3 and to the turning round:',bad)
best=max(t[0] for t in T); print('greatest k*b',best,[t[4] for t in T if t[0]==best])
for R in (1,2,3,4):
    U=[t for t in T if t[3]<=R]; m=max(t[0] for t in U); w=[t for t in U if t[0]==m]; print('room',R,'best',m,[(t[4],t[1],t[2]) for t in w][:8],len(w))
look={'AAAAAAAA','ABABABAB','ABCABCAB','ABCDABCD','ABCDEFGH','AABAAABA','ABACABAC','AABBCCDD','ABCDDCBA','ABCCBAAB'}
for t in sorted(T,reverse=True):
    if t[4] in look: print('  ',t[4],'free',t[1],'longest lapse',t[2],'k*b',t[0],'most carried',t[3])
print('forms of eight lines that survive no lapse at all, not even one line:',sum(t[2]==0 for t in T))
# ties of every kind: random plans; b by trying every stretch; carry by what may follow
random.seed(4); N=0; x1=x2=0
for _ in range(5000):
    q=random.choice((2,3)); m=random.randint(3,7); allw=list(itertools.product(range(q),repeat=m)); want=random.randint(1,3); code=[]
    for w in random.sample(allw,min(len(allw),250)):
        ok=True
        for y in code:
            D=[i for i in range(m) if w[i]!=y[i]]
            if D[-1]-D[0]+1<=want: ok=False;break
        if ok: code.append(w)
    if len(code)<2: continue
    b=min((lambda D:D[-1]-D[0])([i for i in range(m) if u[i]!=v[i]]) for u,v in itertools.combinations(code,2))
    if b<1: continue
    k=math.log(len(code),q); st=[]
    for t in range(1,m):
        fut={}
        for w in code: fut.setdefault(w[:t],set()).add(w[t:])
        st.append(math.log(len({frozenset(v) for v in fut.values()}),q))
    N+=1; x1+= k>m-b+1e-9; x2+= k>max(st)*(math.ceil(m/b)-1)+1e-9
print(N,'plans of every kind; against k <= n-b:',x1,'; against the room bound:',x2)
# page 4's mend: what is held (whole lines) by four hearers. A B C C D and A C C B D, D settled by A and B
def held(song,who):
    out=[];n=len(song);tie={'A','B','D'}
    for t in range(1,n):
        past=set(song[:t]);fut=set(song[t:]);H=set()
        if who=='knows nothing yet': out.append(len(past)); continue
        H|={x for x in past-tie if x in fut}                       # a copy still to come
        p=past&tie;f=fut&tie
        if f and p:
            if who=='knows the tie, may hold the line he expects' and len(p)>=2: H|={'owed'}
            else: H|=p
        out.append(len(H))
    return out
for who in ('knows which lines belong together, holds only lines heard','knows the tie, may hold the line he expects','knows nothing yet'):
    print(who); 
    for s in ('ABCCD','ACCBD'): print('   ',s,held(s,who),'most',max(held(s,who)),'| from the end',held(s[::-1],who),'most',max(held(s[::-1],who)))
