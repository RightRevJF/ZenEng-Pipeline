"""Which ties with an IF rest on L1 to L6 alone? Made-up lines only. (First principles, 31 Dec 2026)
Codes' count (codes PAGE_02). At a join lay the beginnings against the endings, a mark where the two may meet.
  forwards = how many unlike rows; backwards = how many unlike columns; arrow = sum over joins of log2(forwards/backwards).
  IF at a join: two beginnings share an ending and not all of them.
Forecasts written before each count are in the page, with those that failed."""
import itertools, math, random
def study(rule,alpha,n):
    S=[s for s in itertools.product(alpha,repeat=n) if rule(s)]
    IF=False;F=[];B=[]
    for t in range(1,n):
        f={};b={}
        for s in S: f.setdefault(s[:t],set()).add(s[t:]); b.setdefault(s[t:],set()).add(s[:t])
        R={frozenset(v) for v in f.values()}
        F.append(len(R)); B.append(len({frozenset(v) for v in b.values()}))
        IF|=any(x&y and x!=y for x,y in itertools.combinations(R,2))
    return len(S),IF,F,B,sum(math.log2(x/y) for x,y in zip(F,B) if x and y),all(rule(s[::-1]) for s in S)
def show(name,*a):
    m,i,F,B,ar,mir=study(*a); print(f'{name:62s} songs {m:6d} IF {str(i):5} same backwards {str(mir):5} {F} {B} arrow {ar:+.2f}')
hl=lambda s:sum(h*(i+1) for i,h in enumerate(s)); rg=lambda s:max(s)-min(s); mv=lambda s:sum(abs(a-b) for a,b in zip(s,s[1:]))
def room(m):
    def r(s):
        last={}
        for i,x in enumerate(s):
            if x in last and len(set(s[last[x]+1:i]))>m: return False
            last[x]=i
        return True
    return r
def company(s):
    seen=set()
    for x in s:
        if x.isupper() and x.lower() not in seen: return False
        seen.add(x.lower())
    return True
def sign(s): return all(not s[i][1] or s[i+1][0]==s[i][0] for i in range(len(s)-1))
def F6(K,n,t): return sum(math.comb(K,j) for j in range(1,min(K,t)+1))
def B6(K,n,t): return sum(math.comb(K,j) for j in range(0,min(K,t,n-t)+1))
def a6(K,n): return sum(math.log2(F6(K,n,t)/B6(K,n,t)) for t in range(1,n))
if __name__=='__main__':
    show('L1 copy, moved',lambda s:len({b-a for a,b in zip(s[:2],s[2:])})==1,range(6),4)
    show('L4 each place its own notes',lambda s:s[0]<3 and s[-1]==0,range(5),4)
    show('L1+L5 copy, moved, both in one voice',lambda s:len({b-a for a,b in zip(s[:2],s[2:])})==1 and rg(s)<=3,range(6),4)
    show('L5 one voice',lambda s:rg(s)<=3,range(6),5)
    show('L5 one purse for all the moves',lambda s:mv(s)<=5,range(5),5)
    show('L2 a line comes back before more than one other',room(1),'abcd',6)
    for C in (8,14,20): show(f'L5 one purse, high and late dear, at most {C}',lambda s:hl(s)<=C,range(4),5)
    show('L5 two purses: high-late 14, moves 5',lambda s:hl(s)<=14 and mv(s)<=5,range(4),5)
    show('L5 two limits: high-late 20, one voice',lambda s:rg(s)<=2 and hl(s)<=20,range(5),5)
    show('L5 one purse for high-late and moves together',lambda s:hl(s)+2*mv(s)<=24,range(4),5)
    for K,n in ((2,4),(2,6),(3,5),(3,6)):
        show(f'L6 all sing only what they have heard, {K} lines, {n} long',company,''.join('abc'[:K])+''.join('ABC'[:K]),n)
        x=study(company,''.join('abc'[:K])+''.join('ABC'[:K]),n); assert x[2]==[F6(K,n,t) for t in range(1,n)] and x[3]==[B6(K,n,t) for t in range(1,n)]
    print('L6 by the formula (agrees with every row above):',{(K,n):round(a6(K,n),2) for K in (1,2,3,4,5,6) for n in (8,16,32)})
    for K,n in ((2,2),(2,4),(3,4),(4,4)): show(f"A54's sign, {K} openings, {n} lines",sign,[(k,c) for k in range(K) for c in (0,1)],n)
    # one purse, any prices at all, place by place: the two counts at every join
    random.seed(3); bad=tot=0
    for _ in range(2000):
        n=4;K=3; w=[[random.randint(0,6) for _ in range(K)] for _ in range(n)]; C=random.randint(3,18)
        r=study(lambda s:sum(w[i][x] for i,x in enumerate(s))<=C,range(K),n); tot+=n-1; bad+=sum(x!=y for x,y in zip(r[2],r[3]))
    print('one purse, 2,000 drawn at random: joins',tot,'where the two counts differ',bad)
    d=[]
    for _ in range(2000):
        n=4;K=3; w=[[random.randint(0,6) for _ in range(K)] for _ in range(n)]; v=[[random.randint(0,6) for _ in range(K)] for _ in range(n)]; C=random.randint(3,18);D=random.randint(3,18)
        r=study(lambda s:sum(w[i][x] for i,x in enumerate(s))<=C and sum(v[i][x] for i,x in enumerate(s))<=D,range(K),n)
        if r[0]: d.append(r[4])
    print('two purses, drawn at random: songs plans',len(d),'arrow above 0:',sum(x>1e-9 for x in d),'below:',sum(x<-1e-9 for x in d),'none:',sum(abs(x)<1e-9 for x in d),'largest',round(max(d),2),'mean',round(sum(d)/len(d),3))
