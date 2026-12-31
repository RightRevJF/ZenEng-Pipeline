"""Page 4 counts: what must be held, in whole heard lines (pieces), forwards and backwards. Linear plans over GF(p), a line = one symbol. Made-up only."""
import itertools, random, collections, sys
P=5
def rank(rows,p=P):
    rows=[list(r) for r in rows]; rk=0
    if not rows: return 0
    for c in range(len(rows[0])):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]; inv=pow(rows[rk][c],-1,p); rows[rk]=[x*inv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%p:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
def inter_basis(past,fut,p=P):
    """what past and future share: span(past) meet span(fut). returns vectors spanning it"""
    # solve sum a_i past_i = sum b_j fut_j
    rows=[list(v) for v in past]+[[-x%p for x in v] for v in fut]; m=len(rows); k=len(rows[0])
    A=[[rows[j][i]%p for j in range(m)] for i in range(k)]
    # nullspace
    piv=[];r=0
    for c in range(m):
        pr=next((i for i in range(r,k) if A[i][c]),None)
        if pr is None: continue
        A[r],A[pr]=A[pr],A[r]; inv=pow(A[r][c],-1,p); A[r]=[x*inv%p for x in A[r]]
        for i in range(k):
            if i!=r and A[i][c]: f=A[i][c]; A[i]=[(x-f*y)%p for x,y in zip(A[i],A[r])]
        piv.append(c); r+=1
        if r==k: break
    out=[]
    for fc in [c for c in range(m) if c not in piv]:
        v=[0]*m; v[fc]=1
        for i,c in enumerate(piv): v[c]=-A[i][fc]%p
        w=[sum(v[i]*past[i][j] for i in range(len(past)))%p for j in range(k)]
        if any(w): out.append(w)
    return out
def held(past,fut):
    """least number of heard lines from which all that may follow can be told: a subset whose span holds what past and future share"""
    I=inter_basis(past,fut)
    s=rank(I) if I else 0
    if s==0: return 0
    for r in range(s,len(past)+1):
        for H in itertools.combinations(past,r):
            H=list(H); 
            if rank(H+I)==rank(H): return r
def load(cols):
    n=len(cols); return [held(cols[:t],cols[t:]) for t in range(1,n)],[held(cols[t:],cols[:t]) for t in range(1,n)]
def dist(cols):
    n=len(cols);k=len(cols[0])
    for m in range(1,n+1):
        for keep in itertools.combinations(range(n),n-m):
            if rank([cols[i] for i in keep])<k: return m
def unit(i,k): return [int(j==i) for j in range(k)]
if __name__=='__main__':
    # F1a ties of two
    bad=0;N=0
    for n in range(2,8):
        for form in itertools.product(range(n),repeat=n):
            if any(form[i]>max(form[:i],default=-1)+1 for i in range(n)): continue
            k=max(form)+1; h,b=load([unit(c,k) for c in form]); N+=1; bad+=h!=b
    print('F1 ties of two:',N,'forms of up to seven lines, joins that differ in',bad)
    # F1b one tie of m lines with gaps, free lines elsewhere
    bad=0;N=0
    for n in range(3,9):
        for m in range(2,n+1):
            for pos in itertools.combinations(range(n),m):
                k=n-1; cols=[];j=0
                for i in range(n):
                    if i==pos[-1]: cols.append([1 if q in idx else 0 for q in range(k)])
                    else:
                        if i==0: idx=[]
                        if i in pos: idx=idx+[j]
                        cols.append(unit(j,k)); j+=1
                h,b=load(cols); g=[pos[i+1]-pos[i] for i in range(m-1)]
                N+=1; bad+= (sum(h)-sum(b)!=sum((2*(i+1)-m)*g[i] for i in range(m-1))) or max(h)!=max(b)
    print('F1 one tie:',N,'places tried, against the formula or with an arrow in the most:',bad)
    # F2, F4: all plans of n lines up to renaming the free lines: systematic listing of generator columns over GF(3)
    P3=3
    import builtins
    globals()['P']=5
    def plans(n,k,p):
        # each line a nonzero vector up to scale; first new vectors are units (in order of coming)
        vecs=[v for v in itertools.product(range(p),repeat=k) if any(v) and next(x for x in v if x)==1]
        def go(cols,r):
            if len(cols)==n:
                if r==k: yield cols
                return
            for v in vecs:
                nz=max(i for i in range(k) if v[i])
                if nz<r: yield from go(cols+[list(v)],r)
            if r<k: yield from go(cols+[unit(r,k)],r+1)
        yield from go([],0)
    def run(n,p):
        global P
        P=p; res=collections.Counter(); ex={}
        for k in range(1,n+1):
            for cols in plans(n,k,p):
                d=dist(cols)
                if d<2: continue
                over=k*d>n; h,b=load_p(cols,p); a=max(b)-max(h); s=sum(b)-sum(h)
                res['d>=2']+=1; res['d>=2, arrow in the most']+=a!=0; res['over par']+=over; res['over par, arrow in the most']+=over and a!=0; res['over par, arrow in all']+=over and s!=0
                mds= d==n-k+1
                res['tightest']+=mds; res['tightest with an arrow']+=mds and (a!=0 or s!=0)
                if over and a!=0:
                    key=(a>0,max(h),max(b),k*d)
                    ex.setdefault(key,(cols,h,b,k,d))
        print(n,'lines, number system',p,dict(res)); return ex
    def load_p(cols,p):
        n=len(cols); 
        return [held_p(cols[:t],cols[t:],p) for t in range(1,n)],[held_p(cols[t:],cols[:t],p) for t in range(1,n)]
    def held_p(past,fut,p):
        I=inter_basis(past,fut,p); s=rank(I,p) if I else 0
        if s==0: return 0
        for r in range(s,len(past)+1):
            for H in itertools.combinations(past,r):
                H=list(H)
                if rank(H+I,p)==rank(H,p): return r
    _d=dist
    def dist(cols):
        n=len(cols);k=len(cols[0])
        for m in range(1,n+1):
            for keep in itertools.combinations(range(n),n-m):
                if rank([cols[i] for i in keep],P)<k: return m
    for n,p in ((4,2),(4,3),(4,5),(5,2),(5,3),(6,2),(6,3)):
        ex=run(n,p)
        for key,(cols,h,b,k,d) in sorted(ex.items(),key=lambda z:-z[0][3])[:4]: print('    lighter as sung' if key[0] else '    heavier as sung','k*d',k*d,'held forwards',h,'backwards',b,'lines',cols)
    P=5; cols=[[1,0,0],[0,1,0],[0,0,1],[1,1,4],[1,1,0]]
    print('by hand: 1+2=5=3+4: d',dist(cols),load_p(cols,5)); print('from the end:',load_p(cols[::-1],5))
