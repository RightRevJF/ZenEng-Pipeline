# Made-up plans and stories only. Counts H1..H5 of FORECAST_begin_apart_what_could_change_places.md
from itertools import permutations, product, combinations
from fractions import Fraction
def plans(n):                                  # every way of saying which lines begin alike
    def rec(i,m,p):
        if i==n: yield tuple(p); return
        for x in range(m+1): yield from rec(i+1,max(m,x+1),p+[x])
    yield from rec(0,0,[])
def steps(n):                                  # every way of telling n lines in steps, in order
    for cuts in product((0,1),repeat=n-1):
        s=[0]
        for c in cuts: s.append(s[-1]+c)
        yield tuple(s)
def orders(tune,before):                       # every order he could sing that breaks neither hint
    n=len(tune)
    for e in permutations(range(n)):
        if all(tune[e[i]]==tune[i] for i in range(n)):
            pos={l:i for i,l in enumerate(e)}
            if all(pos[a]<pos[b] for a,b in before): yield e
def rel(st): return [(a,b) for a in range(len(st)) for b in range(len(st)) if st[a]<st[b]]
bad1=bad2=cases=0
for n in range(2,7):
    for st in steps(n):
        b=rel(st); best=None
        for t in plans(n):
            O=list(orders(t,b)); avg=Fraction(sum(sum(e[i]==i for i in range(n)) for e in O),len(O))
            cases+=1; bad1+= avg!=len(set(zip(st,t)))
            if len(O)==1: best=min(best or 99,len(set(t)))
        bad2+= best!=max(st.count(x) for x in st)
print("H1 cases",cases,"broken",bad1); print("H2 stories",sum(2**(n-1) for n in range(2,7)),"broken",bad2)
f=lambda t,s:len(set(zip(s,t)))
print("H3 steps (12)(34): AABB",f("AABB","1122"),"ABBA",f("ABBA","1122")," steps 1(23)4: AABB",f("AABB","1223"),"ABBA",f("ABBA","1223"))
print("H4 stories of four in which nobody is lost:",{p:sum(f(p,s)==4 for s in steps(4)) for p in ("ABAB","ABBA","AABA","AABB","ABAA","AAAB","ABBB","ABAC","AABC","ABCD","AAAA")})
# H5: partial orders on n lines that agree with the order in which the song sings them
def partial(n):
    P=list(combinations(range(n),2))
    for bits in product((0,1),repeat=len(P)):
        r={p for p,b in zip(P,bits) if b}
        if all((a,d) in r for a,b in r for c,d in r if b==c): yield r
for n in (3,4,5):
    tot=enough=needed=0
    for r in partial(n):
        w=max(len(s) for k in range(1,n+1) for s in combinations(range(n),k) if all(p not in r for p in combinations(s,2)))
        ok={}
        for t in plans(n):
            if sum(1 for _ in orders(t,r))==1: ok[len(set(t))]=1
        tot+=1; enough+= w in ok; needed+= min(ok)==w
    print("H5 lines",n,"stories",tot,"as many as stand in no order is enough",enough,"and no fewer would do",needed,round(needed/tot,2))
