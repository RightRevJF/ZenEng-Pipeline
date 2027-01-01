import numpy as np, itertools, collections
rng=np.random.default_rng(31); S=3; L=3; N=400
for p in (4,8):
    words=np.array(list(itertools.product(range(L),repeat=p)))
    turns=collections.Counter(); rep={v:dict(same=0,gap=[],gapway=[]) for v in (2,4,8)}
    for _ in range(N):
        r=rng.random((S,L)); nx=rng.integers(0,S,(S,L)); w=rng.random(p); w/=w.max()
        # one verse as max-plus matrix
        M=np.full((S,S),-np.inf)
        for s0 in range(S):
            V=np.full(S,-np.inf); V[s0]=0
            for t in range(p):
                W=np.full(S,-np.inf)
                for s in range(S):
                    if V[s]>-np.inf:
                        for l in range(L): W[nx[s,l]]=max(W[nx[s,l]],V[s]+w[t]*r[s,l])
                V=W
            M[s0]=V
        # best cycle
        best=(-1,0)
        for k in range(1,S+1):
            for c in itertools.permutations(range(S),k):
                m=sum(M[c[i],c[(i+1)%k]] for i in range(k))/k
                if m>best[0]+1e-9: best=(m,k)
        turns[best[1]]+=1
        # each word from each state: worth and end
        g=np.zeros((S,len(words))); e=np.zeros((S,len(words)),int)
        for s0 in range(S):
            s=np.full(len(words),s0); q=np.zeros(len(words))
            for t in range(p): q+=w[t]*r[s,words[:,t]]; s=nx[s,words[:,t]]
            g[s0]=q; e[s0]=s
        idx=np.arange(len(words))
        for v in rep:
            V=np.full(S,-np.inf); V[0]=0
            for _v in range(v): V=(V[:,None]+M).max(0)
            opt=V.max()
            def over(s0,k):
                s=np.full(len(words),s0); q=np.zeros(len(words))
                for _v in range(k): q+=g[s,idx]; s=e[s,idx]
                return q.max()
            a=over(0,v); b=max(M[0,s]+over(s,v-1) for s in range(S) if M[0,s]>-np.inf)
            top=r.max()
            rep[v]['same']+=opt-a<1e-9; rep[v]['gap'].append((opt-a)/top); rep[v]['gapway'].append((opt-b)/top)
    print(f'verse of {p}: best endless round takes 1,2,3 verses:',[turns[k] for k in (1,2,3)],'of',N)
    for v,d in rep.items():
        G=np.array(d['gap']); H=np.array(d['gapway'])
        print(f'  {v} verses: one verse over and over IS a best song for {d["same"]} of {N}; behind by: middle {np.median(G):.2f}, nine in ten {np.quantile(G,.9):.2f}, worst {G.max():.2f} good lines; under one line for {100*(G<1).mean():.1f} in 100 | first verse free: nine in ten {np.quantile(H,.9):.2f}, worst {H.max():.2f}')
