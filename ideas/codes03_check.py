import itertools, math
def run(q):
    L=[(a,b) for a in range(q) for b in range(q)]; V=len(L)
    def sub(x,y): return tuple((u-v)%q for u,v in zip(x,y))
    def add(x,y): return tuple((u+v)%q for u,v in zip(x,y))
    songs=[]
    for first7 in itertools.product(L,repeat=7):
        s=(0,0)
        for i in range(0,6,2): s=add(s,sub(first7[i+1],first7[i]))
        # (B-A)+(D-C)+(F-E)+(H-G)=0  =>  H = G - s
        H=sub(first7[6],s)
        songs.append(first7+(H,))
    def classes(code,t):
        fut={}
        for x in code: fut.setdefault(x[:t],set()).add(x[t:])
        return len({frozenset(v) for v in fut.values()})
    for name,code in (('one rule only',songs),('rule and IF (H ends on a note A used)',[s for s in songs if s[7][1] in s[0]])):
        n=8; k=math.log(len(code),V)
        # d: rule gives d=2 (one check); with IF, still >=2; test d==1 quickly
        seen=set(); d=2
        for x in code:
            for i in range(n):
                key=(i,x[:i]+x[i+1:])
                if key in seen: d=1
                seen.add(key)
        f=[classes(code,t) for t in range(1,n)]; b=[classes([x[::-1] for x in code],n-t) for t in range(1,n)]
        print(f'q={q} {name}: k*d {k*d:.2f}, arrow {sum(math.log2(u/v) for u,v in zip(f,b)):+.2f}, joins with an arrow {sum(u!=v for u,v in zip(f,b))}, most carried {max(math.log(max(u,v),V) for u,v in zip(f,b)):.2f} lines; fwd {f} bwd {b}')
run(2)
