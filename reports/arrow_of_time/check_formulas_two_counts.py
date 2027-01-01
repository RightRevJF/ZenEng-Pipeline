"""Two of formulas' counts on the wall, built again from the ledger's words. Made-up lines only; no song opened.
Forecast first: FORECAST_formulas_two_counts.md (f8fc6588)."""
import itertools
from collections import Counter, defaultdict
L=list(itertools.permutations(range(6)))
dear=lambda l:sum(l[i]<l[j] for i,j in itertools.combinations(range(6),2))
A=[l for l in L if dear(l)==1]; B=[l for l in L if dear(l)==7]; S=[(a,b) for a in A for b in B]
def cost(a,b):
    song=a+a+b+a; st=[abs(x-y) for x,y in zip(song,song[1:])]
    hp=3*sum(h*(p+1) for p,h in enumerate(a))+sum(h*(p+1) for p,h in enumerate(b))
    return (3*dear(a)+dear(b),hp,sum(st),sum(s*s for s in st))
K=defaultdict(list)
for s in S: K[cost(*s)].append(s)
T=[p for v in K.values() for p in itertools.combinations(v,2)]
print('1. songs',len(S),'kinds',len(K),'twins',len(T),'alone',sum(len(v)==1 for v in K.values()))
def fam(c):
    f=[]
    for d in (c,c[::-1]):
        for s in (1,-1):
            e=[s*x for x in d]; f.append(tuple(x-e[0] for x in e))
    return min(f)
def row(a,b): a1,a2,b1,b2=fam(a[:3]),fam(a[3:]),fam(b[:3]),fam(b[3:]); return (a1,a2,a1,a2,b1,b2,a1,a2)
def gain(s): c=Counter(row(*s)); return len(c)*min(c.values())
g={s:gain(s) for s in S}
print('2. gain values',sorted(Counter(g.values()).items()),'; at 8:',[s for s in S if g[s]==8],'; tied',sum(bool(set(row(*s)[:2])&set(row(*s)[4:6])) for s in S),'; parted',sum(g[x]!=g[y] for x,y in T))
def mark(s):
    r=row(*s); pos=defaultdict(list)
    for i,f in enumerate(r): pos[f].append(i)
    pr={f for f,p in pos.items() if len(p)>1 and p[1]==p[0]+1}
    bk={f for f,p in pos.items() if len(p)>2 and any(y-x>1 for x,y in zip(p[1:],p[2:]))}
    return len(pos),len(pr),len(bk),sum(len(p)==1 for p in pos.values()),len(pr)==len(pos) and bool(bk),''.join(chr(65+list(dict.fromkeys(r)).index(f)) for f in r)
m={s:mark(s) for s in S}
H=[s for s in S if m[s][4]]; print('3. have the plan',len(H),{s[0] for s in H},{m[s][5] for s in H})
for name,bk in (('comes back counted for any family',lambda s:m[s][:4]),):
    print('   marks',len({bk(s) for s in S}),'parted',sum(bk(x)!=bk(y) for x,y in T))
def mark2(s):  # comes back counted only for a family that is paired
    r=row(*s); pos=defaultdict(list)
    for i,f in enumerate(r): pos[f].append(i)
    pr=[p for p in pos.values() if len(p)>1 and p[1]==p[0]+1]
    return len(pos),len(pr),sum(any(y-x>1 for x,y in zip(p[1:],p[2:])) for p in pr),sum(len(p)==1 for p in pos.values())
print('   comes back only if paired: marks',len({mark2(s) for s in S}),'parted',sum(mark2(x)!=mark2(y) for x,y in T))

# ---- after the first run: my whole cost was added up over the song, and gave 122 kinds and not 265. The wall's rule is line by line
# ("let each line of the one cost what the same line of the other costs", A40). So: each line's four parts, and the steps between lines.
c4=lambda l:(dear(l),sum(h*(p+1) for p,h in enumerate(l)),sum(abs(x-y) for x,y in zip(l,l[1:])),sum((x-y)**2 for x,y in zip(l,l[1:])))
print('lines: kinds of the 720',len({c4(l) for l in L}),'; of the 101',len({c4(l) for l in B}))
between=lambda a,b:(abs(a[-1]-b[0]),abs(b[-1]-a[0]))
V={'summed over the song':cost,'line by line, each step between kept apart':lambda a,b:(c4(a),c4(b),between(a,b)),
   'line by line, steps between added (sizes and squares)':lambda a,b:(c4(a),c4(b),sum(between(a,b)),sum(x*x for x in between(a,b))),
   'line by line, the steps between added into the lines they leave':lambda a,b:(c4(a),c4(b)[:2],c4(b)[2]+sum(between(a,b)),c4(b)[3]+sum(x*x for x in between(a,b)))}
for name,f in V.items():
    K=defaultdict(list)
    for s in S: K[f(*s)].append(s)
    T=[p for v in K.values() for p in itertools.combinations(v,2)]
    print(name,'| kinds',len(K),'twins',len(T),'alone',sum(len(v)==1 for v in K.values()),'| gain parts',sum(g[x]!=g[y] for x,y in T),'| plan parts',sum(m[x][:4]!=m[y][:4] for x,y in T))
