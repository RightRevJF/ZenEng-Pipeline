"""Claim: in any plan whose songs differ in at least d lines, the first d-1 joins and the last d-1 joins are square. So an arrow can stand
only at joins d .. n-d, which is n-2d+1 of them. Tried on plans of every kind, built at random with a given d. Made-up only."""
import random, itertools, math
random.seed(12)
def cl(code,t,back=False):
    f={}
    for x in code:
        a,b=(x[:t],x[t:]) if not back else (x[t:],x[:t]); f.setdefault(a,set()).add(b)
    return f
def square(code,t):
    owner={}
    for a,s in cl(code,t).items():
        s=frozenset(s)
        for b in s:
            if owner.setdefault(b,s)!=s: return False
    return True
tot=0; bad=0; where={}
for _ in range(6000):
    q=random.choice((2,3,4)); n=random.randint(3,8); d0=random.randint(1,min(4,n)); code=[]
    for _ in range(400):
        x=tuple(random.randrange(q) for _ in range(n))
        if all(sum(a!=b for a,b in zip(x,y))>=d0 for y in code): code.append(x)
    if len(code)<2: continue
    d=min(sum(a!=b for a,b in zip(x,y)) for x,y in itertools.combinations(code,2)); tot+=1
    for t in range(1,n):
        if not square(code,t):
            where.setdefault((n,d),set()).add(t)
            if t<d or t>n-d: bad+=1
print(tot,'plans; joins outside d..n-d that are not square:',bad)
for (n,d),v in sorted(where.items()): print('  lines',n,'d',d,'not square seen at',sorted(v),'allowed',list(range(d,n-d+1)))
# three lines: every plan of three lines over two kinds of line, over par and with an arrow?
W=list(itertools.product(range(2),repeat=3)); both=0
for r in range(2,9):
    for code in itertools.combinations(W,r):
        d=min(sum(a!=b for a,b in zip(x,y)) for x,y in itertools.combinations(code,2)); g=math.log2(r)*d/3
        ar=sum(math.log2(len({frozenset(v) for v in cl(code,t).values()})/len({frozenset(v) for v in cl(code,t,True).values()})) for t in(1,2))
        both+= g>1+1e-9 and abs(ar)>1e-9
print('three lines, two kinds: every plan tried, with both:',both)
# Grok's plan of eight: line 5 settled by 1 and 2, the last begins on a note line 1 used, the others free. d?
print("Grok's plan: line 3 is free and nothing leans on it, so d = 1 and k*d is under 8, below par")
print('most k*d there can be: n=12',max(k*(12-k+1) for k in range(1,13)),' n=16',max(k*(16-k+1) for k in range(1,17)))
A,B,C=[2,1,0,4],[3,2,2,3],[1,4,3,3]; D=[c+b-a for a,b,c in zip(A,B,C)]; print('second song D',D,D[-1] in A)
b=6*math.log2(7); p=1-(6/7)**6; print('six notes in seven places: set to keep, in lines',round(math.log2(126)/b,2),' k*d',round(2*(7+math.log2(p)/b),2),' two fours',round(2*(6+math.log2(p)/b),2))
