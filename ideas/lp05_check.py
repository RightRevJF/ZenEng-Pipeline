import itertools
def canon(p):
    m={};c=[]
    for x in p:
        if x not in m: m[x]=len(m)
        c.append(m[x])
    return tuple(c)
def met(s,needs):
    pos={}
    for i,x in enumerate(s): pos.setdefault(x,[]).append(i)
    for x,p in pos.items():
        if len(p)!=needs[x]: return False
        if len(p)>=2 and p[1]-p[0]!=1: return False
        for a,b in zip(p[1:],p[2:]):
            if b-a<2: return False
    return True
def songs(needs):
    seq=[i for i,h in enumerate(needs) for _ in range(h)]
    out=set()
    for p in set(itertools.permutations(seq)):
        if met(p,needs): out.add(canon(p))
    return out
def arrow(s,needs):  # reversed song meets the rule?
    return met(tuple(s[::-1]),{x:sum(1 for y in s if y==x) for x in set(s)})
for needs in ([3,1],[4,1,1],[5,2,2,2],[3,2],[3,3],[3,3,3],[4,3,2,1],[3,1,1],[4,1],[2,2,2]):
    S=songs(needs); pieces=sorted([h-1 if h>=2 else 1 for h in needs],reverse=True)
    feasible=pieces[0]<=sum(pieces[1:])+1
    rev=sum(1 for s in S if met(tuple(s[::-1]),{x:list(s).count(x) for x in set(s)}))
    print(needs,'songs',len(S),' law says possible:',feasible,' examples',[''.join('ABCD'[x] for x in s) for s in list(S)[:2]],' also valid backwards:',rev)
