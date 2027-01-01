import itertools, collections
def run(n,only=None):
    strong=range(0,n,2); g={}; K=collections.defaultdict(list)
    for x in itertools.permutations(range(n)):
        d=sum(x[s]<x[t] for s in range(n) for t in range(s+1,n))
        if only and d!=only: continue
        st=[b-a for a,b in zip(x,x[1:])]
        K[(d,sum(t*h for t,h in enumerate(x)),sum(map(abs,st)),sum(s*s for s in st))].append(x)
    guard=lambda x:sum(x[p]%2==0 for p in strong); pairs=diff=0; ex=[]; pat=collections.Counter(); cls=0; byd=collections.Counter()
    for k,v in K.items():
        c=collections.Counter(map(guard,v)); m=len(v); pairs+=m*(m-1)//2; d=(m*m-sum(q*q for q in c.values()))//2; diff+=d; cls+=len(c)>1
        if d:
            byd[k[0]]+=d
            if len(ex)<4: a=next(x for x in v if guard(x)==min(c)); b=next(x for x in v if guard(x)==max(c)); ex.append((a,b,guard(a),guard(b),k))
            if n==6:
                for a,b in itertools.combinations(v,2):
                    if guard(a)!=guard(b): pat[tuple(sorted(''.join('EO'[h%2] for h in x) for x in (a,b)))]+=1
    print(f'lines of {n}{"" if not only else f", dear {only}"}: kinds {len(K)}, pairs alike in all four costs {pairs}, of them guard differs in {diff} ({100*diff/max(pairs,1):.2f} in 100)'); 
    for e in ex: print('   ',e)
    if pat: print('   patterns',dict(pat))
    if byd: print('   by dearness',dict(sorted(byd.items())))
run(4); run(6); run(6,7); run(8)
