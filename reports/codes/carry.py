"""Page 2 checks: what must be carried at a join, forwards and backwards. Made-up plans only."""
import itertools, random, math
def classes(code,t):
    fut={}
    for x in code: fut.setdefault(x[:t],set()).add(x[t:])
    return len(set(frozenset(v) for v in fut.values()))
def fwd(code,n): return [classes(code,t) for t in range(1,n)]
def bwd(code,n): return [classes([x[::-1] for x in code],n-t) for t in range(1,n)]  # at the same join t
def rect(code,t):
    S=set(code); P={x[:t] for x in code}; F={x[t:] for x in code}
    fut={p:{x[t:] for x in code if x[:t]==p} for p in P}
    for a,b in itertools.combinations(P,2):
        if fut[a]&fut[b] and fut[a]!=fut[b]: return False
    return True
random.seed(7); N=bad=unequal=unequal_rect=0
for _ in range(8000):
    q=random.choice((2,3)); n=random.randint(2,6); allw=list(itertools.product(range(q),repeat=n))
    code=random.sample(allw,random.randint(1,min(25,len(allw)))); f=fwd(code,n); b=bwd(code,n); N+=1
    for t in range(1,n):
        r=rect(code,t)
        if f[t-1]!=b[t-1]:
            unequal+=1
            if r: unequal_rect+=1
print(N,'plans; joins where forwards and backwards differ:',unequal,'; of them at a rectangular join:',unequal_rect)
# copies, moves and linear plans are rectangular at every join
def family_plan(form,q=3,move=lambda v,j:(v+j)%3):
    L=sorted(set(form)); out=set()
    for vals in itertools.product(range(q),repeat=len(L)):
        out.add(tuple(move(vals[L.index(c)],i%2) for i,c in enumerate(form)))
    return list(out)
def linear_plan(G,p=3):
    k=len(G[0]); return list({tuple(sum(g*m for g,m in zip(row,msg))%p for row in G) for msg in itertools.product(range(p),repeat=k)})
tests={'loop AAAA':family_plan('AAAA'),'round ABAB':family_plan('ABAB'),'noise ABCD':family_plan('ABCD'),'AABA':family_plan('AABA'),'ABAC':family_plan('ABAC'),'A B C D, D=C+B-A':linear_plan([[1,0,0],[0,1,0],[0,0,1],[-1,1,1]])}
for k,c in tests.items(): print(f'{k:20s} rectangular at every join: {all(rect(c,t) for t in range(1,4))}; forwards {fwd(c,4)} backwards {bwd(c,4)}')
random.seed(2); ok=all(all(rect(linear_plan([[random.randrange(3) for _ in range(random.randint(1,3))]]*1+[[random.randrange(3) for _ in range(len(G0))] for _ in range(4)]),t) for t in range(1,5)) for G0 in [[0]*random.randint(1,3) for _ in range(300)])
print('300 random linear plans rectangular everywhere:',ok)
# A54's IF: line = (opening o, stop s); next opening p = o if s is short, else free
for m in (2,3,4,6,8):
    code=[((o,s),(p,)) for o in range(m) for s in (0,1) for p in range(m) if s==1 or p==o]
    print(f'IF tie, {m} openings: forwards {classes(code,1)}, backwards {classes([x[::-1] for x in code],1)}, arrow {math.log2(classes(code,1)/classes([x[::-1] for x in code],1)):.2f} bits; rectangular {rect(code,1)}')
# the song ends on a note the first line used: first line = 3 different notes of 0..5 (as a set), last line's last note
for r in (1,2,3,4,5):
    code=[(S,(e,)) for S in itertools.combinations(range(6),r) for e in S]
    f=classes(code,1); b=classes([x[::-1] for x in code],1)
    print(f'first line uses {r} of 6 notes, song ends on one of them: forwards {f} ({math.log2(f):.2f} bits), backwards {b} ({math.log2(b):.2f} bits), arrow {math.log2(f/b):+.2f}')
# reversed relation: the first note of the song is one the LAST line will use
# over all plans, a plan and its reverse cancel: check sum of arrows over all plans of q=2, n=3
allw=list(itertools.product(range(2),repeat=3)); tot=0
for r in range(1,len(allw)+1):
    for code in itertools.combinations(allw,r):
        tot+=sum(math.log2(a/b) for a,b in zip(fwd(code,3),bwd(code,3)))
print('sum of arrows over every plan of three two-way lines:',round(tot,10))
# the textbook blow-up: the m-th line from the END must match line 1 ... carried forwards vs backwards
for m in (2,3,4,5):
    n=m+1; code=[x for x in itertools.product(range(2),repeat=n) if x[0]==x[n-m]]  # trivial check
