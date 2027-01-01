"""Learning progress's rider on page 7: a tie that runs one way (A gives back B, B does not give back A). Exact. And with copies and two-way ties beside it."""
import itertools
def home(rules,n,mult,a):
    """rules: list of (set heard, line given back). average lines home"""
    s=0
    for pat in itertools.product((0,1),repeat=n):
        w=1
        for i,x in enumerate(pat): w*=(1-a**mult[i]) if x else a**mult[i]
        H={i for i,x in enumerate(pat) if x}
        while True:
            add={y for S,y in rules if S<=H and y not in H}
            if not add: break
            H|=add
        s+=w*len(H)
    return s
def need(rules,n,mult,a):
    h=home(rules,n,mult,a); return [home(rules,n,[m+(i==j) for j,m in enumerate(mult)],a)-h for i in range(n)]
bad=N=0
for ra in range(1,9):
    for rb in range(1,9):
        for k in range(1,20):
            v=need([({0},1)],2,[ra,rb],k/20); N+=1; bad+= v[0]<=v[1]
print('A gives back B: cases',N,'where A is not the one in need:',bad)
# A gives back B; C stands alone. how are singings dealt?
for a in (.2,.4,.6,.8):
    m=[1,1,1]; o=''
    for _ in range(9):
        v=need([({0},1)],3,m,a); i=max(range(3),key=lambda j:v[j]); m[i]+=1; o+='ABC'[i]
    print('A gives back B, C alone; loss',a,'added',o,'singings',m)
# A gives back B, C and D
for a in (.3,.6):
    m=[1]*4; o=''
    for _ in range(9):
        v=need([({0},1),({0},2),({0},3)],4,m,a); i=max(range(4),key=lambda j:v[j]); m[i]+=1; o+='ABCD'[i]
    print('A gives back B, C and D; loss',a,'added',o,'singings',m)
